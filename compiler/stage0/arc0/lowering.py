from __future__ import annotations

from dataclasses import dataclass

from .ast import (
    ArrayLiteral,
    Assign,
    Binary,
    Block,
    Call,
    Conversion,
    ExprStmt,
    FunctionDecl,
    Index,
    Literal,
    Member,
    Name,
    Program,
    ReturnStmt,
    TypeRef,
    Unary,
    VarDecl,
)
from .ir import (
    IRBlock,
    IRFunction,
    IRInstruction,
    IRModule,
    IRType,
    IRTerminator,
    IRValue,
    IR_BOOL,
    IR_CHAR,
    IR_FLOAT,
    IR_INT,
    IR_STRING,
    IR_UNKNOWN,
    IR_VOID,
    ir_array,
)
from .semantics import ArcType, FLOAT, INT, BOOL, STRING, CHAR, VOID, array_of, type_from_ref


class LoweringError(Exception):
    def __init__(self, code: str, message: str, span=None) -> None:
        super().__init__(message)
        self.code = code
        self.message = message
        self.span = span


def arc_to_ir(type_value: ArcType) -> IRType:
    if type_value == INT:
        return IR_INT
    if type_value == FLOAT:
        return IR_FLOAT
    if type_value == BOOL:
        return IR_BOOL
    if type_value == STRING:
        return IR_STRING
    if type_value == CHAR:
        return IR_CHAR
    if type_value == VOID:
        return IR_VOID
    if type_value.is_array:
        return ir_array(arc_to_ir(type_value.element))
    return IR_UNKNOWN


def ref_to_ir(type_ref: TypeRef, diagnostics=None) -> IRType:
    # A temporary local diagnostic bag keeps this API independent from the
    # reference evaluator and from the CLI diagnostic renderer.
    from .diagnostics import DiagnosticBag

    bag = diagnostics or DiagnosticBag()
    return arc_to_ir(type_from_ref(type_ref, bag))


@dataclass
class _Builder:
    function: IRFunction
    block: IRBlock
    next_value: int = 0

    def value(self, type_value: IRType) -> IRValue:
        result = IRValue(f"v{self.next_value}", type_value)
        self.next_value += 1
        return result

    def emit(self, opcode: str, type_value: IRType | None, operands=(), attributes=None) -> IRValue | None:
        result = self.value(type_value) if type_value is not None else None
        self.block.instructions.append(IRInstruction(opcode, result, tuple(operands), attributes or {}))
        return result


