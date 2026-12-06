# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import math
from dataclasses import dataclass
from enum import Enum
from types import MappingProxyType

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
from .diagnostics import DiagnosticBag, DiagnosticSeverity


class PrimitiveKind(str, Enum):
    """Canonical Arc 0.1 primitive identity, independent of source aliases."""

    BOOL = "bool"
    I8 = "i8"
    I16 = "i16"
    I32 = "i32"
    I64 = "i64"
    I128 = "i128"
    U8 = "u8"
    U16 = "u16"
    U32 = "u32"
    U64 = "u64"
    U128 = "u128"
    F32 = "f32"
    F64 = "f64"
    STRING = "string"
    CHAR = "char"
    VOID = "void"


@dataclass(frozen=True)
class ArcType:
    # `name` preserves the source spelling for diagnostics and exact source
    # policies; `primitive` is the canonical internal representation tag.
    name: str
    element: "ArcType | None" = None
    primitive: PrimitiveKind | None = None

    @property
    def is_array(self) -> bool:
        return self.element is not None

    def display(self) -> str:
        return f"{self.element.display()}[]" if self.element else self.name


BOOL = ArcType("bool", primitive=PrimitiveKind.BOOL)
I8 = ArcType("i8", primitive=PrimitiveKind.I8)
I16 = ArcType("i16", primitive=PrimitiveKind.I16)
I32 = ArcType("i32", primitive=PrimitiveKind.I32)
I64 = ArcType("i64", primitive=PrimitiveKind.I64)
I128 = ArcType("i128", primitive=PrimitiveKind.I128)
U8 = ArcType("u8", primitive=PrimitiveKind.U8)
U16 = ArcType("u16", primitive=PrimitiveKind.U16)
U32 = ArcType("u32", primitive=PrimitiveKind.U32)
U64 = ArcType("u64", primitive=PrimitiveKind.U64)
U128 = ArcType("u128", primitive=PrimitiveKind.U128)
F32 = ArcType("f32", primitive=PrimitiveKind.F32)
F64 = ArcType("f64", primitive=PrimitiveKind.F64)
STRING = ArcType("string", primitive=PrimitiveKind.STRING)
CHAR = ArcType("char", primitive=PrimitiveKind.CHAR)
VOID = ArcType("void", primitive=PrimitiveKind.VOID)
# Stable source aliases retain their spelling while using the canonical tag.
INT = ArcType("int", primitive=PrimitiveKind.I64)
FLOAT = ArcType("float", primitive=PrimitiveKind.F64)
UNKNOWN = ArcType("unknown")

SIGNED_INTEGER_NAMES = ("i8", "i16", "i32", "i64", "i128")
UNSIGNED_INTEGER_NAMES = ("u8", "u16", "u32", "u64", "u128")
FLOAT_NAMES = ("f32", "f64")
CANONICAL_PRIMITIVE_NAMES = tuple(kind.value for kind in PrimitiveKind)
PRIMITIVE_TYPE_NAMES = frozenset(
    {"bool", *SIGNED_INTEGER_NAMES, *UNSIGNED_INTEGER_NAMES, *FLOAT_NAMES, "string"}
)

# ``int`` and ``float`` remain stable beginner-facing spellings.  They are
# aliases for the frozen i64/f64 representations, but the exact Task 38
# entry-point spelling is checked separately as ``int main()``.
TYPE_REGISTRY = {
    "bool": BOOL,
    "i8": I8,
    "i16": I16,
    "i32": I32,
    "i64": I64,
    "i128": I128,
    "u8": U8,
    "u16": U16,
    "u32": U32,
    "u64": U64,
    "u128": U128,
    "f32": F32,
    "f64": F64,
    "string": STRING,
    "char": CHAR,
    "void": VOID,
    "int": INT,
    "float": FLOAT,
}
CANONICAL_PRIMITIVE_TYPES = MappingProxyType(
    {kind: TYPE_REGISTRY[kind.value] for kind in PrimitiveKind}
)


