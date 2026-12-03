# SPDX-License-Identifier: Apache-2.0

"""Focused contract for Global Task 105 unary-expression parsing."""

from __future__ import annotations

import json
from pathlib import Path
import unittest

from compiler.stage0.arc0.ast import Binary, Call, Index, Name, Unary, validate_ast
from compiler.stage0.arc0.diagnostics import DiagnosticBag
from compiler.stage0.arc0.lexer import Lexer
from compiler.stage0.arc0 import operator_policy
from compiler.stage0.arc0.parser import Parser
from compiler.stage0.arc0.pipeline import compile_source
from compiler.stage0.arc0.source import SourceFile


ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / "docs" / "task-105-unary-expressions.md"
MANIFEST = ROOT / "docs" / "task-105-unary-expressions.json"
DECISION = ROOT / "decisions" / "0047-task-105-unary-expressions.md"
TASK_DEFINITION = "Implement unary expressions."
ARC_01_PREFIX_OPERATORS = {"!", "~", "+", "-"}


def parse_expression(text: str):
    source_text = f"public int main() {{ return {text}; }};"
    source = SourceFile("Task105.Arc", source_text)
    diagnostics = DiagnosticBag()
    tokens = Lexer(source, diagnostics).tokenize()
    program = Parser(tokens, diagnostics).parse()
    if diagnostics.has_errors:
        raise AssertionError(diagnostics.as_json())
    expression = program.declarations[0].body.statements[0].expression
    return source, expression, diagnostics


def parse_diagnostic_codes(expression_text: str) -> list[str]:
    source = SourceFile(
        "Task105Invalid.Arc",
        f"public int main() {{ return {expression_text}; }};",
    )
    diagnostics = DiagnosticBag()
    Parser(Lexer(source, diagnostics).tokenize(), diagnostics).parse()
    return [item.code for item in diagnostics.items]


class Task105UnaryExpressionTests(unittest.TestCase):
    def test_authoritative_definition_and_evidence_artifacts_exist(self):
        self.assertIn(f"105. {TASK_DEFINITION}", (ROOT / "Arc.md").read_text(encoding="utf-8"))
        self.assertTrue(RECORD.is_file())
        self.assertTrue(MANIFEST.is_file())
        self.assertTrue(DECISION.is_file())
        record = RECORD.read_text(encoding="utf-8").lower()
        self.assertIn(TASK_DEFINITION.lower(), record)
        for required in ("unary plus", "unary minus", "logical not", "bitwise complement", "source span", "parse only"):
            with self.subTest(required=required):
                self.assertIn(required, record)
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        self.assertEqual(manifest["schema"], "arc-task-105-unary-expressions-v1")
        self.assertEqual(manifest["task"], 105)
        self.assertEqual(manifest["definition"], TASK_DEFINITION)
        self.assertEqual(manifest["status"], "verified")
        self.assertEqual(set(manifest["operators"]), ARC_01_PREFIX_OPERATORS)
        self.assertEqual(operator_policy.ARC_01_UNARY_OPERATORS, ARC_01_PREFIX_OPERATORS)
        self.assertNotIn("~", operator_policy.STAGE0_UNARY_OPERATORS)
        public_gate = manifest["verification"]["public_clone_gate"]
        self.assertTrue(public_gate["all_checks_passed"])
        self.assertEqual(public_gate["revision"], "dfacee148815dc6c19d034a48165862745253257")
        self.assertTrue(public_gate["clean_git_clone"])
        self.assertTrue(public_gate["clean_tree_after_checks"])
        self.assertEqual(public_gate["hidden_local_files"], [])
        self.assertIn("514 tests", public_gate["complete_suite"])

    def test_all_arc_01_prefix_operators_create_unary_ast_nodes(self):
        for operator, operand in (("!", "ready"), ("~", "bits"), ("+", "count"), ("-", "count")):
            with self.subTest(operator=operator):
                source, expression, diagnostics = parse_expression(f"{operator}{operand}")
                self.assertFalse(diagnostics.has_errors)
                self.assertIsInstance(expression, Unary)
                self.assertEqual(expression.operator, operator)
                self.assertIsInstance(expression.operand, Name)
                self.assertEqual(expression.span.lexeme, f"{operator}{operand}")
                self.assertIs(expression.span.source, source)
                validate_ast(expression)

    def test_chained_prefix_operators_nest_right_to_left(self):
        source, expression, _ = parse_expression("~-+value")
        self.assertIsInstance(expression, Unary)
        self.assertEqual(expression.operator, "~")
        self.assertIsInstance(expression.operand, Unary)
        self.assertEqual(expression.operand.operator, "-")
        self.assertIsInstance(expression.operand.operand, Unary)
        self.assertEqual(expression.operand.operand.operator, "+")
        self.assertIsInstance(expression.operand.operand.operand, Name)
        self.assertEqual(expression.span.lexeme, "~-+value")
        self.assertIs(expression.span.source, source)
        validate_ast(expression)

    def test_unary_operators_bind_tighter_than_binary_operators(self):
        _, expression, _ = parse_expression("-left * +right")
        self.assertIsInstance(expression, Binary)
        self.assertEqual(expression.operator, "*")
        self.assertIsInstance(expression.left, Unary)
        self.assertEqual(expression.left.operator, "-")
        self.assertIsInstance(expression.right, Unary)
        self.assertEqual(expression.right.operator, "+")

    def test_unary_operand_accepts_postfix_calls_and_indexing(self):
        _, expression, _ = parse_expression("~read(1)[0]")
        self.assertIsInstance(expression, Unary)
        self.assertEqual(expression.operator, "~")
        self.assertIsInstance(expression.operand, Index)
        self.assertIsInstance(expression.operand.collection, Call)
        validate_ast(expression)

    def test_parenthesized_operand_and_unary_spans_cover_their_full_source(self):
        source, expression, _ = parse_expression("-((left + right))")
        self.assertIsInstance(expression, Unary)
        self.assertIsInstance(expression.operand, Binary)
        self.assertEqual(expression.operand.span.lexeme, "((left + right))")
        self.assertEqual(expression.span.lexeme, "-((left + right))")
        self.assertIs(expression.span.source, source)
        validate_ast(expression)

    def test_missing_unary_operands_produce_parser_diagnostics(self):
        for operator in ARC_01_PREFIX_OPERATORS:
            with self.subTest(operator=operator):
                self.assertEqual(parse_diagnostic_codes(operator), ["ARC260"])

    def test_reference_and_pointer_prefixes_remain_outside_arc_01_grammar(self):
        for expression in ("&value", "*value"):
            with self.subTest(expression=expression):
                self.assertEqual(parse_diagnostic_codes(expression), ["ARC260"])

    def test_bitwise_complement_parses_but_is_not_claimed_as_stage0_execution(self):
        _, expression, _ = parse_expression("~value")
        self.assertIsInstance(expression, Unary)
        self.assertEqual(expression.operator, "~")
        result = compile_source(
            "public int main() { var value = 1; return ~value; };",
            "Task105TildeStage0Boundary.Arc",
        )
        self.assertFalse(result.ok)
        self.assertIn("ARC336", {item.code for item in result.diagnostics.items})


if __name__ == "__main__":
    unittest.main()
