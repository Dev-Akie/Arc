# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

from dataclasses import dataclass

from .ast import (
    ArrayLiteral,
    Assign,
    Binary,
    Block,
    BreakStmt,
    Call,
    Conversion,
    ContinueStmt,
    DoWhileStmt,
    ExprStmt,
    FunctionDecl,
    IfStmt,
    Index,
    Literal,
    Member,
    Name,
    Program,
    RepeatEachStmt,
    RepeatRangeStmt,
    ReturnStmt,
    SwitchStmt,
    TypeRef,
    Unary,
    VarDecl,
    WhileStmt,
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
from .semantics import (
    ArcType,
    BOOL,
    CHAR,
    FLOAT,
    INT,
    STRING,
    VOID,
    is_float_type,
    is_integer_type,
    type_from_ref,
)


class LoweringError(Exception):
    def __init__(self, code: str, message: str, span=None) -> None:
        super().__init__(message)
        self.code = code
        self.message = message
        self.span = span


def arc_to_ir(type_value: ArcType) -> IRType:
    if type_value == INT or is_integer_type(type_value):
        return IR_INT
    if type_value == FLOAT or is_float_type(type_value):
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
    block: IRBlock | None
    next_value: int = 0

    def value(self, type_value: IRType) -> IRValue:
        result = IRValue(f"v{self.next_value}", type_value)
        self.next_value += 1
        return result

    def emit(self, opcode: str, type_value: IRType | None, operands=(), attributes=None) -> IRValue | None:
        if self.block is None:
            raise LoweringError("ARC504", "cannot emit an instruction without an active basic block")
        result = self.value(type_value) if type_value is not None else None
        self.block.instructions.append(IRInstruction(opcode, result, tuple(operands), attributes or {}))
        return result

    def new_block(self, prefix: str) -> IRBlock:
        labels = {block.label for block in self.function.blocks}
        label = prefix
        suffix = 1
        while label in labels:
            label = f"{prefix}_{suffix}"
            suffix += 1
        block = IRBlock(label)
        self.function.blocks.append(block)
        return block

    def set_block(self, block: IRBlock | None) -> None:
        self.block = block


@dataclass(frozen=True)
class _LoopTargets:
    break_target: str
    continue_target: str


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
        self.loop_stack: list[_LoopTargets] = []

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
        self.loop_stack = []
        for parameter, value in zip(declaration.parameters, parameters):
            slot = self._new_slot(function, parameter.name, value.type)
            names[parameter.name] = slot
            builder.emit("store", None, (value,), {"slot": slot})
        self.lower_block(declaration.body, builder, function, names)
        if builder.block is not None and builder.block.terminator is None:
            if function.return_type == IR_VOID:
                builder.block.terminator = IRTerminator("return")
            else:
                raise LoweringError("ARC503", f"function `{declaration.name}` has no lowered return", declaration.span)
        return function

    def lower_block(self, block: Block, builder: _Builder, function: IRFunction, names: dict[str, str]) -> None:
        for statement in block.statements:
            if builder.block is None or builder.block.terminator is not None:
                raise LoweringError("ARC504", "CFG contains a statement after a terminator", statement.span)
            self.lower_statement(statement, builder, function, names)

    def lower_statement(self, statement, builder: _Builder, function: IRFunction, names: dict[str, str]) -> None:
        if isinstance(statement, VarDecl):
            declared_type = ref_to_ir(statement.type_ref) if statement.type_ref else None
            value = self.lower_expression(statement.initializer, builder, function, names, declared_type)
            if declared_type is not None and value.type != declared_type:
                raise LoweringError("ARC505", "lowered initializer type does not match declaration", statement.span)
            slot = self._new_slot(function, statement.name, value.type)
            names[statement.name] = slot
            builder.emit("store", None, (value,), {"slot": slot})
            return
        if isinstance(statement, ExprStmt):
            self.lower_expression(statement.expression, builder, function, names)
            return
        if isinstance(statement, ReturnStmt):
            if statement.expression is None:
                builder.block.terminator = IRTerminator("return")
            else:
                value = self.lower_expression(statement.expression, builder, function, names)
                builder.block.terminator = IRTerminator("return", (value,))
            return
        if isinstance(statement, Block):
            self.lower_block(statement, builder, function, names.copy())
            return
        if isinstance(statement, IfStmt):
            self.lower_if(statement, builder, function, names)
            return
        if isinstance(statement, SwitchStmt):
            self.lower_switch(statement, builder, function, names)
            return
        if isinstance(statement, WhileStmt):
            self.lower_while(statement, builder, function, names)
            return
        if isinstance(statement, DoWhileStmt):
            self.lower_do_while(statement, builder, function, names)
            return
        if isinstance(statement, RepeatRangeStmt):
            self.lower_repeat_range(statement, builder, function, names)
            return
        if isinstance(statement, RepeatEachStmt):
            self.lower_repeat_each(statement, builder, function, names)
            return
        if isinstance(statement, BreakStmt):
            if not self.loop_stack:
                raise LoweringError("ARC516", "break has no active loop target", statement.span)
            builder.block.terminator = IRTerminator("jump", targets=(self.loop_stack[-1].break_target,))
            return
        if isinstance(statement, ContinueStmt):
            if not self.loop_stack:
                raise LoweringError("ARC517", "continue has no active loop target", statement.span)
            builder.block.terminator = IRTerminator("jump", targets=(self.loop_stack[-1].continue_target,))
            return
        raise LoweringError("ARC500", f"control-flow statement `{type(statement).__name__}` is not supported by CFG lowering", getattr(statement, "span", None))

    def lower_if(self, statement: IfStmt, builder: _Builder, function: IRFunction, names: dict[str, str]) -> None:
        needs_join = not self._if_always_terminates(statement)
        join = builder.new_block("if_join") if needs_join else None

        for index, (condition, body) in enumerate(statement.branches):
            then_block = builder.new_block("if_then")
            if index + 1 < len(statement.branches):
                false_block = builder.new_block("if_test")
                false_target = false_block.label
            elif statement.else_block is not None:
                false_block = builder.new_block("if_else")
                false_target = false_block.label
            else:
                false_block = None
                assert join is not None
                false_target = join.label

            self.lower_condition(condition, builder, function, names, then_block.label, false_target)

            builder.set_block(then_block)
            self.lower_block(body, builder, function, names.copy())
            self._jump_if_open(builder, join.label if join else None)

            if false_block is not None:
                builder.set_block(false_block)

        if statement.else_block is not None:
            self.lower_block(statement.else_block, builder, function, names.copy())
            self._jump_if_open(builder, join.label if join else None)

        builder.set_block(join)

    def lower_switch(self, statement: SwitchStmt, builder: _Builder, function: IRFunction, names: dict[str, str]) -> None:
        needs_join = not self._switch_always_terminates(statement)
        join = builder.new_block("switch_join") if needs_join else None
        switch_value = self.lower_expression(statement.expression, builder, function, names)
        option_blocks = [builder.new_block("switch_option") for _ in statement.options]
        default_block = builder.new_block("switch_default") if statement.default_block is not None else join

        if not statement.options:
            if default_block is None:
                raise LoweringError("ARC518", "switch has no reachable body or join", statement.span)
            builder.block.terminator = IRTerminator("jump", targets=(default_block.label,))
        else:
            dispatch_block = builder.block
            for index, option in enumerate(statement.options):
                assert dispatch_block is not None
                next_target = builder.new_block("switch_test") if index + 1 < len(statement.options) else default_block
                guard_block = builder.new_block("switch_guard") if option.guard is not None else None
                match_target = guard_block.label if guard_block else option_blocks[index].label

                builder.set_block(dispatch_block)
                for pattern_index, pattern in enumerate(option.patterns):
                    pattern_value = self.lower_expression(pattern, builder, function, names)
                    matched = builder.emit("binary", IR_BOOL, (switch_value, pattern_value), {"operator": "=="})
                    if pattern_index + 1 < len(option.patterns):
                        pattern_next = builder.new_block("switch_pattern")
                        unmatched_target = pattern_next.label
                    else:
                        pattern_next = None
                        assert next_target is not None
                        unmatched_target = next_target.label
                    builder.block.terminator = IRTerminator("branch", (matched,), (match_target, unmatched_target))
                    if pattern_next is not None:
                        builder.set_block(pattern_next)

                if guard_block is not None:
                    assert next_target is not None
                    builder.set_block(guard_block)
                    self.lower_condition(option.guard, builder, function, names, option_blocks[index].label, next_target.label)

                if next_target is not None and next_target is not default_block:
                    dispatch_block = next_target

        for option, option_block in zip(statement.options, option_blocks):
            builder.set_block(option_block)
            self.lower_block(option.body, builder, function, names.copy())
            self._jump_if_open(builder, join.label if join else None)

        if statement.default_block is not None:
            assert default_block is not None
            builder.set_block(default_block)
            self.lower_block(statement.default_block, builder, function, names.copy())
            self._jump_if_open(builder, join.label if join else None)

        builder.set_block(join)

    def lower_while(self, statement: WhileStmt, builder: _Builder, function: IRFunction, names: dict[str, str]) -> None:
        header = builder.new_block("while_header")
        body = builder.new_block("while_body")
        exit_block = builder.new_block("while_exit")
        builder.block.terminator = IRTerminator("jump", targets=(header.label,))

        builder.set_block(header)
        self.lower_condition(statement.condition, builder, function, names, body.label, exit_block.label)
        builder.set_block(body)
        self.loop_stack.append(_LoopTargets(exit_block.label, header.label))
        self.lower_block(statement.body, builder, function, names.copy())
        self.loop_stack.pop()
        self._jump_if_open(builder, header.label)
        builder.set_block(exit_block)

    def lower_do_while(self, statement: DoWhileStmt, builder: _Builder, function: IRFunction, names: dict[str, str]) -> None:
        body_can_continue = not self._block_always_terminates(statement.body) or self._contains_loop_control(statement.body, ContinueStmt)
        has_break = self._contains_loop_control(statement.body, BreakStmt)
        condition_block = builder.new_block("do_condition") if body_can_continue else None
        exit_block = builder.new_block("do_exit") if condition_block is not None or has_break else None
        body = builder.new_block("do_body")

        builder.block.terminator = IRTerminator("jump", targets=(body.label,))
        builder.set_block(body)
        self.loop_stack.append(_LoopTargets(exit_block.label if exit_block else "", condition_block.label if condition_block else ""))
        self.lower_block(statement.body, builder, function, names.copy())
        self.loop_stack.pop()
        if builder.block is not None and builder.block.terminator is None:
            if condition_block is None:
                raise LoweringError("ARC519", "do-while body has no reachable condition block", statement.span)
            builder.block.terminator = IRTerminator("jump", targets=(condition_block.label,))

        if condition_block is not None:
            assert exit_block is not None
            builder.set_block(condition_block)
            self.lower_condition(statement.condition, builder, function, names, body.label, exit_block.label)
        builder.set_block(exit_block)

    def lower_repeat_range(self, statement: RepeatRangeStmt, builder: _Builder, function: IRFunction, names: dict[str, str]) -> None:
        start = self.lower_expression(statement.start, builder, function, names)
        end = self.lower_expression(statement.end, builder, function, names)
        step = self.lower_expression(statement.step, builder, function, names) if statement.step is not None else builder.emit("repeat_step", IR_INT, (start, end))
        if start.type != IR_INT or end.type != IR_INT or step.type != IR_INT:
            raise LoweringError("ARC520", "repeat range lowering requires int values", statement.span)

        loop_slot = self._new_slot(function, f"__arc_repeat_{statement.name}", IR_INT)
        end_slot = self._new_slot(function, "__arc_repeat_end", IR_INT)
        step_slot = self._new_slot(function, "__arc_repeat_step", IR_INT)
        builder.emit("store", None, (start,), {"slot": loop_slot})
        builder.emit("store", None, (end,), {"slot": end_slot})
        builder.emit("store", None, (step,), {"slot": step_slot})

        header = builder.new_block("repeat_header")
        body = builder.new_block("repeat_body")
        exit_block = builder.new_block("repeat_exit")
        increment = builder.new_block("repeat_increment") if (
            not self._block_always_terminates(statement.body) or self._contains_loop_control(statement.body, ContinueStmt)
        ) else None
        builder.block.terminator = IRTerminator("jump", targets=(header.label,))

        builder.set_block(header)
        current = builder.emit("load", IR_INT, attributes={"slot": loop_slot})
        endpoint = builder.emit("load", IR_INT, attributes={"slot": end_slot})
        delta = builder.emit("load", IR_INT, attributes={"slot": step_slot})
        condition = builder.emit("repeat_condition", IR_BOOL, (current, endpoint, delta))
        builder.block.terminator = IRTerminator("branch", (condition,), (body.label, exit_block.label))

        body_names = names.copy()
        body_names[statement.name] = loop_slot
        self.loop_stack.append(_LoopTargets(exit_block.label, increment.label if increment else ""))
        builder.set_block(body)
        self.lower_block(statement.body, builder, function, body_names)
        self.loop_stack.pop()
        if builder.block is not None and builder.block.terminator is None:
            if increment is None:
                raise LoweringError("ARC521", "repeat body has no reachable increment block", statement.span)
            builder.block.terminator = IRTerminator("jump", targets=(increment.label,))

        if increment is not None:
            builder.set_block(increment)
            current = builder.emit("load", IR_INT, attributes={"slot": loop_slot})
            delta = builder.emit("load", IR_INT, attributes={"slot": step_slot})
            next_value = builder.emit("binary", IR_INT, (current, delta), {"operator": "+"})
            builder.emit("store", None, (next_value,), {"slot": loop_slot})
            builder.block.terminator = IRTerminator("jump", targets=(header.label,))
        builder.set_block(exit_block)

    def lower_repeat_each(self, statement: RepeatEachStmt, builder: _Builder, function: IRFunction, names: dict[str, str]) -> None:
        collection = self.lower_expression(statement.iterable, builder, function, names)
        if not collection.type.is_array:
            raise LoweringError("ARC522", "repeat-each lowering requires an array", statement.span)
        element_type = collection.type.element or IR_UNKNOWN
        collection_slot = self._new_slot(function, "__arc_repeat_each_collection", collection.type)
        index_slot = self._new_slot(function, "__arc_repeat_each_index", IR_INT)
        item_slot = self._new_slot(function, f"__arc_repeat_each_{statement.name}", element_type)
        zero = builder.emit("const", IR_INT, attributes={"value": 0})
        builder.emit("store", None, (collection,), {"slot": collection_slot})
        builder.emit("store", None, (zero,), {"slot": index_slot})

        header = builder.new_block("repeat_each_header")
        body = builder.new_block("repeat_each_body")
        exit_block = builder.new_block("repeat_each_exit")
        increment = builder.new_block("repeat_each_increment") if (
            not self._block_always_terminates(statement.body) or self._contains_loop_control(statement.body, ContinueStmt)
        ) else None
        builder.block.terminator = IRTerminator("jump", targets=(header.label,))

        builder.set_block(header)
        index = builder.emit("load", IR_INT, attributes={"slot": index_slot})
        current_collection = builder.emit("load", collection.type, attributes={"slot": collection_slot})
        length = builder.emit("member_length", IR_INT, (current_collection,))
        condition = builder.emit("binary", IR_BOOL, (index, length), {"operator": "<"})
        builder.block.terminator = IRTerminator("branch", (condition,), (body.label, exit_block.label))

        body_names = names.copy()
        body_names[statement.name] = item_slot
        if statement.index_name:
            body_names[statement.index_name] = index_slot
        self.loop_stack.append(_LoopTargets(exit_block.label, increment.label if increment else ""))
        builder.set_block(body)
        current_collection = builder.emit("load", collection.type, attributes={"slot": collection_slot})
        index = builder.emit("load", IR_INT, attributes={"slot": index_slot})
        item = builder.emit("index_load", element_type, (current_collection, index))
        builder.emit("store", None, (item,), {"slot": item_slot})
        self.lower_block(statement.body, builder, function, body_names)
        self.loop_stack.pop()
        if builder.block is not None and builder.block.terminator is None:
            if increment is None:
                raise LoweringError("ARC523", "repeat-each body has no reachable increment block", statement.span)
            builder.block.terminator = IRTerminator("jump", targets=(increment.label,))

        if increment is not None:
            builder.set_block(increment)
            index = builder.emit("load", IR_INT, attributes={"slot": index_slot})
            one = builder.emit("const", IR_INT, attributes={"value": 1})
            next_index = builder.emit("binary", IR_INT, (index, one), {"operator": "+"})
            builder.emit("store", None, (next_index,), {"slot": index_slot})
            builder.block.terminator = IRTerminator("jump", targets=(header.label,))
        builder.set_block(exit_block)

    def lower_condition(
        self,
        expression,
        builder: _Builder,
        function: IRFunction,
        names: dict[str, str],
        true_target: str,
        false_target: str,
    ) -> None:
        if isinstance(expression, Unary) and expression.operator == "!":
            self.lower_condition(expression.operand, builder, function, names, false_target, true_target)
            return
        if isinstance(expression, Binary) and expression.operator in {"&&", "and"}:
            right_block = builder.new_block("logic_rhs")
            self.lower_condition(expression.left, builder, function, names, right_block.label, false_target)
            builder.set_block(right_block)
            self.lower_condition(expression.right, builder, function, names, true_target, false_target)
            return
        if isinstance(expression, Binary) and expression.operator in {"||", "or"}:
            right_block = builder.new_block("logic_rhs")
            self.lower_condition(expression.left, builder, function, names, true_target, right_block.label)
            builder.set_block(right_block)
            self.lower_condition(expression.right, builder, function, names, true_target, false_target)
            return
        value = self.lower_expression(expression, builder, function, names)
        builder.block.terminator = IRTerminator("branch", (value,), (true_target, false_target))

    def lower_boolean_value(self, expression, builder: _Builder, function: IRFunction, names: dict[str, str]) -> IRValue:
        result_slot = self._new_slot(function, "__arc_boolean_result", IR_BOOL)
        join = builder.new_block("boolean_join")
        true_block = builder.new_block("boolean_true")
        false_block = builder.new_block("boolean_false")
        self.lower_condition(expression, builder, function, names, true_block.label, false_block.label)

        builder.set_block(true_block)
        true_value = builder.emit("const", IR_BOOL, attributes={"value": True})
        builder.emit("store", None, (true_value,), {"slot": result_slot})
        builder.block.terminator = IRTerminator("jump", targets=(join.label,))

        builder.set_block(false_block)
        false_value = builder.emit("const", IR_BOOL, attributes={"value": False})
        builder.emit("store", None, (false_value,), {"slot": result_slot})
        builder.block.terminator = IRTerminator("jump", targets=(join.label,))

        builder.set_block(join)
        return builder.emit("load", IR_BOOL, attributes={"slot": result_slot})

    def lower_expression(self, expression, builder: _Builder, function: IRFunction, names: dict[str, str], expected: IRType | None = None) -> IRValue:
        if isinstance(expression, Literal):
            type_value = {"int": IR_INT, "float": IR_FLOAT, "bool": IR_BOOL, "string": IR_STRING, "char": IR_CHAR}[expression.kind]
            return builder.emit("const", type_value, attributes={"value": expression.value})
        if isinstance(expression, Name):
            slot = names.get(expression.value)
            if slot is None or slot not in function.slots:
                raise LoweringError("ARC506", f"name `{expression.value}` has no IR slot", expression.span)
            return builder.emit("load", function.slots[slot], attributes={"slot": slot})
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
            if expression.operator in {"&&", "||", "and", "or"}:
                return self.lower_boolean_value(expression, builder, function, names)
            left = self.lower_expression(expression.left, builder, function, names)
            right = self.lower_expression(expression.right, builder, function, names)
            result_type = IR_BOOL if expression.operator in {"&&", "||", "and", "or", "==", "!=", "<", "<=", ">", ">="} else left.type
            opcode = "short_circuit" if expression.operator in {"&&", "||", "and", "or"} else "binary"
            return builder.emit(opcode, result_type, (left, right), {"operator": expression.operator})
        if isinstance(expression, Assign):
            value = self.lower_expression(expression.value, builder, function, names)
            if not isinstance(expression.target, Name):
                raise LoweringError("ARC509", "indexed/member assignment awaits later IR memory lowering", expression.span)
            slot = names.get(expression.target.value)
            if slot is None or slot not in function.slots:
                raise LoweringError("ARC506", f"name `{expression.target.value}` has no IR slot", expression.span)
            if expression.operator != "=":
                current = builder.emit("load", function.slots[slot], attributes={"slot": slot})
                operator = expression.operator[:-1]
                value_type = IR_BOOL if operator in {"==", "!=", "<", "<=", ">", ">="} else current.type
                value = builder.emit("binary", value_type, (current, value), {"operator": operator})
            builder.emit("store", None, (value,), {"slot": slot})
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
            if collection.type == IR_STRING:
                return builder.emit("index_load", IR_CHAR, (collection, index))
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

    @staticmethod
    def _if_always_terminates(statement: IfStmt) -> bool:
        return statement.else_block is not None and all(
            IRLowerer._block_always_terminates(body) for _, body in statement.branches
        ) and IRLowerer._block_always_terminates(statement.else_block)

    @staticmethod
    def _switch_always_terminates(statement: SwitchStmt) -> bool:
        return statement.default_block is not None and all(
            IRLowerer._block_always_terminates(option.body) for option in statement.options
        ) and IRLowerer._block_always_terminates(statement.default_block)

    @staticmethod
    def _block_always_terminates(block: Block | None) -> bool:
        if block is None or not block.statements:
            return False
        for statement in block.statements:
            if IRLowerer._statement_always_terminates(statement):
                return True
        return False

    @staticmethod
    def _statement_always_terminates(statement) -> bool:
        if isinstance(statement, (ReturnStmt, BreakStmt, ContinueStmt)):
            return True
        if isinstance(statement, Block):
            return IRLowerer._block_always_terminates(statement)
        if isinstance(statement, IfStmt):
            return IRLowerer._if_always_terminates(statement)
        if isinstance(statement, SwitchStmt):
            return IRLowerer._switch_always_terminates(statement)
        return False

    @staticmethod
    def _contains_loop_control(block: Block, control_type) -> bool:
        for statement in block.statements:
            if isinstance(statement, control_type):
                return True
            if isinstance(statement, IfStmt):
                if any(IRLowerer._contains_loop_control(child, control_type) for _, child in statement.branches):
                    return True
                if statement.else_block and IRLowerer._contains_loop_control(statement.else_block, control_type):
                    return True
            elif isinstance(statement, SwitchStmt):
                if any(IRLowerer._contains_loop_control(option.body, control_type) for option in statement.options):
                    return True
                if statement.default_block and IRLowerer._contains_loop_control(statement.default_block, control_type):
                    return True
            elif isinstance(statement, Block) and IRLowerer._contains_loop_control(statement, control_type):
                return True
            # Do not descend into nested loops: their break/continue belongs
            # to that nested loop, not to the loop currently being lowered.
        return False

    @staticmethod
    def _jump_if_open(builder: _Builder, target: str | None) -> None:
        if builder.block is not None and builder.block.terminator is None:
            if target is None:
                raise LoweringError("ARC524", "an open CFG path has no join target")
            builder.block.terminator = IRTerminator("jump", targets=(target,))

    @staticmethod
    def _new_slot(function: IRFunction, hint: str, type_value: IRType | None = None) -> str:
        slot = hint
        suffix = 1
        while slot in function.slots:
            slot = f"{hint}.{suffix}"
            suffix += 1
        if type_value is not None:
            function.slots[slot] = type_value
        return slot


def lower_program(program: Program) -> IRModule:
    return IRLowerer(program).lower()
