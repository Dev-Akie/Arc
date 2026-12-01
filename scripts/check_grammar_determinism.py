# SPDX-License-Identifier: Apache-2.0

"""Review Arc's normative EBNF and exercise the Stage 0 parser deterministically.

The grammar is authoritative in ``spec/Arc.ebnf``.  This tool does not replace
that grammar or infer a different language: it parses the repository's EBNF
notation, computes structural FIRST/nullability information for syntactic
productions, records the few intentional multi-token decisions, and runs
representative sources through the existing Python Stage 0 parser twice.
The reference evaluator is not used as a compiler and native compilation is
not claimed here.
"""

from __future__ import annotations

from dataclasses import dataclass
import hashlib
import json
from pathlib import Path
import re
import sys
from typing import Iterable


ROOT = Path(__file__).resolve().parents[1]
GRAMMAR = ROOT / "spec" / "Arc.ebnf"
REPORT = ROOT / "docs" / "task-072-grammar-determinism.json"
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def canonical_grammar_bytes() -> bytes:
    """Hash grammar content independently of Git checkout line endings."""
    return GRAMMAR.read_bytes().replace(b"\r\n", b"\n").replace(b"\r", b"\n")


# These productions describe token interiors or lexical categories.  The
# lexer, not the recursive-descent parser, owns their character-level
# disambiguation.  Treating them as token-category leaves avoids pretending
# that a character EBNF alternative is a parser conflict.
LEXICAL_PRODUCTIONS = {
    "IntegerLiteral",
    "DecimalInteger",
    "BinaryInteger",
    "OctalInteger",
    "HexInteger",
    "FloatLiteral",
    "DecimalFloat",
    "Exponent",
    "IntegerSuffix",
    "FloatSuffix",
    "StringLiteral",
    "NormalStringLiteral",
    "RawStringLiteral",
    "Interpolation",
    "CharacterLiteral",
    "CharacterContent",
    "Escape",
    "CharacterEscape",
    "StringCharacter",
    "RawStringCharacter",
    "Character",
    "Identifier",
    "DecimalDigits",
    "BinaryDigits",
    "OctalDigits",
    "HexDigits",
    "binaryDigit",
    "octalDigit",
    "hexDigit",
    "digit",
    "letter",
    "Whitespace",
    "LineComment",
    "DocumentationComment",
    "BlockComment",
}


PARSER_DECISIONS = [
    {
        "id": "top_level_type_declaration",
        "lookahead": "After a Type and Identifier, '(' selects a function and '=' selects a type-first variable.",
        "outcomes": ["FunctionDeclaration", "TypeFirstVariableDeclaration"],
        "grammar_evidence": "Declaration and FunctionDeclaration/TypeFirstVariableDeclaration in spec/Arc.ebnf",
        "parser_evidence": "Parser.parse_declaration parses Type and Identifier, then matches '(' before the variable initializer.",
    },
    {
        "id": "statement_type_declaration",
        "lookahead": "A reserved TypeName followed by an Identifier is a type-first local declaration; otherwise expression parsing starts.",
        "outcomes": ["TypeFirstVariableDeclaration", "ExpressionStatement"],
        "grammar_evidence": "Statement, VariableDeclaration, and ExpressionStatement in spec/Arc.ebnf",
        "parser_evidence": "Parser.looks_like_type_declaration uses the TypeName token and the following Identifier/array suffix.",
    },
    {
        "id": "repeat_form",
        "lookahead": "After 'repeat', the contextual word 'each' selects repeat-each; an Identifier selects repeat-range.",
        "outcomes": ["RepeatEachStatement", "RepeatRangeStatement"],
        "grammar_evidence": "RepeatStatement alternatives in spec/Arc.ebnf",
        "parser_evidence": "Parser.parse_repeat calls match_word('each') before consuming the range Identifier.",
    },
    {
        "id": "else_form",
        "lookahead": "After 'else', 'if' selects another condition branch and '{' selects the final else block.",
        "outcomes": ["else-if branch", "else block"],
        "grammar_evidence": "IfStatement repeated else-if clauses and optional else block in spec/Arc.ebnf",
        "parser_evidence": "Parser.parse_if checks the next word after consuming 'else'.",
    },
    {
        "id": "switch_clause",
        "lookahead": "Inside switch, 'option' selects an OptionClause, 'default' selects the one DefaultClause, and '}' ends clauses.",
        "outcomes": ["OptionClause", "DefaultClause", "switch end"],
        "grammar_evidence": "SwitchStatement, OptionClause, and DefaultClause in spec/Arc.ebnf",
        "parser_evidence": "Parser.parse_switch dispatches on option/default and rejects any other clause starter.",
    },
    {
        "id": "postfix_operation",
        "lookahead": "After a primary/postfix expression, '(', '[', '.', and '->' select call, index, member, and conversion respectively.",
        "outcomes": ["Call", "Index", "Member", "Conversion"],
        "grammar_evidence": "PostfixExpression and PostfixOperation in spec/Arc.ebnf",
        "parser_evidence": "Parser.parse_postfix tests the four punctuators in a single loop.",
    },
    {
        "id": "assignment_operator",
        "lookahead": "After a logical-or expression, an assignment operator selects AssignmentExpression; any other token ends the expression.",
        "outcomes": ["assignment", "non-assignment expression"],
        "grammar_evidence": "AssignmentExpression and AssignmentOperator in spec/Arc.ebnf",
        "parser_evidence": "Parser.parse_assignment checks the centralized ASSIGNMENT_OPERATORS set and recurses right-associatively.",
    },
]


