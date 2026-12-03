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


AST_NODE_TYPES: tuple[type, ...] = (
    TypeRef,
    Program,
    Parameter,
    FunctionDecl,
    Block,
    VarDecl,
    ExprStmt,
    ReturnStmt,
    IfStmt,
    SwitchOption,
    SwitchStmt,
    RepeatRangeStmt,
    RepeatEachStmt,
    WhileStmt,
    DoWhileStmt,
    BreakStmt,
    ContinueStmt,
    Literal,
    Name,
    ArrayLiteral,
    Unary,
    Binary,
    Assign,
    Call,
    Index,
    Member,
    Conversion,
)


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


def ast_children(value: Any) -> tuple[Any, ...]:
    """Return the immediate AST children owned by ``value``.

    AST nodes do not store parent pointers.  Ownership is represented by the
    dataclass fields that contain child nodes, including nested lists, tuples,
    and dictionaries.  Source-span metadata and documentation text are node
    metadata, not owned AST children.
    """

    if not is_dataclass(value) or not hasattr(value, "span"):
        return ()
    children: list[Any] = []

    def collect(candidate: Any) -> None:
        if is_dataclass(candidate) and hasattr(candidate, "span"):
            children.append(candidate)
        elif isinstance(candidate, (list, tuple)):
            for item in candidate:
                collect(item)
        elif isinstance(candidate, dict):
            for item in candidate.values():
                collect(item)

    for key, child in value.__dict__.items():
        if key in {"span", "documentation"}:
            continue
        collect(child)
    return tuple(children)


def validate_ast(root: Any) -> None:
    """Validate parsed-AST span identity, containment, and ownership rules.

    A parsed AST is a rooted tree: every child is owned by exactly one parent,
    child spans use the same immutable ``SourceFile`` identity as their parent,
    and each child span is contained by its parent's span.  Parent pointers are
    deliberately not stored, so this validation remains a separate structural
    check and cannot introduce cycles into the AST representation.
    """

    seen: set[int] = set()

    def visit(node: Any, parent: Any | None) -> None:
        if not is_dataclass(node) or not hasattr(node, "span"):
            raise ValueError(f"AST child is not a source-spanned node: {type(node).__name__}")
        span = getattr(node, "span")
        if span is None:
            raise ValueError(f"missing source span on {type(node).__name__}")
        if not isinstance(span, SourceSpan):
            raise ValueError(f"invalid source span on {type(node).__name__}")
        if span.start < 0 or span.end < span.start or span.end > len(span.source.text):
            raise ValueError(f"invalid source span range on {type(node).__name__}")
        if id(node) in seen:
            raise ValueError("AST child is owned by more than one parent")
        seen.add(id(node))

        if parent is not None:
            parent_span = getattr(parent, "span")
            if parent_span is None:
                raise ValueError(f"missing source span on {type(parent).__name__}")
            if span.source is not parent_span.source:
                raise ValueError("AST parent and child spans must use the same source")
            if not (parent_span.start <= span.start <= span.end <= parent_span.end):
                raise ValueError("AST child span must be contained by its parent span")

        for child in ast_children(node):
            visit(child, node)

    visit(root, None)
