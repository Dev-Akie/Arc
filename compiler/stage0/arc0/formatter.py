# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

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
from .pipeline import compile_source


def _with_leading_spdx_header(source: str, formatted: str) -> str:
    """Keep the owned license header while formatting the Arc program body."""
    header: list[str] = []
    for line in source.splitlines():
        stripped = line.strip()
        if stripped.startswith("// SPDX-License-Identifier:"):
            header.append(stripped)
            continue
        if header and not stripped:
            continue
        break
    if not header:
        return formatted
    return "\n".join(header) + "\n\n" + formatted.lstrip("\n")


def format_source(text: str, path: str = "<memory>") -> tuple[str | None, object]:
    result = compile_source(text, path)
    if not result.ok:
        return None, result.diagnostics
    return _with_leading_spdx_header(text, format_program(result.program)), result.diagnostics


def format_program(program: Program) -> str:
    lines: list[str] = []
    for declaration in program.declarations:
        lines.extend(format_declaration(declaration, 0))
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def format_declaration(declaration, level: int) -> list[str]:
    return _format_documentation(declaration, level) + _format_declaration_body(declaration, level)


def _format_declaration_body(declaration, level: int) -> list[str]:
    indent = "    " * level
    if isinstance(declaration, FunctionDecl):
        visibility = "" if declaration.visibility == "internal" else declaration.visibility + " "
        params = ", ".join(f"{format_type(parameter.type_ref)} {parameter.name}" for parameter in declaration.parameters)
        lines = [f"{indent}{visibility}{format_type(declaration.return_type)} {declaration.name}({params}) {{"]
        lines.extend(format_block_contents(declaration.body, level + 1))
        lines.append(f"{indent}}};")
        return lines
    if isinstance(declaration, VarDecl):
        return [indent + format_var(declaration) + ";"]
    return [indent + f"/* unsupported {type(declaration).__name__} */"]


def format_block_contents(block: Block, level: int) -> list[str]:
    lines: list[str] = []
    for statement in block.statements:
        lines.extend(format_statement(statement, level))
    return lines


def format_statement(statement, level: int) -> list[str]:
    return _format_documentation(statement, level) + _format_statement_body(statement, level)


def _format_statement_body(statement, level: int) -> list[str]:
    indent = "    " * level
    if isinstance(statement, Block):
        lines = [indent + "{"]
        lines.extend(format_block_contents(statement, level + 1))
        lines.append(indent + "};")
        return lines
    if isinstance(statement, VarDecl):
        return [indent + format_var(statement) + ";"]
    if isinstance(statement, ExprStmt):
        return [indent + format_expression(statement.expression) + ";"]
    if isinstance(statement, ReturnStmt):
        return [indent + "return" + (" " + format_expression(statement.expression) if statement.expression else "") + ";"]
    if isinstance(statement, BreakStmt):
        return [indent + "break;"]
    if isinstance(statement, ContinueStmt):
        return [indent + "continue;"]
    if isinstance(statement, IfStmt):
        lines: list[str] = []
        for index, (condition, body) in enumerate(statement.branches):
            prefix = "if" if index == 0 else "else if"
            lines.append(f"{indent}{prefix} ({format_expression(condition)}) {{")
            lines.extend(format_block_contents(body, level + 1))
            lines.append(f"{indent}}}" + (";" if index == len(statement.branches) - 1 and statement.else_block is None else ""))
        if statement.else_block is not None:
            lines.append(f"{indent}else {{")
            lines.extend(format_block_contents(statement.else_block, level + 1))
            lines.append(f"{indent}}};")
        elif lines and not lines[-1].endswith(";"):
            lines[-1] += ";"
        return lines
    if isinstance(statement, SwitchStmt):
        lines = [f"{indent}switch ({format_expression(statement.expression)}) {{"]
        for option in statement.options:
            patterns = ", ".join(format_expression(pattern) for pattern in option.patterns)
            guard = f" if {format_expression(option.guard)}" if option.guard else ""
            lines.append(f"{indent}    option {patterns}{guard} {{")
            lines.extend(format_block_contents(option.body, level + 2))
            lines.append(f"{indent}    }}")
        if statement.default_block is not None:
            lines.append(f"{indent}    default {{")
            lines.extend(format_block_contents(statement.default_block, level + 2))
            lines.append(f"{indent}    }}")
        lines.append(f"{indent}}};")
        return lines
    if isinstance(statement, RepeatRangeStmt):
        step = f" step {format_expression(statement.step)}" if statement.step else ""
        lines = [f"{indent}repeat {statement.name} from {format_expression(statement.start)} to {format_expression(statement.end)}{step} {{"]
        lines.extend(format_block_contents(statement.body, level + 1))
        lines.append(f"{indent}}};")
        return lines
    if isinstance(statement, RepeatEachStmt):
        binding = f"({statement.index_name}, {statement.name})" if statement.index_name else statement.name
        lines = [f"{indent}repeat each {binding} in {format_expression(statement.iterable)} {{"]
        lines.extend(format_block_contents(statement.body, level + 1))
        lines.append(f"{indent}}};")
        return lines
    if isinstance(statement, WhileStmt):
        lines = [f"{indent}while ({format_expression(statement.condition)}) {{"]
        lines.extend(format_block_contents(statement.body, level + 1))
        lines.append(f"{indent}}};")
        return lines
    if isinstance(statement, DoWhileStmt):
        lines = [f"{indent}do {{"]
        lines.extend(format_block_contents(statement.body, level + 1))
        lines.append(f"{indent}}} while ({format_expression(statement.condition)});")
        return lines
    return [indent + f"/* unsupported {type(statement).__name__} */"]