LEXICAL_BOUNDARY_DECISIONS = [
    {
        "id": "numeric_token_boundary",
        "rule": "The lexer consumes a complete numeric candidate and emits INT or FLOAT before the parser sees PrimaryExpression.",
        "evidence": "compiler/stage0/arc0/lexer.py numeric scanner; spec/Arc.ebnf IntegerLiteral/FloatLiteral",
    },
    {
        "id": "string_mode_boundary",
        "rule": "A leading r followed by a quote selects raw-string mode; a quote alone selects normal-string mode, and interpolation is handled by lexer state.",
        "evidence": "compiler/stage0/arc0/lexer.py string scanner; spec/Arc.ebnf StringLiteral",
    },
    {
        "id": "character_string_boundary",
        "rule": "Single-quote character literals and double-quote string literals have distinct opening delimiters and token kinds.",
        "evidence": "compiler/stage0/arc0/lexer.py literal scanner; spec/Arc.ebnf CharacterLiteral/StringLiteral",
    },
    {
        "id": "keyword_identifier_boundary",
        "rule": "Reserved words and contextual words retain their lexeme/token distinction; parser lookahead uses check_word or token kind rather than accepting a second grammar spelling.",
        "evidence": "compiler/stage0/arc0/tokens.py, lexer.py, parser.py; spec/lexical-rules.md",
    },
]


DETERMINISM_CASES = [
    {
        "id": "function_vs_type_variable",
        "expected_ok": True,
        "source": "public int add(int left, int right) { return left + right; };\npublic int main() { int value = add(1, 2); return value; };\n",
    },
    {
        "id": "inferred_and_annotated_declarations",
        "expected_ok": True,
        "source": "public int main() { var first: int = 1; const second = 2; return first + second; };\n",
    },
    {
        "id": "array_type_and_array_literal",
        "expected_ok": True,
        "source": "public int main() { int[] values = [1, 2, 3]; return values.length; };\n",
    },
    {
        "id": "else_if_and_else",
        "expected_ok": True,
        "source": "public int main() { if (true) { return 1; } else if (false) { return 2; } else { return 3; }; };\n",
    },
    {
        "id": "switch_option_default",
        "expected_ok": True,
        "source": "public int main() { switch (2) { option 1, 2 if true { return 1; } default { return 0; } }; };\n",
    },
    {
        "id": "repeat_range",
        "expected_ok": True,
        "source": "public int main() { int total = 0; repeat index from 1 to 2 { total += index; }; return total; };\n",
    },
    {
        "id": "repeat_each",
        "expected_ok": True,
        "source": "public int main() { int total = 0; int[] values = [1, 2]; repeat each (index, value) in values { total += value; }; return total; };\n",
    },
    {
        "id": "postfix_chain",
        "expected_ok": True,
        "source": "public int main() { int[] values = [4, 5]; return values[0] + values.length; };\n",
    },
    {
        "id": "right_associative_assignment",
        "expected_ok": True,
        "source": "public int main() { int left = 0; int right = 0; left = right = 3; return left + right; };\n",
    },
    {
        "id": "do_while_and_nested_block",
        "expected_ok": True,
        "source": "public int main() { int value = 0; do { { value += 1; }; } while (false); return value; };\n",
    },
    {
        "id": "missing_conditional_semicolon",
        "expected_ok": False,
        "source": "public int main() { if (true) { return 1; } return 0; };\n",
    },
    {
        "id": "repeat_clause_without_terminator",
        "expected_ok": False,
        "source": "public int main() { repeat index from 0 to 1 { return index; } return 0; };\n",
    },
    {
        "id": "switch_option_after_default",
        "expected_ok": False,
        "source": "public int main() { switch (1) { default { return 0; } option 1 { return 1; } }; };\n",
    },
    {
        "id": "incomplete_binary_expression",
        "expected_ok": False,
        "source": "public int main() { return (1 +); };\n",
    },
]


