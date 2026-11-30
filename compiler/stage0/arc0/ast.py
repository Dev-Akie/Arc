# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

from dataclasses import dataclass, field, is_dataclass
from typing import Any

from .source import SourceSpan


@dataclass(frozen=True)
class TypeRef:
    name: str
    array: bool = False
    span: SourceSpan | None = None

    def display(self) -> str:
        return f"{self.name}[]" if self.array else self.name


@dataclass(frozen=True)
class Program:
    declarations: list[Any]
    span: SourceSpan | None = None


@dataclass(frozen=True)
class Parameter:
    name: str
    type_ref: TypeRef
    span: SourceSpan | None = None


@dataclass(frozen=True)
class FunctionDecl:
    name: str
    return_type: TypeRef
    parameters: list[Parameter]
    body: "Block"
    visibility: str = "internal"
    span: SourceSpan | None = None
    documentation: tuple[str, ...] = ()


@dataclass(frozen=True)
class Block:
    statements: list[Any]
    span: SourceSpan | None = None


@dataclass(frozen=True)
class VarDecl:
    name: str
    type_ref: TypeRef | None
    initializer: Any
    is_const: bool = False
    span: SourceSpan | None = None
    documentation: tuple[str, ...] = ()


@dataclass(frozen=True)
class ExprStmt:
    expression: Any
    span: SourceSpan | None = None


@dataclass(frozen=True)
class ReturnStmt:
    expression: Any | None
    span: SourceSpan | None = None


@dataclass(frozen=True)
class IfStmt:
    branches: list[tuple[Any, Block]]
    else_block: Block | None
    span: SourceSpan | None = None


@dataclass(frozen=True)
class SwitchOption:
    patterns: list[Any]
    guard: Any | None
    body: Block
    span: SourceSpan | None = None


@dataclass(frozen=True)
class SwitchStmt:
    expression: Any
    options: list[SwitchOption]
    default_block: Block | None
    span: SourceSpan | None = None


@dataclass(frozen=True)
class RepeatRangeStmt:
    name: str
    start: Any
    end: Any
    step: Any | None
    body: Block
    span: SourceSpan | None = None


@dataclass(frozen=True)
class RepeatEachStmt:
    name: str
    iterable: Any
    body: Block
    index_name: str | None = None
    span: SourceSpan | None = None


@dataclass(frozen=True)
class WhileStmt:
    condition: Any
    body: Block
    span: SourceSpan | None = None


@dataclass(frozen=True)
class DoWhileStmt:
    body: Block
    condition: Any
    span: SourceSpan | None = None


@dataclass(frozen=True)
class BreakStmt:
    span: SourceSpan | None = None


@dataclass(frozen=True)
class ContinueStmt:
    span: SourceSpan | None = None


@dataclass(frozen=True)
class Literal:
    kind: str
    value: Any
    span: SourceSpan | None = None
    interpolated: bool = True
    # Preserve numeric spelling and the frozen suffix/base decision through
    # the AST.  Later fixed-width type checking can use these fields without
    # changing the source-level token contract.
    numeric_lexeme: str | None = None
    numeric_base: int | None = None
    numeric_suffix: str | None = None


@dataclass(frozen=True)
class Name:
    value: str
    span: SourceSpan | None = None


@dataclass(frozen=True)
class ArrayLiteral:
    items: list[Any]
    span: SourceSpan | None = None


@dataclass(frozen=True)
class Unary:
    operator: str
    operand: Any
    span: SourceSpan | None = None


@dataclass(frozen=True)
class Binary:
    operator: str
    left: Any
    right: Any
    span: SourceSpan | None = None


@dataclass(frozen=True)
class Assign:
    target: Any
    operator: str
    value: Any
    span: SourceSpan | None = None


@dataclass(frozen=True)
class Call:
    callee: Any
    arguments: list[Any]
    span: SourceSpan | None = None


@dataclass(frozen=True)
class Index:
    collection: Any
    index: Any
    span: SourceSpan | None = None


@dataclass(frozen=True)
class Member:
    object: Any
    name: str
    span: SourceSpan | None = None


@dataclass(frozen=True)
class Conversion:
    expression: Any
    type_ref: TypeRef
    span: SourceSpan | None = None


def ast_to_data(value: Any) -> Any:
    if is_dataclass(value):
        result: dict[str, Any] = {"node": type(value).__name__}
        for key, child in value.__dict__.items():
            if key == "span":
                continue
            result[key] = ast_to_data(child)
        return result
    if isinstance(value, list):
        return [ast_to_data(item) for item in value]
    if isinstance(value, tuple):
        return [ast_to_data(item) for item in value]
    if isinstance(value, dict):
        return {key: ast_to_data(child) for key, child in value.items()}
    return value
