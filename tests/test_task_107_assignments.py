# SPDX-License-Identifier: Apache-2.0

"""Focused contract for Global Task 107 assignment-expression parsing."""

from __future__ import annotations

from itertools import product
import json
from pathlib import Path
import unittest

from compiler.stage0.arc0.ast import Assign, Binary, Index, Member, Name, ast_to_data, validate_ast
from compiler.stage0.arc0.diagnostics import DiagnosticBag
from compiler.stage0.arc0.lexer import Lexer
from compiler.stage0.arc0.operator_policy import (
    ARC_01_ASSIGNMENT_OPERATORS,
    ARC_01_COMPOUND_ASSIGNMENT_OPERATORS,
    ARC_01_OPERATOR_ASSOCIATIVITY,
    ARC_01_OPERATOR_PRECEDENCE,
    STAGE0_ASSIGNMENT_OPERATORS,
)
from compiler.stage0.arc0.parser import Parser
from compiler.stage0.arc0.pipeline import compile_source
from compiler.stage0.arc0.source import SourceFile


TASK_DEFINITION = "Implement assignments and compound assignments."
ASSIGNMENT_OPERATORS = ("=", "+=", "-=", "*=", "/=", "%=")
ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / "docs" / "task-107-assignments.md"
MANIFEST = ROOT / "docs" / "task-107-assignments.json"
DECISION = ROOT / "decisions" / "0049-task-107-assignments.md"


def parse_initializer(expression: str):
    text = f"var result = {expression};"
    source = SourceFile("Task107Assignments.Arc", text)
    diagnostics = DiagnosticBag()
    program = Parser(Lexer(source, diagnostics).tokenize(), diagnostics).parse()
    if diagnostics.has_errors:
        raise AssertionError(diagnostics.as_json())
    return source, program, program.declarations[0].initializer


def parse_errors(expression: str) -> list[str]:
    source = SourceFile("Task107InvalidAssignments.Arc", f"var result = {expression};")
    diagnostics = DiagnosticBag()
    Parser(Lexer(source, diagnostics).tokenize(), diagnostics).parse()
    return [item.code for item in diagnostics.items]