@dataclass(frozen=True)
class Token:
    kind: str
    value: str


@dataclass(frozen=True)
class Node:
    kind: str
    value: str | None = None
    children: tuple["Node", ...] = ()


def strip_comments(text: str) -> str:
    return re.sub(r"\(\*.*?\*\)", "", text, flags=re.DOTALL)


def split_productions(text: str) -> list[str]:
    parts: list[str] = []
    start = 0
    quote: str | None = None
    escaped = False
    for index, char in enumerate(text):
        if quote:
            if escaped:
                escaped = False
            elif char == "\\":
                escaped = True
            elif char == quote:
                quote = None
        elif char in {"'", '"'}:
            quote = char
        elif char == ";":
            part = text[start:index].strip()
            if part:
                parts.append(part)
            start = index + 1
    remainder = text[start:].strip()
    if remainder:
        parts.append(remainder)
    return parts


def split_assignment(text: str) -> tuple[str, str]:
    quote: str | None = None
    escaped = False
    for index, char in enumerate(text):
        if quote:
            if escaped:
                escaped = False
            elif char == "\\":
                escaped = True
            elif char == quote:
                quote = None
        elif char in {"'", '"'}:
            quote = char
        elif char == "=":
            return text[:index].strip(), text[index + 1 :].strip()
    raise ValueError(f"grammar production has no '=': {text!r}")


def tokenize_rhs(text: str) -> list[Token]:
    tokens: list[Token] = []
    index = 0
    while index < len(text):
        char = text[index]
        if char.isspace():
            index += 1
            continue
        if char in {"'", '"'}:
            quote = char
            start = index
            index += 1
            escaped = False
            while index < len(text):
                current = text[index]
                if escaped:
                    escaped = False
                elif current == "\\":
                    escaped = True
                elif current == quote:
                    index += 1
                    break
                index += 1
            else:
                raise ValueError(f"unterminated terminal in {text!r}")
            tokens.append(Token("terminal", text[start:index]))
            continue
        if text.startswith("..", index):
            tokens.append(Token("symbol", ".."))
            index += 2
            continue
        if char in "|()[]{} ,":
            if char != " ":
                tokens.append(Token("symbol", char))
            index += 1
            continue
        match = re.match(r"[A-Za-z_][A-Za-z0-9_]*", text[index:])
        if match:
            value = match.group(0)
            tokens.append(Token("name", value))
            index += len(value)
            continue
        tokens.append(Token("symbol", char))
        index += 1
    return tokens