def _format_documentation(node, level: int) -> list[str]:
    """Serialize attached documentation so formatting preserves AST metadata."""
    indent = "    " * level
    return [
        indent + "///" + (" " + text if text else "")
        for text in getattr(node, "documentation", ())
    ]


def format_var(declaration: VarDecl) -> str:
    if declaration.is_const:
        prefix = f"const {declaration.name}"
        if declaration.type_ref is not None:
            prefix += f": {format_type(declaration.type_ref)}"
    elif declaration.type_ref is not None:
        prefix = f"{format_type(declaration.type_ref)} {declaration.name}"
    else:
        prefix = f"var {declaration.name}"
    return f"{prefix} = {format_expression(declaration.initializer)}"


def format_type(type_ref: TypeRef) -> str:
    return type_ref.display()


def format_expression(expression) -> str:
    if isinstance(expression, Literal):
        if expression.kind == "string":
            if not expression.interpolated:
                return 'r"' + expression.value + '"'
            escaped = (expression.value.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n").replace("\r", "\\r").replace("\t", "\\t"))
            return '"' + escaped + '"'
        if expression.kind == "char":
            value = str(expression.value)
            escaped = (
                value.replace("\\", "\\\\")
                .replace("'", "\\'")
                .replace("\n", "\\n")
                .replace("\r", "\\r")
                .replace("\t", "\\t")
            )
            return "'" + escaped + "'"
        if expression.kind == "bool":
            return "true" if expression.value else "false"
        if expression.numeric_lexeme is not None:
            return expression.numeric_lexeme
        return str(expression.value)
    if isinstance(expression, Name):
        return expression.value
    if isinstance(expression, ArrayLiteral):
        return "[" + ", ".join(format_expression(item) for item in expression.items) + "]"
    if isinstance(expression, Unary):
        return expression.operator + format_expression(expression.operand)
    if isinstance(expression, Binary):
        return f"({format_expression(expression.left)} {expression.operator} {format_expression(expression.right)})"
    if isinstance(expression, Assign):
        return f"{format_expression(expression.target)} {expression.operator} {format_expression(expression.value)}"
    if isinstance(expression, Call):
        return f"{format_expression(expression.callee)}(" + ", ".join(format_expression(arg) for arg in expression.arguments) + ")"
    if isinstance(expression, Index):
        return f"{format_expression(expression.collection)}[{format_expression(expression.index)}]"
    if isinstance(expression, Member):
        return f"{format_expression(expression.object)}.{expression.name}"
    if isinstance(expression, Conversion):
        return f"{format_expression(expression.expression)} -> {format_type(expression.type_ref)}"
    return "<unsupported>"
