# SPDX-License-Identifier: Apache-2.0

"""Focused contract for Global Task 106 binary-expression parsing."""

from __future__ import annotations

from itertools import product
import json
from pathlib import Path
import unittest

from compiler.stage0.arc0 import operator_policy
from compiler.stage0.arc0.ast import Assign, Binary, Call, Index, Unary, validate_ast
from compiler.stage0.arc0.diagnostics import DiagnosticBag
from compiler.stage0.arc0.lexer import Lexer
from compiler.stage0.arc0.parser import Parser
from compiler.stage0.arc0.pipeline import compile_source
from compiler.stage0.arc0.source import SourceFile


ROOT = Path(__file__).resolve().parents[1]
TASK_DEFINITION = "Implement binary expressions using the frozen precedence and associativity table."
RECORD = ROOT / "docs" / "task-106-binary-expressions.md"
MANIFEST = ROOT / "docs" / "task-106-binary-expressions.json"
DECISION = ROOT / "decisions" / "0048-task-106-binary-expressions.md"
FROZEN_PRECEDENCE = {
    "||": 2,
    "or": 2,
    "&&": 3,
    "and": 3,
    "|": 4,
    "^": 5,
    "&": 6,
    "==": 7,
    "!=": 7,
    "<": 8,
    "<=": 8,
    ">": 8,
    ">=": 8,
    "<<": 9,
    ">>": 9,
    "+": 10,
    "-": 10,
    "*": 11,
    "/": 11,
    "%": 11,
}


def parse_expression(expression: str):
    source = SourceFile("Task106Binary.Arc", f"var result = {expression};")
    diagnostics = DiagnosticBag()
    tokens = Lexer(source, diagnostics).tokenize()
    program = Parser(tokens, diagnostics).parse()
    if diagnostics.has_errors:
        raise AssertionError(diagnostics.as_json())
    return program.declarations[0].initializer


def parse_errors(expression: str) -> list[str]:
    source = SourceFile("Task106Invalid.Arc", f"var result = {expression};")
    diagnostics = DiagnosticBag()
    Parser(Lexer(source, diagnostics).tokenize(), diagnostics).parse()
    return [item.code for item in diagnostics.items]