class Task107AssignmentTests(unittest.TestCase):
    def test_authoritative_definition_and_task_evidence_records_exist(self):
        self.assertIn(f"107. {TASK_DEFINITION}", (ROOT / "Arc.md").read_text(encoding="utf-8"))
        for path in (RECORD, MANIFEST, DECISION):
            self.assertTrue(path.is_file(), path)
        record_text = RECORD.read_text(encoding="utf-8")
        self.assertIn(TASK_DEFINITION, record_text)
        self.assertIn("Status:", record_text)
        self.assertRegex(record_text, r"Status: (implemented_not_verified|verified)")
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        self.assertEqual(manifest["task"], 107)
        self.assertEqual(manifest["definition"], TASK_DEFINITION)
        self.assertIn(manifest["status"], {"implemented_not_verified", "verified"})
        self.assertEqual(set(manifest["assignment_operators"]), set(ASSIGNMENT_OPERATORS))

    def test_selected_assignment_operator_inventory_is_exact(self):
        self.assertEqual(ARC_01_ASSIGNMENT_OPERATORS, frozenset({"="}))
        self.assertEqual(ARC_01_COMPOUND_ASSIGNMENT_OPERATORS, frozenset({"+=", "-=", "*=", "/=", "%="}))
        self.assertEqual(STAGE0_ASSIGNMENT_OPERATORS, frozenset(ASSIGNMENT_OPERATORS))
        for operator in ASSIGNMENT_OPERATORS:
            self.assertEqual(ARC_01_OPERATOR_PRECEDENCE[operator], 1)
            self.assertEqual(ARC_01_OPERATOR_ASSOCIATIVITY[operator], "right")

    def test_every_selected_operator_builds_an_assignment_ast(self):
        for operator in ASSIGNMENT_OPERATORS:
            with self.subTest(operator=operator):
                _, program, expression = parse_initializer(f"target {operator} value")
                self.assertIsInstance(expression, Assign)
                self.assertIsInstance(expression.target, Name)
                self.assertEqual(expression.target.value, "target")
                self.assertEqual(expression.operator, operator)
                self.assertIsInstance(expression.value, Name)
                self.assertEqual(expression.value.value, "value")
                validate_ast(program)

    def test_all_ordered_assignment_operator_pairs_associate_to_the_right(self):
        pair_count = 0
        for left_operator, right_operator in product(ASSIGNMENT_OPERATORS, repeat=2):
            with self.subTest(left=left_operator, right=right_operator):
                pair_count += 1
                _, _, expression = parse_initializer(
                    f"first {left_operator} second {right_operator} third"
                )
                self.assertIsInstance(expression, Assign)
                self.assertEqual(expression.operator, left_operator)
                self.assertIsInstance(expression.value, Assign)
                self.assertEqual(expression.value.operator, right_operator)
        self.assertEqual(pair_count, 36)

    def test_binary_precedence_binds_inside_assignment_operands(self):
        _, _, expression = parse_initializer("target += first + second * third")
        self.assertIsInstance(expression, Assign)
        self.assertEqual(expression.operator, "+=")
        self.assertIsInstance(expression.value, Binary)
        self.assertEqual(expression.value.operator, "+")
        self.assertIsInstance(expression.value.right, Binary)
        self.assertEqual(expression.value.right.operator, "*")

    def test_name_index_and_member_targets_are_preserved_in_assignment_ast(self):
        cases = (
            ("name = value", Name),
            ("items[index + 1] += value", Index),
            ("holder.field -= value", Member),
        )
        for expression_text, target_type in cases:
            with self.subTest(expression=expression_text):
                _, program, expression = parse_initializer(expression_text)
                self.assertIsInstance(expression, Assign)
                self.assertIsInstance(expression.target, target_type)
                validate_ast(program)

    def test_assignment_and_compound_assignment_are_valid_expression_statements(self):
        text = "public int main() { var value = 1; value += 2; return value; };"
        source = SourceFile("Task107AssignmentStatement.Arc", text)
        diagnostics = DiagnosticBag()
        program = Parser(Lexer(source, diagnostics).tokenize(), diagnostics).parse()
        self.assertFalse(diagnostics.has_errors, diagnostics.as_json())
        statement = program.declarations[0].body.statements[1]
        self.assertIsInstance(statement.expression, Assign)
        self.assertEqual(statement.expression.operator, "+=")
        validate_ast(program)

    def test_non_lvalue_left_sides_are_rejected_with_arc254(self):
        for expression in ("1 = value", "first + second = value", "call() += value"):
            with self.subTest(expression=expression):
                self.assertIn("ARC254", parse_errors(expression))

    def test_member_target_syntax_does_not_bypass_task_49_semantic_restriction(self):
        result = compile_source(
            "public int main() { var value = 1; value.member = 2; return 0; };",
            "Task107MemberBoundary.Arc",
        )
        self.assertFalse(result.ok)
        self.assertIn("ARC346", {item.code for item in result.diagnostics.items})

    def test_assignment_source_spans_and_ast_serialization_are_stable(self):
        source, program, expression = parse_initializer("items[index] += left = right")
        self.assertIsInstance(expression, Assign)
        self.assertEqual(expression.span.lexeme, "items[index] += left = right")
        self.assertEqual(expression.target.span.lexeme, "items[index]")
        self.assertIsInstance(expression.value, Assign)
        self.assertEqual(expression.value.span.lexeme, "left = right")
        self.assertIs(expression.span.source, source)
        self.assertEqual(
            ast_to_data(expression),
            {
                "node": "Assign",
                "target": {
                    "node": "Index",
                    "collection": {"node": "Name", "value": "items"},
                    "index": {"node": "Name", "value": "index"},
                },
                "operator": "+=",
                "value": {
                    "node": "Assign",
                    "target": {"node": "Name", "value": "left"},
                    "operator": "=",
                    "value": {"node": "Name", "value": "right"},
                },
            },
        )
        validate_ast(program)


if __name__ == "__main__":
    unittest.main()
