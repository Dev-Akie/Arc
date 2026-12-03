# SPDX-License-Identifier: Apache-2.0

"""Focused contract for Global Task 104 primary expressions."""

from __future__ import annotations

import json
from pathlib import Path
import unittest

from compiler.stage0.arc0.ast import ArrayLiteral, Binary, Literal, Name, ReturnStmt, validate_ast
from compiler.stage0.arc0.diagnostics import DiagnosticBag
from compiler.stage0.arc0.lexer import Lexer
from compiler.stage0.arc0.parser import Parser
from compiler.stage0.arc0.source import SourceFile


ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / "docs" / "task-104-primary-expressions.md"
MANIFEST = ROOT / "docs" / "task-104-primary-expressions.json"
DECISION = ROOT / "decisions" / "0046-task-104-primary-expressions.md"
TASK_DEFINITION = "Implement primary expressions: literals, names, and parenthesized expressions."


def parse_expression(text: str):
    source_text = f"public int main() {{ return {text}; }};"
    source = SourceFile("Task104.Arc", source_text)
    diagnostics = DiagnosticBag()
    tokens = Lexer(source, diagnostics).tokenize()
    program = Parser(tokens, diagnostics).parse()
    if diagnostics.has_errors:
        raise AssertionError(diagnostics.as_json())
    function = program.declarations[0]
    statement = function.body.statements[0]
    if not isinstance(statement, ReturnStmt):
        raise AssertionError(f"expected ReturnStmt, got {type(statement).__name__}")
    return source, statement.expression, diagnostics


class Task104PrimaryExpressionTests(unittest.TestCase):
    def test_authoritative_definition_and_evidence_artifacts_exist(self):
        self.assertIn(f"104. {TASK_DEFINITION}", (ROOT / "Arc.md").read_text(encoding="utf-8"))
        self.assertTrue(RECORD.is_file())
        self.assertTrue(MANIFEST.is_file())
        self.assertTrue(DECISION.is_file())
        record = RECORD.read_text(encoding="utf-8").lower()
        self.assertIn(TASK_DEFINITION.lower(), record)
        self.assertIn("status: verified", record)
        self.assertIn("all_checks_passed=true", record)
        self.assertIn("check_count=144", record)
        for required in ("integer", "floating-point", "string", "character", "boolean", "name", "parenthesized", "source span"):
            with self.subTest(required=required):
                self.assertIn(required, record)
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        self.assertEqual(manifest["schema"], "arc-task-104-primary-expressions-v1")
        self.assertEqual(manifest["task"], 104)
        self.assertEqual(manifest["definition"], TASK_DEFINITION)
        self.assertEqual(manifest["status"], "verified")
        self.assertIn("all_checks_passed=true", manifest["verification"]["public_gate"])
        for form in (
            "integer_literals",
            "floating_point_literals",
            "string_literals",
            "character_literals",
            "boolean_literals",
            "names",
            "parenthesized_expressions",
            "array_literals",
        ):
            with self.subTest(manifest_form=form):
                self.assertIn(form, manifest["primary_forms"])
        self.assertEqual(manifest["diagnostics"]["empty_parentheses"], "ARC260")
        self.assertEqual(manifest["diagnostics"]["missing_closing_parenthesis"], "ARC258")

    def test_all_primitive_literal_categories_and_names_parse_to_ast_nodes(self):
        cases = (
            ("42", "int", 42),
            ("0x2A", "int", 42),
            ("3.25", "float", 3.25),
            ('"arc"', "string", "arc"),
            ("'a'", "char", "a"),
            ("true", "bool", True),
            ("false", "bool", False),
        )
        for text, kind, value in cases:
            with self.subTest(expression=text):
                _, expression, _ = parse_expression(text)
                self.assertIsInstance(expression, Literal)
                self.assertEqual(expression.kind, kind)
                self.assertEqual(expression.value, value)

        _, expression, _ = parse_expression("answer")
        self.assertIsInstance(expression, Name)
        self.assertEqual(expression.value, "answer")
        validate_ast(expression)

    def test_array_literal_primary_form_preserves_elements_and_delimiter_span(self):
        source, expression, _ = parse_expression("[1, (2 + 3)]")
        self.assertIsInstance(expression, ArrayLiteral)
        self.assertEqual(len(expression.items), 2)
        self.assertEqual(expression.span.lexeme, "[1, (2 + 3)]")
        self.assertIs(expression.span.source, source)
        validate_ast(expression)

    def test_parentheses_group_expressions_and_cover_their_source_delimiters(self):
        text = "public int main() { return ((1 + 2)); };"
        source, expression, _ = parse_expression_from_program(text)
        self.assertIsInstance(expression, Binary)
        start = text.index("((")
        end = text.index(";", start)
        self.assertEqual((expression.span.start, expression.span.end), (start, end))
        self.assertEqual(expression.span.source, source)
        validate_ast(expression)

    def test_parentheses_change_grouping_without_changing_expression_node_families(self):
        _, grouped, _ = parse_expression("1 * (2 + 3)")
        _, reordered, _ = parse_expression("(1 + 2) * 3")
        self.assertIsInstance(grouped, Binary)
        self.assertEqual(grouped.operator, "*")
        self.assertIsInstance(grouped.right, Binary)
        self.assertEqual(grouped.right.operator, "+")
        self.assertIsInstance(reordered, Binary)
        self.assertEqual(reordered.operator, "*")
        self.assertIsInstance(reordered.left, Binary)
        self.assertEqual(reordered.left.operator, "+")

    def test_nested_parentheses_preserve_a_valid_source_owned_ast(self):
        source, expression, diagnostics = parse_expression("((((value))))")
        self.assertFalse(diagnostics.has_errors)
        self.assertIsInstance(expression, Name)
        self.assertEqual(expression.span.lexeme, "((((value))))")
        self.assertIs(expression.span.source, source)
        validate_ast(expression)

    def test_empty_and_unclosed_parenthesized_expressions_report_parser_errors(self):
        for text, expected_code in (("()", "ARC260"), ("(1", "ARC258")):
            with self.subTest(expression=text):
                source_text = f"public int main() {{ return {text}; }};"
                source = SourceFile("Task104Invalid.Arc", source_text)
                diagnostics = DiagnosticBag()
                Parser(Lexer(source, diagnostics).tokenize(), diagnostics).parse()
                self.assertEqual([item.code for item in diagnostics.items], [expected_code])


def parse_expression_from_program(source_text: str):
    source = SourceFile("Task104.Arc", source_text)
    diagnostics = DiagnosticBag()
    program = Parser(Lexer(source, diagnostics).tokenize(), diagnostics).parse()
    if diagnostics.has_errors:
        raise AssertionError(diagnostics.as_json())
    statement = program.declarations[0].body.statements[0]
    return source, statement.expression, diagnostics


if __name__ == "__main__":
    unittest.main()