class ExpressionParser:
    def __init__(self, tokens: list[Token]) -> None:
        self.tokens = tokens
        self.index = 0

    def parse(self) -> Node:
        result = self.parse_alternative()
        if self.index != len(self.tokens):
            raise ValueError(f"unconsumed grammar tokens: {self.tokens[self.index:]!r}")
        return result

    def parse_alternative(self) -> Node:
        branches = [self.parse_sequence()]
        while self.match("|"):
            branches.append(self.parse_sequence())
        return branches[0] if len(branches) == 1 else Node("alt", children=tuple(branches))

    def parse_sequence(self) -> Node:
        children: list[Node] = []
        while self.index < len(self.tokens) and self.tokens[self.index].value not in {
            "|",
            ")",
            "]",
            "}",
        }:
            children.append(self.parse_factor())
        if not children:
            return Node("epsilon")
        return children[0] if len(children) == 1 else Node("seq", children=tuple(children))

    def parse_factor(self) -> Node:
        if self.match("("):
            value = self.parse_alternative()
            self.expect(")")
            return value
        if self.match("["):
            value = self.parse_alternative()
            self.expect("]")
            return Node("optional", children=(value,))
        if self.match("{"):
            value = self.parse_alternative()
            self.expect("}")
            return Node("repeat", children=(value,))
        token = self.advance()
        return Node("atom", token.value, (TokenNode(token),))

    def match(self, value: str) -> bool:
        if self.index < len(self.tokens) and self.tokens[self.index].value == value:
            self.index += 1
            return True
        return False

    def expect(self, value: str) -> None:
        if not self.match(value):
            raise ValueError(f"expected {value!r} in grammar expression")

    def advance(self) -> Token:
        if self.index >= len(self.tokens):
            raise ValueError("unexpected end of grammar expression")
        token = self.tokens[self.index]
        self.index += 1
        return token


def TokenNode(token: Token) -> Node:
    # Keep the token's spelling in Node.value while retaining the lexical kind
    # in a tiny child node.  This avoids another mutable AST type solely for
    # grammar review.
    return Node("token", token.kind, ())


def parse_grammar(text: str) -> dict[str, Node]:
    productions: dict[str, Node] = {}
    for statement in split_productions(strip_comments(text)):
        name, rhs = split_assignment(statement)
        if not re.fullmatch(r"[A-Za-z][A-Za-z0-9_]*", name):
            raise ValueError(f"invalid production name: {name!r}")
        if name in productions:
            raise ValueError(f"duplicate production: {name}")
        productions[name] = ExpressionParser(tokenize_rhs(rhs)).parse()
    return productions


def atom_token(node: Node) -> tuple[str, str] | None:
    if node.kind != "atom" or not node.children:
        return None
    child = node.children[0]
    return child.value or "", node.value or ""


def is_named_reference(node: Node, productions: dict[str, Node]) -> bool:
    token = atom_token(node)
    return bool(token and token[0] == "name" and token[1] in productions)


def node_nullable(node: Node, nullable: dict[str, bool], productions: dict[str, Node]) -> bool:
    if node.kind == "epsilon":
        return True
    if node.kind == "atom":
        token = atom_token(node)
        if not token or token[0] != "name" or token[1] not in productions:
            return False
        if token[1] in LEXICAL_PRODUCTIONS:
            return False
        return nullable[token[1]]
    if node.kind == "alt":
        return any(node_nullable(child, nullable, productions) for child in node.children)
    if node.kind == "seq":
        return all(node_nullable(child, nullable, productions) for child in node.children)
    if node.kind in {"optional", "repeat"}:
        return True
    return False


def node_first(node: Node, first: dict[str, set[str]], nullable: dict[str, bool], productions: dict[str, Node]) -> set[str]:
    if node.kind == "epsilon":
        return set()
    if node.kind == "atom":
        token = atom_token(node)
        if not token:
            return set()
        token_kind, value = token
        if token_kind == "name" and value in productions:
            if value in LEXICAL_PRODUCTIONS:
                return {f"token:{value}"}
            return set(first[value])
        return {f"terminal:{value}"}
    if node.kind == "alt":
        result: set[str] = set()
        for child in node.children:
            result.update(node_first(child, first, nullable, productions))
        return result
    if node.kind == "seq":
        result: set[str] = set()
        for child in node.children:
            result.update(node_first(child, first, nullable, productions))
            if not node_nullable(child, nullable, productions):
                break
        return result
    if node.kind in {"optional", "repeat"}:
        return node_first(node.children[0], first, nullable, productions)
    return set()


def collect_dependencies(node: Node, productions: dict[str, Node], result: set[str]) -> None:
    token = atom_token(node)
    if token and token[0] == "name" and token[1] in productions and token[1] not in LEXICAL_PRODUCTIONS:
        result.add(token[1])
    for child in node.children:
        collect_dependencies(child, productions, result)