def canonical_type_name(type_value: ArcType) -> str:
    """Return the stable representation name used for type compatibility."""

    if type_value.primitive is not None:
        return type_value.primitive.value
    return {"int": "i64", "float": "f64"}.get(type_value.name, type_value.name)


def is_integer_type(type_value: ArcType) -> bool:
    return canonical_type_name(type_value) in {*SIGNED_INTEGER_NAMES, *UNSIGNED_INTEGER_NAMES}


def is_signed_integer_type(type_value: ArcType) -> bool:
    return canonical_type_name(type_value) in set(SIGNED_INTEGER_NAMES)


def is_unsigned_integer_type(type_value: ArcType) -> bool:
    return canonical_type_name(type_value) in set(UNSIGNED_INTEGER_NAMES)


def is_float_type(type_value: ArcType) -> bool:
    return canonical_type_name(type_value) in set(FLOAT_NAMES)


def is_numeric_type(type_value: ArcType) -> bool:
    return is_integer_type(type_value) or is_float_type(type_value)


def array_of(element: ArcType) -> ArcType:
    return ArcType("array", element)


def same_type(left: ArcType, right: ArcType) -> bool:
    """Apply Arc 0.1's exact primitive-tag and recursive array identity rule."""

    if left.element is not None or right.element is not None:
        return (
            left.element is not None
            and right.element is not None
            and same_type(left.element, right.element)
        )
    if left.primitive is not None or right.primitive is not None:
        return (
            left.primitive is not None
            and right.primitive is not None
            and left.primitive is right.primitive
        )
    return left.name == right.name


def type_from_ref(ref: TypeRef, diagnostics: DiagnosticBag) -> ArcType:
    base = TYPE_REGISTRY.get(ref.name)
    if base is None:
        diagnostics.add("ARC300", f"unknown type `{ref.name}`", ref.span)
        return UNKNOWN
    if ref.array:
        if base == VOID:
            diagnostics.add("ARC301", "`void[]` is not a valid type", ref.span)
            return UNKNOWN
        return array_of(base)
    return base


def _one_edit_apart(left: str, right: str) -> bool:
    """Return whether two names differ by exactly one insertion, deletion, or substitution."""

    if left == right or abs(len(left) - len(right)) > 1:
        return False
    if len(left) == len(right):
        return sum(a != b for a, b in zip(left, right)) == 1

    shorter, longer = sorted((left, right), key=len)
    short_index = long_index = 0
    skipped = False
    while short_index < len(shorter) and long_index < len(longer):
        if shorter[short_index] == longer[long_index]:
            short_index += 1
            long_index += 1
            continue
        if skipped:
            return False
        skipped = True
        long_index += 1
    return True


def _unique_name_suggestion(name: str, candidates) -> str | None:
    """Suggest only one exact one-edit candidate; never choose between ties."""

    matches = sorted(candidate for candidate in set(candidates) if _one_edit_apart(name, candidate))
    return matches[0] if len(matches) == 1 else None


def _visible_symbols(scope: "Scope") -> dict[str, "Symbol"]:
    """Return visible bindings, with nearer scopes shadowing their parents."""

    visible: dict[str, Symbol] = {}
    current: Scope | None = scope
    while current is not None:
        for name, symbol in current.values.items():
            visible.setdefault(name, symbol)
        current = current.parent
    return visible


@dataclass
class Symbol:
    name: str
    type: ArcType
    mutable: bool
    span: object | None = None


class Scope:
    def __init__(self, parent: "Scope | None" = None) -> None:
        self.parent = parent
        self.values: dict[str, Symbol] = {}

    def declare(self, symbol: Symbol) -> bool:
        if symbol.name in self.values:
            return False
        self.values[symbol.name] = symbol
        return True

    def lookup(self, name: str) -> Symbol | None:
        current: Scope | None = self
        while current:
            if name in current.values:
                return current.values[name]
            current = current.parent
        return None


@dataclass(frozen=True)
class FunctionSignature:
    name: str
    parameters: tuple[ArcType, ...]
    return_type: ArcType
    declaration: FunctionDecl


@dataclass(frozen=True)
class ReturnFlow:
    falls_through: bool = True
    returns: bool = False
    breaks: bool = False
    continues: bool = False