class Task106BinaryExpressionTests(unittest.TestCase):
    def test_authoritative_definition_and_task_evidence_exist(self):
        self.assertIn(f"106. {TASK_DEFINITION}", (ROOT / "Arc.md").read_text(encoding="utf-8"))
        self.assertTrue(RECORD.is_file())
        self.assertTrue(MANIFEST.is_file())
        self.assertTrue(DECISION.is_file())
        record = RECORD.read_text(encoding="utf-8").lower()
        self.assertIn(TASK_DEFINITION.lower(), record)
        self.assertIn("400 ordered", record)
        self.assertIn("parse-only", record)
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        self.assertEqual(manifest["schema"], "arc-task-106-binary-expressions-v1")
        self.assertEqual(manifest["task"], 106)
        self.assertEqual(manifest["definition"], TASK_DEFINITION)
        self.assertEqual(manifest["status"], "verified")
        self.assertIn("eb034697c2aa06650c7b78b1526457383bfbb4bf", manifest["verification"]["implementation_commit"])
        self.assertIn("146/146 passed", manifest["verification"]["public_clone_gate"])
        self.assertEqual(set(manifest["binary_operators"]), set(FROZEN_PRECEDENCE))
        self.assertEqual(manifest["precedence"], FROZEN_PRECEDENCE)
        self.assertEqual(manifest["associativity"], {operator: "left" for operator in FROZEN_PRECEDENCE})

    def test_selected_bitwise_and_shift_forms_parse_as_binary_ast(self):
        for operator in ("&", "|", "^", "<<", ">>"):
            with self.subTest(operator=operator):
                expression = parse_expression(f"left {operator} right")
                self.assertIsInstance(expression, Binary)
                self.assertEqual(expression.operator, operator)

    def test_every_selected_binary_operator_parses_as_binary_ast(self):
        for operator in FROZEN_PRECEDENCE:
            with self.subTest(operator=operator):
                expression = parse_expression(f"left {operator} right")
                self.assertIsInstance(expression, Binary)
                self.assertEqual(expression.operator, operator)

    def test_binary_policy_matches_the_frozen_table_exactly(self):
        self.assertEqual(operator_policy.ARC_01_BINARY_PRECEDENCE, FROZEN_PRECEDENCE)
        self.assertEqual(operator_policy.ARC_01_BINARY_OPERATORS, frozenset(FROZEN_PRECEDENCE))
        self.assertEqual(
            operator_policy.ARC_01_BINARY_ASSOCIATIVITY,
            {operator: "left" for operator in FROZEN_PRECEDENCE},
        )

    def test_all_ordered_binary_operator_pairs_group_from_the_frozen_table(self):
        pair_count = 0
        for left_operator, right_operator in product(FROZEN_PRECEDENCE, repeat=2):
            with self.subTest(left=left_operator, right=right_operator):
                pair_count += 1
                expression = parse_expression(f"a {left_operator} b {right_operator} c")
                left_level = FROZEN_PRECEDENCE[left_operator]
                right_level = FROZEN_PRECEDENCE[right_operator]
                self.assertIsInstance(expression, Binary)
                if left_level > right_level:
                    self.assertEqual(expression.operator, right_operator)
                    self.assertIsInstance(expression.left, Binary)
                    self.assertEqual(expression.left.operator, left_operator)
                elif left_level < right_level:
                    self.assertEqual(expression.operator, left_operator)
                    self.assertIsInstance(expression.right, Binary)
                    self.assertEqual(expression.right.operator, right_operator)
                else:
                    self.assertEqual(expression.operator, right_operator)
                    self.assertIsInstance(expression.left, Binary)
                    self.assertEqual(expression.left.operator, left_operator)
        self.assertEqual(pair_count, 400)

    def test_every_binary_operator_associates_left(self):
        for operator in FROZEN_PRECEDENCE:
            with self.subTest(operator=operator):
                expression = parse_expression(f"a {operator} b {operator} c")
                self.assertIsInstance(expression, Binary)
                self.assertEqual(expression.operator, operator)
                self.assertIsInstance(expression.left, Binary)
                self.assertEqual(expression.left.operator, operator)

    def test_binary_nodes_preserve_full_spans_and_ast_source_ownership(self):
        source = SourceFile("Task106Span.Arc", "var result = left << right;")
        diagnostics = DiagnosticBag()
        program = Parser(Lexer(source, diagnostics).tokenize(), diagnostics).parse()
        self.assertFalse(diagnostics.has_errors, diagnostics.as_json())
        expression = program.declarations[0].initializer
        self.assertIsInstance(expression, Binary)
        self.assertEqual(expression.span.lexeme, "left << right")
        self.assertIs(expression.span.source, source)
        validate_ast(expression)

    def test_unary_postfix_and_assignment_boundaries_remain_separate(self):
        expression = parse_expression("-read(1)[0] * value")
        self.assertIsInstance(expression, Binary)
        self.assertIsInstance(expression.left, Unary)
        self.assertIsInstance(expression.left.operand, Index)
        self.assertIsInstance(expression.left.operand.collection, Call)
        assignment = parse_expression("first = second = value")
        self.assertIsInstance(assignment, Assign)
        self.assertIsInstance(assignment.value, Assign)
        self.assertEqual(parse_errors("a ** b"), ["ARC260"])

    def test_newly_parsed_bitwise_and_shift_forms_remain_non_executable(self):
        for operator in ("&", "|", "^", "<<", ">>"):
            with self.subTest(operator=operator):
                result = compile_source(
                    f"public int main() {{ var result = 1 {operator} 2; return 0; }};",
                    f"Task106Boundary{operator}.Arc",
                )
                self.assertFalse(result.ok)
                self.assertIn("ARC336", {item.code for item in result.diagnostics.items})


if __name__ == "__main__":
    unittest.main()