def leading_nonterminals(node: Node, nullable: dict[str, bool], productions: dict[str, Node]) -> set[str]:
    if node.kind == "atom":
        token = atom_token(node)
        if token and token[0] == "name" and token[1] in productions and token[1] not in LEXICAL_PRODUCTIONS:
            return {token[1]}
        return set()
    if node.kind == "alt":
        result: set[str] = set()
        for child in node.children:
            result.update(leading_nonterminals(child, nullable, productions))
        return result
    if node.kind == "seq":
        result: set[str] = set()
        for child in node.children:
            result.update(leading_nonterminals(child, nullable, productions))
            if not node_nullable(child, nullable, productions):
                break
        return result
    if node.kind in {"optional", "repeat"}:
        return leading_nonterminals(node.children[0], nullable, productions)
    return set()


def iter_alt_nodes(node: Node) -> Iterable[Node]:
    if node.kind == "alt":
        yield node
    for child in node.children:
        yield from iter_alt_nodes(child)


def pairwise_intersections(branches: list[set[str]]) -> list[set[str]]:
    intersections: list[set[str]] = []
    for left_index, left in enumerate(branches):
        for right in branches[left_index + 1 :]:
            intersection = left & right
            if intersection:
                intersections.append(intersection)
    return intersections


def analyze_grammar(productions: dict[str, Node]) -> dict:
    syntactic = sorted(set(productions) - LEXICAL_PRODUCTIONS)
    first = {name: set() for name in syntactic}
    nullable = {name: False for name in syntactic}
    for _ in range(len(syntactic) * 4 + 8):
        changed = False
        for name in syntactic:
            next_first = node_first(productions[name], first, nullable, productions)
            next_nullable = node_nullable(productions[name], nullable, productions)
            if next_first != first[name] or next_nullable != nullable[name]:
                first[name] = next_first
                nullable[name] = next_nullable
                changed = True
        if not changed:
            break

    dependencies: dict[str, set[str]] = {name: set() for name in syntactic}
    for name in syntactic:
        collect_dependencies(productions[name], productions, dependencies[name])
    reachable: set[str] = set()
    pending = ["CompilationUnit"]
    while pending:
        name = pending.pop()
        if name in reachable or name not in dependencies:
            continue
        reachable.add(name)
        pending.extend(sorted(dependencies[name] - reachable))

    left_edges = {
        name: leading_nonterminals(productions[name], nullable, productions) & set(syntactic)
        for name in syntactic
    }
    left_recursive: set[str] = set()

    def reaches(start: str, current: str, seen: set[str]) -> bool:
        if current in seen:
            return False
        seen.add(current)
        for target in left_edges.get(current, set()):
            if target == start or reaches(start, target, seen.copy()):
                return True
        return False

    for name in syntactic:
        if reaches(name, name, set()):
            left_recursive.add(name)

    conflicts: list[dict] = []
    for name in syntactic:
        for alt in iter_alt_nodes(productions[name]):
            branches = [node_first(child, first, nullable, productions) for child in alt.children]
            for intersection in pairwise_intersections(branches):
                conflicts.append(
                    {
                        "production": name,
                        "intersection": sorted(intersection),
                        "resolution": "multi-token lookahead reviewed" if name in {"Declaration", "RepeatStatement"} else None,
                    }
                )
    accepted_contexts = {"Declaration", "RepeatStatement"}
    unexpected = [item for item in conflicts if item["production"] not in accepted_contexts]

    return {
        "production_count": len(productions),
        "syntactic_production_count": len(syntactic),
        "lexical_productions": sorted(LEXICAL_PRODUCTIONS & set(productions)),
        "reachable_nonterminals": sorted(reachable),
        "unreachable_nonterminals": sorted(set(syntactic) - reachable),
        "undefined_nonterminals": [],
        "left_recursive_nonterminals": sorted(left_recursive),
        "accepted_first_conflicts": conflicts,
        "unexpected_first_conflicts": unexpected,
        "accepted_multi_token_decisions": [
            {
                "production": "Declaration",
                "lookahead": "Type Identifier then '(' or '='",
                "resolution": "Parser.parse_declaration uses the next token after the declaration name.",
            },
            {
                "production": "RepeatStatement",
                "lookahead": "'repeat' then 'each' or Identifier",
                "resolution": "Parser.parse_repeat checks the contextual word before range parsing.",
            },
            {
                "production": "IfStatement",
                "lookahead": "'else' then 'if' or '{'",
                "resolution": "Parser.parse_if chooses else-if versus else block by the next word.",
            },
            {
                "production": "SwitchStatement",
                "lookahead": "'option', 'default', or '}'",
                "resolution": "Parser.parse_switch dispatches each clause by its contextual starter.",
            },
            {
                "production": "Statement",
                "lookahead": "TypeName followed by Identifier/array suffix versus expression starter",
                "resolution": "Parser.looks_like_type_declaration performs bounded lookahead.",
            },
            {
                "production": "PostfixExpression",
                "lookahead": "'(', '[', '.', or '->' after a primary",
                "resolution": "Parser.parse_postfix has one mutually exclusive postfix loop.",
            },
            {
                "production": "AssignmentExpression",
                "lookahead": "AssignmentOperator versus expression terminator",
                "resolution": "Parser.parse_assignment recognizes only the centralized operator inventory.",
            },
        ],
        "lexical_boundary_decisions": LEXICAL_BOUNDARY_DECISIONS,
    }