class Checker:
    def __init__(self, diagnostics: DiagnosticBag | None = None) -> None:
        self.diagnostics = diagnostics or DiagnosticBag()
        self.functions: dict[str, FunctionSignature] = {}
        self.global_scope = Scope()
        self.current_function: FunctionSignature | None = None
        self.loop_depth = 0
        self.initializing_bindings: list[tuple[Scope, str]] = []

    def check(self, program: Program) -> bool:
        for declaration in program.declarations:
            if isinstance(declaration, FunctionDecl):
                if declaration.name in self.functions:
                    self.diagnostics.add("ARC302", f"duplicate function `{declaration.name}`", declaration.span)
                    continue
                params = tuple(type_from_ref(parameter.type_ref, self.diagnostics) for parameter in declaration.parameters)
                return_type = type_from_ref(declaration.return_type, self.diagnostics)
                self.functions[declaration.name] = FunctionSignature(declaration.name, params, return_type, declaration)
        main = self.functions.get("main")
        if main is None:
            self.diagnostics.add("ARC303", "program must define `public int main()`")
        else:
            if main.declaration.visibility != "public":
                self.diagnostics.add("ARC304", "the `main` function must be public", main.declaration.span)
            if main.parameters:
                self.diagnostics.add("ARC305", "`main` must not declare parameters", main.declaration.span)
            # Task 38 freezes the entry-point spelling, not merely its
            # representation: ``public i64 main()`` is not the canonical
            # public entry point even though ``int`` is the stable i64 alias.
            if main.return_type.name != "int":
                self.diagnostics.add("ARC306", "`main` must return `int`", main.declaration.span)

        for declaration in program.declarations:
            if isinstance(declaration, VarDecl):
                self.check_variable(declaration, self.global_scope)
                continue
            if isinstance(declaration, FunctionDecl):
                self.check_function(declaration)
        return not self.diagnostics.has_errors

    def check_function(self, declaration: FunctionDecl) -> None:
        signature = self.functions.get(declaration.name)
        if signature is None:
            return
        previous = self.current_function
        self.current_function = signature
        scope = Scope(self.global_scope)
        for parameter, parameter_type in zip(declaration.parameters, signature.parameters):
            if not scope.declare(Symbol(parameter.name, parameter_type, True, parameter.span)):
                self.diagnostics.add("ARC307", f"duplicate parameter `{parameter.name}`", parameter.span)
        self.check_block(declaration.body, scope)
        return_flow = self.return_flow_block(declaration.body)
        if not same_type(signature.return_type, VOID) and return_flow.falls_through:
            self.diagnostics.add("ARC308", f"function `{declaration.name}` may finish without returning `{signature.return_type.display()}`", declaration.span)
        self.current_function = previous

    @staticmethod
    def merge_return_flows(flows: list[ReturnFlow]) -> ReturnFlow:
        if not flows:
            return ReturnFlow()
        return ReturnFlow(
            falls_through=any(flow.falls_through for flow in flows),
            returns=any(flow.returns for flow in flows),
            breaks=any(flow.breaks for flow in flows),
            continues=any(flow.continues for flow in flows),
        )

    def return_flow_block(self, block: Block) -> ReturnFlow:
        flow = ReturnFlow()
        for statement in block.statements:
            if not flow.falls_through:
                break
            next_flow = self.return_flow_statement(statement)
            flow = ReturnFlow(
                falls_through=next_flow.falls_through,
                returns=flow.returns or next_flow.returns,
                breaks=flow.breaks or next_flow.breaks,
                continues=flow.continues or next_flow.continues,
            )
        return flow

    def return_flow_statement(self, statement: object) -> ReturnFlow:
        if isinstance(statement, ReturnStmt):
            return ReturnFlow(falls_through=False, returns=True)
        if isinstance(statement, BreakStmt):
            return ReturnFlow(falls_through=False, breaks=True)
        if isinstance(statement, ContinueStmt):
            return ReturnFlow(falls_through=False, continues=True)
        if isinstance(statement, Block):
            return self.return_flow_block(statement)
        if isinstance(statement, IfStmt):
            branches = [self.return_flow_block(body) for _, body in statement.branches]
            if statement.else_block is None:
                branches.append(ReturnFlow())
            else:
                branches.append(self.return_flow_block(statement.else_block))
            return self.merge_return_flows(branches)
        if isinstance(statement, SwitchStmt):
            branches = [self.return_flow_block(option.body) for option in statement.options]
            if statement.default_block is None:
                branches.append(ReturnFlow())
            else:
                branches.append(self.return_flow_block(statement.default_block))
            return self.merge_return_flows(branches)
        if isinstance(statement, WhileStmt):
            body_flow = self.return_flow_block(statement.body)
            if (
                isinstance(statement.condition, Literal)
                and statement.condition.kind == "bool"
                and statement.condition.value is True
            ):
                # A literal-true loop cannot reach its end except by break.
                return ReturnFlow(falls_through=body_flow.breaks, returns=body_flow.returns)
            # Other pre-test loops can execute zero times; consume transfers.
            return ReturnFlow(falls_through=True, returns=body_flow.returns)
        if isinstance(statement, RepeatEachStmt):
            body_flow = self.return_flow_block(statement.body)
            # The collection may be empty, so the body cannot establish a return.
            return ReturnFlow(falls_through=True, returns=body_flow.returns)
        if isinstance(statement, (DoWhileStmt, RepeatRangeStmt)):
            body_flow = self.return_flow_block(statement.body)
            # do-while and inclusive repeat-range execute at least once. A
            # normal exit, break, or continue can still reach the loop end.
            if (
                isinstance(statement, DoWhileStmt)
                and isinstance(statement.condition, Literal)
                and statement.condition.kind == "bool"
                and statement.condition.value is True
            ):
                can_exit_without_return = body_flow.breaks
            else:
                can_exit_without_return = (
                    body_flow.falls_through or body_flow.breaks or body_flow.continues
                )
            return ReturnFlow(
                falls_through=can_exit_without_return,
                returns=body_flow.returns,
            )
        # Declarations and expression statements complete normally.
        return ReturnFlow()

    def check_block(self, block: Block, parent: Scope) -> bool:
        scope = Scope(parent)
        always_returns = False
        flow = ReturnFlow()
        for statement in block.statements:
            if not flow.falls_through:
                self.diagnostics.add(
                    "ARC360",
                    "unreachable statement",
                    getattr(statement, "span", None),
                    severity=DiagnosticSeverity.WARNING,
                )
            statement_returns = self.check_statement(statement, scope)
            if statement_returns:
                always_returns = True
            if flow.falls_through:
                if isinstance(statement, (BreakStmt, ContinueStmt)) and self.loop_depth == 0:
                    # An invalid transfer has no legal edge in the source
                    # program, so do not let it make later statements appear
                    # unreachable in established diagnostic fixtures.
                    next_flow = ReturnFlow()
                else:
                    next_flow = self.return_flow_statement(statement)
                flow = ReturnFlow(
                    falls_through=next_flow.falls_through,
                    returns=flow.returns or next_flow.returns,
                    breaks=flow.breaks or next_flow.breaks,
                    continues=flow.continues or next_flow.continues,
                )
        return always_returns

    def check_statement(self, statement: object, scope: Scope) -> bool:
        if isinstance(statement, VarDecl):
            self.check_variable(statement, scope)
            return False
        if isinstance(statement, ExprStmt):
            self.check_expression(statement.expression, scope)
            return False
        if isinstance(statement, ReturnStmt):
            if self.current_function is None:
                self.diagnostics.add("ARC309", "`return` is only valid inside a function", statement.span)
                return True
            if statement.expression is None:
                if not same_type(self.current_function.return_type, VOID):
                    self.diagnostics.add("ARC310", f"expected a return value of type `{self.current_function.return_type.display()}`", statement.span)
            else:
                actual = self.check_expression(statement.expression, scope)
                if same_type(self.current_function.return_type, VOID):
                    self.diagnostics.add("ARC311", "a `void` function cannot return a value", statement.span)
                elif not same_type(actual, self.current_function.return_type):
                    self.diagnostics.add("ARC312", f"return type mismatch: expected `{self.current_function.return_type.display()}`, got `{actual.display()}`", statement.span)
            return True
        if isinstance(statement, Block):
            return self.check_block(statement, scope)
        if isinstance(statement, IfStmt):
            branch_returns = []
            for condition, body in statement.branches:
                condition_type = self.check_expression(condition, scope)
                self.require_bool(condition_type, condition.span, "if condition")
                branch_returns.append(self.check_block(body, scope))
            if statement.else_block is None:
                self.check_statementless_block(statement.else_block)
                return False
            branch_returns.append(self.check_block(statement.else_block, scope))
            return all(branch_returns)
        if isinstance(statement, SwitchStmt):
            switch_type = self.check_expression(statement.expression, scope)
            seen: set[str] = set()
            branch_returns = []
            for option in statement.options:
                for pattern in option.patterns:
                    pattern_type = self.check_expression(pattern, scope)
                    if not same_type(pattern_type, switch_type):
                        self.diagnostics.add("ARC313", f"switch option type `{pattern_type.display()}` does not match `{switch_type.display()}`", pattern.span)
                    key = self.constant_key(pattern)
                    if key is not None and key in seen:
                        self.diagnostics.add("ARC314", "duplicate switch option", pattern.span)
                    if key is not None:
                        seen.add(key)
                if option.guard is not None:
                    guard_type = self.check_expression(option.guard, scope)
                    self.require_bool(guard_type, option.guard.span, "switch guard")
                branch_returns.append(self.check_block(option.body, scope))
            if statement.default_block is not None:
                branch_returns.append(self.check_block(statement.default_block, scope))
            return statement.default_block is not None and bool(branch_returns) and all(branch_returns)
        if isinstance(statement, RepeatRangeStmt):
            for expression in (statement.start, statement.end, statement.step):
                if expression is not None:
                    self.require_int(self.check_expression(expression, scope), expression.span, "repeat range expression")
            self.loop_depth += 1
            loop_scope = Scope(scope)
            loop_scope.declare(Symbol(statement.name, INT, False, statement.span))
            self.check_block(statement.body, loop_scope)
            self.loop_depth -= 1
            return False
        if isinstance(statement, RepeatEachStmt):
            iterable_type = self.check_expression(statement.iterable, scope)
            if not iterable_type.is_array:
                self.diagnostics.add("ARC315", "`repeat each` requires an array expression", statement.iterable.span)
                element_type = UNKNOWN
            else:
                element_type = iterable_type.element or UNKNOWN
            self.loop_depth += 1
            loop_scope = Scope(scope)
            loop_scope.declare(Symbol(statement.name, element_type, False, statement.span))
            if statement.index_name:
                loop_scope.declare(Symbol(statement.index_name, INT, False, statement.span))
            self.check_block(statement.body, loop_scope)
            self.loop_depth -= 1
            return False
        if isinstance(statement, WhileStmt):
            self.require_bool(self.check_expression(statement.condition, scope), statement.condition.span, "while condition")
            self.loop_depth += 1
            self.check_block(statement.body, scope)
            self.loop_depth -= 1
            return False
        if isinstance(statement, DoWhileStmt):
            self.loop_depth += 1
            self.check_block(statement.body, scope)
            self.loop_depth -= 1
            self.require_bool(self.check_expression(statement.condition, scope), statement.condition.span, "do-while condition")
            return False
        if isinstance(statement, (BreakStmt, ContinueStmt)):
            if self.loop_depth == 0:
                self.diagnostics.add("ARC316", f"`{type(statement).__name__.replace('Stmt', '').lower()}` is only valid inside a loop", statement.span)
            return False
        self.diagnostics.add("ARC317", f"unsupported statement `{type(statement).__name__}`", getattr(statement, "span", None))
        return False

    def check_statementless_block(self, block) -> None:
        return

    def check_variable(self, declaration: VarDecl, scope: Scope) -> None:
        declared = type_from_ref(declaration.type_ref, self.diagnostics) if declaration.type_ref else None
        tracks_self_read = declaration.name not in scope.values and scope.lookup(declaration.name) is None
        if tracks_self_read:
            self.initializing_bindings.append((scope, declaration.name))
        try:
            actual = self.check_expression(declaration.initializer, scope, declared)
        finally:
            if tracks_self_read:
                self.initializing_bindings.pop()
        if declared is None:
            declared = actual
        if declaration.type_ref and not same_type(actual, declared):
            self.diagnostics.add("ARC318", f"initializer type `{actual.display()}` does not match declared type `{declared.display()}`", declaration.initializer.span)
        if same_type(declared, VOID):
            self.diagnostics.add("ARC319", "a variable cannot have type `void`", declaration.span)
        if not scope.declare(Symbol(declaration.name, declared, not declaration.is_const, declaration.span)):
            self.diagnostics.add("ARC320", f"duplicate declaration `{declaration.name}` in the same scope", declaration.span)

    def check_expression(self, expression: object, scope: Scope, expected: ArcType | None = None) -> ArcType:
        if isinstance(expression, Literal):
            types = {"int": INT, "float": FLOAT, "bool": BOOL, "string": STRING, "char": CHAR}
            result = types.get(expression.kind, UNKNOWN)
            if expression.numeric_suffix not in {None, "i64", "f64"}:
                self.diagnostics.add(
                    "ARC350",
                    f"numeric suffix `{expression.numeric_suffix}` requires a fixed-width type not yet available in the Stage 0 subset",
                    expression.span,
                )
            if expression.kind == "int" and isinstance(expression.value, int) and not -(2**63) <= expression.value <= 2**63 - 1:
                self.diagnostics.add("ARC321", "integer literal is outside the signed 64-bit range", expression.span)
            if expression.kind == "float" and isinstance(expression.value, float) and not math.isfinite(expression.value):
                self.diagnostics.add("ARC352", "floating-point literal is outside the finite f64 range", expression.span)
            if expression.kind == "char" and not isinstance(expression.value, str):
                self.diagnostics.add("ARC322", "invalid character literal", expression.span)
            return result
        if isinstance(expression, Name):
            symbol = scope.lookup(expression.value)
            if symbol is None:
                if any(
                    initializing_scope is scope and initializing_name == expression.value
                    for initializing_scope, initializing_name in self.initializing_bindings
                ):
                    self.diagnostics.add(
                        "ARC353",
                        f"binding `{expression.value}` is read before initialization",
                        expression.span,
                    )
                elif expression.value in self.functions:
                    self.diagnostics.add("ARC323", f"function `{expression.value}` must be called", expression.span)
                else:
                    suggestion = _unique_name_suggestion(expression.value, _visible_symbols(scope))
                    hint = f"Did you mean `{suggestion}`?" if suggestion is not None else None
                    self.diagnostics.add("ARC324", f"unknown name `{expression.value}`", expression.span, hint=hint)
                return UNKNOWN
            return symbol.type
        if isinstance(expression, ArrayLiteral):
            if not expression.items:
                if expected and expected.is_array:
                    return expected
                self.diagnostics.add("ARC325", "an empty array literal needs an explicit array type", expression.span)
                return array_of(UNKNOWN)
            first = self.check_expression(expression.items[0], scope)
            for item in expression.items[1:]:
                item_type = self.check_expression(item, scope)
                if not same_type(first, item_type):
                    self.diagnostics.add("ARC326", "array literal items must have one common type", item.span)
            return array_of(first)
        if isinstance(expression, Unary):
            operand_type = self.check_expression(expression.operand, scope)
            if expression.operator == "!":
                self.require_bool(operand_type, expression.operand.span, "`!` operand")
                return BOOL
            if expression.operator in {"+", "-"}:
                if not is_numeric_type(operand_type):
                    self.diagnostics.add("ARC327", f"unary `{expression.operator}` requires a numeric operand", expression.span)
                return operand_type
        if isinstance(expression, Binary):
            if expression.operator in {"&&", "||", "and", "or"}:
                self.require_bool(self.check_expression(expression.left, scope), expression.left.span, "logical operand")
                self.require_bool(self.check_expression(expression.right, scope), expression.right.span, "logical operand")
                return BOOL
            left = self.check_expression(expression.left, scope)
            right = self.check_expression(expression.right, scope)
            if expression.operator in {"+", "-", "*", "/", "%"}:
                if expression.operator == "+" and same_type(left, STRING) and same_type(right, STRING):
                    return STRING
                if not is_numeric_type(left) or not same_type(left, right):
                    self.diagnostics.add("ARC328", f"operator `{expression.operator}` requires matching numeric operands", expression.span)
                    return UNKNOWN
                return left
            if expression.operator in {"==", "!=", "<", "<=", ">", ">="}:
                if not same_type(left, right):
                    self.diagnostics.add("ARC329", "comparison operands must have matching types", expression.span)
                if expression.operator not in {"==", "!="} and not (is_numeric_type(left) or same_type(left, STRING)):
                    self.diagnostics.add("ARC330", "ordering comparison requires numbers or strings", expression.span)
                return BOOL
        if isinstance(expression, Assign):
            target_type = self.check_lvalue(expression.target, scope)
            value_type = self.check_expression(expression.value, scope)
            if expression.operator != "=" and expression.operator in {"+=", "-=", "*=", "/=", "%="}:
                if expression.operator == "+=" and same_type(target_type, STRING) and same_type(value_type, STRING):
                    return target_type
                if not is_numeric_type(target_type) or not same_type(target_type, value_type):
                    self.diagnostics.add("ARC331", f"compound assignment `{expression.operator}` requires matching numeric types", expression.span)
            elif not same_type(target_type, value_type):
                self.diagnostics.add("ARC332", f"assignment type mismatch: `{target_type.display()}` cannot receive `{value_type.display()}`", expression.span)
            return target_type
        if isinstance(expression, Call):
            return self.check_call(expression, scope)
        if isinstance(expression, Index):
            collection_type = self.check_expression(expression.collection, scope)
            index_type = self.check_expression(expression.index, scope)
            self.require_int(index_type, expression.index.span, "array or string index")
            if same_type(collection_type, STRING):
                return CHAR
            if not collection_type.is_array:
                self.diagnostics.add("ARC333", "indexing requires an array", expression.collection.span)
                return UNKNOWN
            return collection_type.element or UNKNOWN
        if isinstance(expression, Member):
            object_type = self.check_expression(expression.object, scope)
            if object_type.is_array and expression.name == "length":
                return INT
            if same_type(object_type, STRING) and expression.name == "length":
                return INT
            self.diagnostics.add("ARC334", f"type `{object_type.display()}` has no member `{expression.name}`", expression.span)
            return UNKNOWN
        if isinstance(expression, Conversion):
            source_type = self.check_expression(expression.expression, scope)
            target_type = type_from_ref(expression.type_ref, self.diagnostics)
            if not self.valid_conversion(source_type, target_type):
                self.diagnostics.add("ARC335", f"no safe conversion from `{source_type.display()}` to `{target_type.display()}`", expression.span)
            return target_type
        self.diagnostics.add("ARC336", f"unsupported expression `{type(expression).__name__}`", getattr(expression, "span", None))
        return UNKNOWN

    def check_call(self, expression: Call, scope: Scope) -> ArcType:
        if isinstance(expression.callee, Name):
            name = expression.callee.value
            if name == "print":
                if len(expression.arguments) != 1:
                    self.diagnostics.add("ARC337", "`print` expects exactly one argument", expression.span)
                for argument in expression.arguments:
                    self.check_expression(argument, scope)
                return VOID
            if name == "input":
                if len(expression.arguments) > 1:
                    self.diagnostics.add("ARC338", "`input` accepts zero or one argument", expression.span)
                for argument in expression.arguments:
                    argument_type = self.check_expression(argument, scope)
                    if not same_type(argument_type, STRING):
                        self.diagnostics.add("ARC339", "`input` prompt must be a string", argument.span)
                return STRING
            signature = self.functions.get(name)
            if signature is None:
                suggestion = _unique_name_suggestion(
                    name,
                    {*self.functions, "print", "input"},
                )
                hint = f"Did you mean `{suggestion}`?" if suggestion is not None else None
                self.diagnostics.add("ARC340", f"unknown function `{name}`", expression.callee.span, hint=hint)
                for argument in expression.arguments:
                    self.check_expression(argument, scope)
                return UNKNOWN
            if len(expression.arguments) != len(signature.parameters):
                self.diagnostics.add("ARC341", f"function `{name}` expects {len(signature.parameters)} argument(s), got {len(expression.arguments)}", expression.span)
            for argument, parameter_type in zip(expression.arguments, signature.parameters):
                argument_type = self.check_expression(argument, scope, parameter_type)
                if not same_type(argument_type, parameter_type):
                    self.diagnostics.add("ARC342", f"argument type `{argument_type.display()}` does not match `{parameter_type.display()}`", argument.span)
            for argument in expression.arguments[len(signature.parameters):]:
                self.check_expression(argument, scope)
            return signature.return_type
        self.diagnostics.add("ARC343", "only named function calls are supported in Arc 0.1", expression.callee.span)
        for argument in expression.arguments:
            self.check_expression(argument, scope)
        return UNKNOWN

    def check_lvalue(self, expression: object, scope: Scope) -> ArcType:
        if isinstance(expression, Name):
            symbol = scope.lookup(expression.value)
            if symbol is None:
                mutable_names = (
                    name for name, candidate in _visible_symbols(scope).items() if candidate.mutable
                )
                suggestion = _unique_name_suggestion(expression.value, mutable_names)
                hint = f"Did you mean `{suggestion}`?" if suggestion is not None else None
                self.diagnostics.add(
                    "ARC344",
                    f"unknown assignment target `{expression.value}`",
                    expression.span,
                    hint=hint,
                )
                return UNKNOWN
            if not symbol.mutable:
                self.diagnostics.add("ARC345", f"cannot assign to immutable binding `{expression.value}`", expression.span)
            return symbol.type
        if isinstance(expression, Index):
            collection_type = self.check_expression(expression.collection, scope)
            index_type = self.check_expression(expression.index, scope)
            self.require_int(index_type, expression.index.span, "array or string index")
            if same_type(collection_type, STRING):
                self.diagnostics.add("ARC346", "string elements are read-only assignment targets", expression.span)
                return CHAR
            if not collection_type.is_array:
                self.diagnostics.add("ARC333", "indexing requires an array", expression.collection.span)
                return UNKNOWN
            return collection_type.element or UNKNOWN
        if isinstance(expression, Member):
            self.diagnostics.add("ARC346", "member assignment is not available in the Arc 0.1 subset", expression.span)
            return self.check_expression(expression, scope)
        self.diagnostics.add("ARC347", "invalid assignment target", getattr(expression, "span", None))
        return UNKNOWN

    @staticmethod
    def valid_conversion(source: ArcType, target: ArcType) -> bool:
        if source == UNKNOWN or target == UNKNOWN:
            return True
        if same_type(source, target):
            return True
        if is_numeric_type(source) and (is_numeric_type(target) or same_type(target, STRING)):
            return True
        if same_type(source, STRING) and (is_numeric_type(target) or same_type(target, BOOL) or same_type(target, CHAR)):
            return True
        if source == CHAR and target == STRING:
            return True
        return False

    def require_bool(self, actual: ArcType, span, context: str) -> None:
        if not same_type(actual, BOOL) and actual != UNKNOWN:
            self.diagnostics.add("ARC348", f"{context} must have type `bool`, got `{actual.display()}`", span)

    def require_int(self, actual: ArcType, span, context: str) -> None:
        if not is_integer_type(actual) and actual != UNKNOWN:
            self.diagnostics.add("ARC349", f"{context} must have type `int`, got `{actual.display()}`", span)

    @staticmethod
    def constant_key(expression: object) -> str | None:
        if isinstance(expression, Literal):
            return f"{expression.kind}:{expression.value!r}"
        return None
