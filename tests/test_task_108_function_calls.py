# SPDX-License-Identifier: Apache-2.0
"""Focused syntax and AST contract for Global Task 108."""

from __future__ import annotations

import json
from pathlib import Path
import unittest

from compiler.stage0.arc0.ast import Assign, Binary, Call, Index, Literal, Member, Name, ast_to_data, validate_ast
from compiler.stage0.arc0.diagnostics import DiagnosticBag
from compiler.stage0.arc0.lexer import Lexer
from compiler.stage0.arc0.parser import Parser
from compiler.stage0.arc0.source import SourceFile


ROOT = Path(__file__).resolve().parents[1]
TASK_DEFINITION = "Implement function calls and argument lists."


def parse_program(text: str):
    source = SourceFile("Task108Calls.Arc", text)
    diagnostics = DiagnosticBag()
    program = Parser(Lexer(source, diagnostics).tokenize(), diagnostics).parse()
    if diagnostics.has_errors:
        raise AssertionError(diagnostics.as_json())
    return source, program


def parse_expression(expression: str):
    _, program = parse_program(f"var result = {expression};")
    return program.declarations[0].initializer


def parse_error_codes(expression: str) -> list[str]:
    source = SourceFile("Task108InvalidCall.Arc", f"var result = {expression};")
    diagnostics = DiagnosticBag()
    Parser(Lexer(source, diagnostics).tokenize(), diagnostics).parse()
    return [item.code for item in diagnostics.items]


class Task108FunctionCallTests(unittest.TestCase):
    def test_authoritative_definition_and_grammar_are_preserved(self):
        roadmap = (ROOT / "Arc.md").read_text(encoding="utf-8")
        grammar = (ROOT / "spec" / "Arc.ebnf").read_text(encoding="utf-8")
        self.assertIn(f"108. {TASK_DEFINITION}", roadmap)
        self.assertIn('PostfixOperation      = Call | Index | Member | Conversion ;', grammar)
        self.assertIn('Call                  = "(" [ ArgumentList ] ")" ;', grammar)
        self.assertIn('ArgumentList          = Expression { "," Expression } ;', grammar)
        record_path = ROOT / "docs" / "task-108-function-calls.md"
        manifest_path = ROOT / "docs" / "task-108-function-calls.json"
        decision_path = ROOT / "decisions" / "0050-task-108-function-calls.md"
        self.assertTrue(record_path.is_file())
        self.assertTrue(manifest_path.is_file())
        self.assertTrue(decision_path.is_file())
        record = record_path.read_text(encoding="utf-8")
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        self.assertIn(TASK_DEFINITION, record)
        self.assertIn("Task 55's", record)
        self.assertEqual(manifest["schema"], "arc-task-108-function-calls-v1")
        self.assertEqual(manifest["task"], 108)
        self.assertEqual(manifest["definition"], TASK_DEFINITION)
        self.assertIn(manifest["status"], {"implemented_not_verified", "verified"})
        self.assertEqual(manifest["tests"]["focused_tests"], 8)
        if manifest["status"] == "verified":
            self.assertIn("148/148 passed", manifest["verification"]["public_clone_gate"])
            self.assertEqual(manifest["verification"]["implementation_evidence_commit"], "2f67170f5ea4a9f57303e4a421d3be3f2c779ec4")
            self.assertIn("149/149 passed", manifest["verification"]["verified_state_clone_gate"])
            self.assertEqual(manifest["verification"]["verified_state_commit"], "0b14d7be71cc2129b9681958fc973bd6ea4292d8")
            board = json.loads((ROOT / "docs" / "project-board.json").read_text(encoding="utf-8"))
            board_tasks = {
                task["id"]: task
                for phase in board["phases"]
                for task in phase["tasks"]
            }
            self.assertEqual(board_tasks[108]["status"], "verified")
            self.assertEqual(board_tasks[109]["status"], "implemented_not_verified")
        self.assertIn("Task 55", decision_path.read_text(encoding="utf-8"))

    def test_empty_argument_list_builds_a_zero_argument_call(self):
        call = parse_expression("tick()")
        self.assertIsInstance(call, Call)
        self.assertEqual(call.callee, Name("tick", call.callee.span))
        self.assertEqual(call.arguments, [])
        self.assertEqual(call.span.lexeme, "tick()")

    def test_positional_arguments_keep_source_order(self):
        call = parse_expression("choose(first, second, third)")
        self.assertIsInstance(call, Call)
        self.assertEqual(call.callee.value, "choose")
        self.assertEqual([argument.value for argument in call.arguments], ["first", "second", "third"])

    def test_each_argument_parses_as_a_full_assignment_expression(self):
        call = parse_expression("consume(target = source, 2 + 3 * 4)")
        self.assertIsInstance(call, Call)
        assignment, arithmetic = call.arguments
        self.assertIsInstance(assignment, Assign)
        self.assertEqual(assignment.operator, "=")
        self.assertIsInstance(arithmetic, Binary)
        self.assertEqual(arithmetic.operator, "+")
        self.assertIsInstance(arithmetic.right, Binary)
        self.assertEqual(arithmetic.right.operator, "*")

    def test_nested_calls_keep_argument_boundaries_and_order(self):
        call = parse_expression("outer(inner(1, 2), 3, deeper(4, 5))")
        self.assertIsInstance(call, Call)
        self.assertEqual(len(call.arguments), 3)
        first, second, third = call.arguments
        self.assertIsInstance(first, Call)
        self.assertEqual([value.value for value in first.arguments], [1, 2])
        self.assertIsInstance(second, Literal)
        self.assertEqual(second.value, 3)
        self.assertIsInstance(third, Call)
        self.assertEqual([value.value for value in third.arguments], [4, 5])

    def test_calls_compose_with_other_postfix_operations(self):
        expression = parse_expression("factory()[index].member(next())")
        self.assertIsInstance(expression, Call)
        self.assertIsInstance(expression.callee, Member)
        self.assertEqual(expression.callee.name, "member")
        self.assertIsInstance(expression.callee.object, Index)
        self.assertIsInstance(expression.callee.object.collection, Call)
        self.assertEqual(expression.callee.object.collection.callee.value, "factory")
        self.assertIsInstance(expression.arguments[0], Call)
        self.assertEqual(expression.arguments[0].callee.value, "next")

    def test_call_ast_serialization_and_spans_preserve_all_arguments(self):
        source, program = parse_program("var result = combine(first, nested(second));")
        call = program.declarations[0].initializer
        self.assertIsInstance(call, Call)
        self.assertIs(call.span.source, source)
        self.assertEqual(call.span.lexeme, "combine(first, nested(second))")
        validate_ast(program)
        encoded = json.dumps(ast_to_data(call), sort_keys=True)
        self.assertEqual(json.loads(encoded)["node"], "Call")
        self.assertEqual(len(json.loads(encoded)["arguments"]), 2)
        self.assertEqual(json.loads(encoded)["arguments"][1]["node"], "Call")

    def test_argument_separator_and_closing_delimiter_errors_are_reported(self):
        for expression in ("f(, 1)", "f(1,, 2)", "f(1,)"):
            with self.subTest(expression=expression):
                self.assertEqual(parse_error_codes(expression), ["ARC260"])
        self.assertEqual(parse_error_codes("f(1"), ["ARC255"])
        self.assertEqual(parse_error_codes("f("), ["ARC260"])


if __name__ == "__main__":
    unittest.main()