class IRLowerer:
    def __init__(self, program: Program) -> None:
        self.program = program
        self.functions: dict[str, FunctionDecl] = {
            declaration.name: declaration
            for declaration in program.declarations
            if isinstance(declaration, FunctionDecl)
        }
        self.signatures: dict[str, tuple[tuple[IRType, ...], IRType]] = {}
        for name, function in self.functions.items():
            parameters = tuple(ref_to_ir(parameter.type_ref) for parameter in function.parameters)
            self.signatures[name] = (parameters, ref_to_ir(function.return_type))

    def lower(self) -> IRModule:
        if any(isinstance(declaration, VarDecl) for declaration in self.program.declarations):
            declaration = next(declaration for declaration in self.program.declarations if isinstance(declaration, VarDecl))
            raise LoweringError("ARC501", "global variables are not lowered by typed IR v1", declaration.span)
        functions = [self.lower_function(function) for function in self.program.declarations if isinstance(function, FunctionDecl)]
        return IRModule(functions)

    def lower_function(self, declaration: FunctionDecl) -> IRFunction:
        parameters = tuple(
            IRValue(f"p{index}", ref_to_ir(parameter.type_ref), parameter.name)
            for index, parameter in enumerate(declaration.parameters)
        )
        function = IRFunction(declaration.name, parameters, ref_to_ir(declaration.return_type), {}, [])
        entry = IRBlock("entry")
        function.blocks.append(entry)
        builder = _Builder(function, entry)
        names: dict[str, str] = {}
        for parameter, value in zip(declaration.parameters, parameters):
            function.slots[parameter.name] = value.type
            names[parameter.name] = parameter.name
            builder.emit("store", None, (value,), {"slot": parameter.name})
        self.lower_block(declaration.body, builder, function, names)
        if builder.block.terminator is None:
            if function.return_type == IR_VOID:
                builder.block.terminator = IRTerminator("return")
            else:
                raise LoweringError("ARC503", f"function `{declaration.name}` has no lowered return", declaration.span)
        return function

    def lower_block(self, block: Block, builder: _Builder, function: IRFunction, names: dict[str, str]) -> None:
        for statement in block.statements:
            if builder.block.terminator is not None:
                raise LoweringError("ARC504", "straight-line IR cannot contain statements after a terminator", statement.span)
            if isinstance(statement, VarDecl):
                declared_type = ref_to_ir(statement.type_ref) if statement.type_ref else None
                value = self.lower_expression(statement.initializer, builder, function, names, declared_type)
                if declared_type is not None and value.type != declared_type:
                    raise LoweringError("ARC505", "lowered initializer type does not match declaration", statement.span)
                function.slots[statement.name] = value.type
                names[statement.name] = statement.name
                builder.emit("store", None, (value,), {"slot": statement.name})
            elif isinstance(statement, ExprStmt):
                self.lower_expression(statement.expression, builder, function, names)
            elif isinstance(statement, ReturnStmt):
                if statement.expression is None:
                    builder.block.terminator = IRTerminator("return")
                else:
                    value = self.lower_expression(statement.expression, builder, function, names)
                    builder.block.terminator = IRTerminator("return", (value,))
            elif isinstance(statement, Block):
                self.lower_block(statement, builder, function, names.copy())
            else:
                raise LoweringError("ARC500", f"control-flow statement `{type(statement).__name__}` awaits Task 773 CFG lowering", getattr(statement, "span", None))

    def lower_expression(self, expression, builder: _Builder, function: IRFunction, names: dict[str, str], expected: IRType | None = None) -> IRValue:
        if isinstance(expression, Literal):
            type_value = {"int": IR_INT, "float": IR_FLOAT, "bool": IR_BOOL, "string": IR_STRING, "char": IR_CHAR}[expression.kind]
            return builder.emit("const", type_value, attributes={"value": expression.value})
        if isinstance(expression, Name):
            if expression.value not in function.slots:
                raise LoweringError("ARC506", f"name `{expression.value}` has no IR slot", expression.span)
            return builder.emit("load", function.slots[expression.value], attributes={"slot": expression.value})
        if isinstance(expression, ArrayLiteral):
            if expression.items:
                items = tuple(self.lower_expression(item, builder, function, names) for item in expression.items)
                element_type = items[0].type
                if any(item.type != element_type for item in items):
                    raise LoweringError("ARC507", "array elements do not have one IR type", expression.span)
            else:
                if expected is None or not expected.is_array:
                    raise LoweringError("ARC508", "empty array needs an expected array type in IR", expression.span)
                items = ()
                element_type = expected.element
            return builder.emit("array_make", ir_array(element_type), items)
        if isinstance(expression, Unary):
            operand = self.lower_expression(expression.operand, builder, function, names)
            type_value = IR_BOOL if expression.operator == "!" else operand.type
            return builder.emit("unary", type_value, (operand,), {"operator": expression.operator})
        if isinstance(expression, Binary):
            left = self.lower_expression(expression.left, builder, function, names)
            right = self.lower_expression(expression.right, builder, function, names)
            result_type = IR_BOOL if expression.operator in {"&&", "||", "and", "or", "==", "!=", "<", "<=", ">", ">="} else left.type
            opcode = "short_circuit" if expression.operator in {"&&", "||", "and", "or"} else "binary"
            return builder.emit(opcode, result_type, (left, right), {"operator": expression.operator})
        if isinstance(expression, Assign):
            value = self.lower_expression(expression.value, builder, function, names)
            if not isinstance(expression.target, Name):
                raise LoweringError("ARC509", "indexed/member assignment awaits later IR memory lowering", expression.span)
            if expression.operator != "=":
                current = builder.emit("load", function.slots[expression.target.value], attributes={"slot": expression.target.value})
                operator = expression.operator[:-1]
                value_type = IR_BOOL if operator in {"==", "!=", "<", "<=", ">", ">="} else current.type
                value = builder.emit("binary", value_type, (current, value), {"operator": operator})
            builder.emit("store", None, (value,), {"slot": expression.target.value})
            return value
        if isinstance(expression, Call):
            if not isinstance(expression.callee, Name):
                raise LoweringError("ARC510", "only named calls are lowered by typed IR v1", expression.span)
            name = expression.callee.value
            arguments = tuple(self.lower_expression(argument, builder, function, names) for argument in expression.arguments)
            if name == "print":
                return_value = None
                return_type = IR_VOID
            elif name == "input":
                return_value = IR_STRING
                return_type = IR_STRING
            elif name in self.signatures:
                return_type = self.signatures[name][1]
                return_value = None if return_type == IR_VOID else return_type
            else:
                raise LoweringError("ARC511", f"unknown call `{name}` during IR lowering", expression.span)
            result = builder.emit("call", return_value, arguments, {"name": name, "return_type": return_type.display()})
            if result is None:
                # Void calls are valid expression statements, but not values.
                return IRValue("void", IR_VOID)
            return result
        if isinstance(expression, Index):
            collection = self.lower_expression(expression.collection, builder, function, names)
            index = self.lower_expression(expression.index, builder, function, names)
            if not collection.type.is_array:
                raise LoweringError("ARC512", "IR index load requires an array", expression.span)
            return builder.emit("index_load", collection.type.element, (collection, index))
        if isinstance(expression, Member):
            object_value = self.lower_expression(expression.object, builder, function, names)
            if expression.name != "length":
                raise LoweringError("ARC513", f"member `{expression.name}` is not lowered by typed IR v1", expression.span)
            return builder.emit("member_length", IR_INT, (object_value,))
        if isinstance(expression, Conversion):
            operand = self.lower_expression(expression.expression, builder, function, names)
            target = ref_to_ir(expression.type_ref)
            return builder.emit("convert", target, (operand,), {"target_type": target.display()})
        raise LoweringError("ARC514", f"expression `{type(expression).__name__}` is not lowered by typed IR v1", getattr(expression, "span", None))


def lower_program(program: Program) -> IRModule:
    return IRLowerer(program).lower()