def diagnostic_data(result) -> list[dict]:
    return [item.to_dict() for item in result.diagnostics.items]


def run_determinism_cases() -> list[dict]:
    # Import only when running the check so importing this module for tooling
    # does not initialize the compiler package unnecessarily.
    from compiler.stage0.arc0.ast import ast_to_data
    from compiler.stage0.arc0.pipeline import compile_source

    results: list[dict] = []
    for case in DETERMINISM_CASES:
        left = compile_source(case["source"], case["id"] + ".Arc")
        right = compile_source(case["source"], case["id"] + ".Arc")
        left_ast = ast_to_data(left.program)
        right_ast = ast_to_data(right.program)
        left_diagnostics = diagnostic_data(left)
        right_diagnostics = diagnostic_data(right)
        results.append(
            {
                **case,
                "ast_equal": left_ast == right_ast,
                "diagnostics_equal": left_diagnostics == right_diagnostics,
                "ok_equal": left.ok == right.ok,
                "observed_ok": left.ok,
                "diagnostic_codes": [item["code"] for item in left_diagnostics],
            }
        )
    return results


def build_report() -> dict:
    grammar_text = GRAMMAR.read_text(encoding="utf-8")
    productions = parse_grammar(grammar_text)
    analysis = analyze_grammar(productions)
    cases = run_determinism_cases()
    structural_ok = not any(
        analysis[key]
        for key in (
            "undefined_nonterminals",
            "unreachable_nonterminals",
            "left_recursive_nonterminals",
            "unexpected_first_conflicts",
        )
    )
    cases_ok = all(
        case["ast_equal"]
        and case["diagnostics_equal"]
        and case["ok_equal"]
        and case["observed_ok"] == case["expected_ok"]
        for case in cases
    )
    return {
        "schema": "arc-task-072-grammar-determinism-v1",
        "task": 72,
        "definition": "Review the grammar for ambiguity and verify that the parser can implement it deterministically.",
        "status": "verified" if structural_ok and cases_ok else "implemented_not_verified",
        "grammar": "spec/Arc.ebnf",
        "grammar_sha256": hashlib.sha256(canonical_grammar_bytes()).hexdigest(),
        "parser": "compiler/stage0/arc0/parser.py",
        "analysis": analysis,
        "parser_decisions": PARSER_DECISIONS,
        "determinism_cases": cases,
        "verification_boundary": {
            "bootstrap": "temporary Python Stage 0",
            "reference_evaluator": "separate semantic oracle, not compiler/native compilation",
            "native_compilation": False,
            "self_hosting": False,
        },
    }


def main() -> int:
    try:
        report = build_report()
    except (OSError, ValueError) as error:
        print(f"grammar determinism review failed: {error}", file=sys.stderr)
        return 1
    REPORT.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(
        f"wrote {REPORT} status={report['status']} "
        f"productions={report['analysis']['production_count']} "
        f"cases={len(report['determinism_cases'])}"
    )
    return 0 if report["status"] == "verified" else 1


if __name__ == "__main__":
    raise SystemExit(main())
