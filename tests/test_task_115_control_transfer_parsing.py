# SPDX-License-Identifier: Apache-2.0
"""Focused parser contract for Global Task 115 control transfers."""

from __future__ import annotations

import json
import os
from pathlib import Path
import unittest

from compiler.stage0.arc0.ast import (
    Binary,
    BreakStmt,
    Call,
    ContinueStmt,
    DoWhileStmt,
    IfStmt,
    ReturnStmt,
    WhileStmt,
    ast_to_data,
)
from compiler.stage0.arc0.diagnostics import DiagnosticBag
from compiler.stage0.arc0.lexer import Lexer
from compiler.stage0.arc0.parser import Parser
from compiler.stage0.arc0.source import SourceFile


ROOT = Path(__file__).resolve().parents[1]
TASK_DEFINITION = "Implement `break`, `continue`, and `return` parsing."


def parse_program(text: str):
    source = SourceFile("Task115.Arc", text)
    diagnostics = DiagnosticBag()
    program = Parser(Lexer(source, diagnostics).tokenize(), diagnostics).parse()
    return source, program, diagnostics


def main_statements(text: str):
    source, program, diagnostics = parse_program(text)
    if diagnostics.has_errors:
        return source, None, diagnostics
    function = next(item for item in program.declarations if getattr(item, "name", None) == "main")
    return source, function.body.statements, diagnostics


class Task115ControlTransferParsingTests(unittest.TestCase):
    def test_authoritative_definition_and_frozen_syntax_policy_are_preserved(self):
        roadmap = (ROOT / "Arc.md").read_text(encoding="utf-8")
        grammar = " ".join((ROOT / "spec" / "Arc.ebnf").read_text(encoding="utf-8").split())
        loop_policy = " ".join((ROOT / "spec" / "control-flow-policy.md").read_text(encoding="utf-8").split())
        function_policy = " ".join((ROOT / "spec" / "function-policy.md").read_text(encoding="utf-8").split())
        self.assertIn(f"115. {TASK_DEFINITION}", roadmap)
        for production in (
            'ReturnStatement = "return" [ Expression ] ";" ;',
            'BreakStatement = "break" ";" ;',
            'ContinueStatement = "continue" ";" ;',
        ):
            self.assertIn(production, grammar)
        self.assertIn("`break;` exits the nearest loop.", loop_policy)
        self.assertIn("`continue;` transfers to the nearest loop's", loop_policy)
        self.assertIn("Both are invalid outside a loop (`ARC316`)", loop_policy)
        self.assertIn("A `void` function may fall through or execute bare `return;`.", function_policy)
        self.assertIn("Non-`void` functions require a compatible return value", function_policy)

    def test_task_record_decision_and_gate_registration_cover_task_115(self):
        for relative in (
            "docs/task-115-control-transfer-parsing.md",
            "docs/task-115-control-transfer-parsing.json",
            "decisions/0057-task-115-control-transfer-parsing.md",
            "tests/test_task_115_control_transfer_parsing.py",
        ):
            with self.subTest(path=relative):
                path = ROOT / relative
                self.assertTrue(path.is_file(), path)
                self.assertIn(TASK_DEFINITION, path.read_text(encoding="utf-8"))
        marker = "tests.test_task_115_control_transfer_parsing"
        for relative in (
            ".github/workflows/arc-bootstrap.yml",
            "scripts/check_contributor_reproduction.py",
            "tests/test_task_30_contributor_reproduction.py",
        ):
            with self.subTest(gate=relative):
                self.assertIn(marker, (ROOT / relative).read_text(encoding="utf-8"))

    def test_return_parses_bare_and_value_forms_with_complete_expressions(self):
        _, statements, diagnostics = main_statements(
            "public int add(int left, int right) { return left + right; }; "
            "public void stop() { return; }; "
            "public int main() { return add(20 + 22, 1); };"
        )
        self.assertFalse(diagnostics.has_errors, [item.to_dict() for item in diagnostics.items])
        self.assertEqual(len(statements), 1)
        returned = statements[0]
        self.assertIsInstance(returned, ReturnStmt)
        self.assertIsInstance(returned.expression, Call)
        self.assertEqual(returned.expression.callee.value, "add")
        self.assertEqual(len(returned.expression.arguments), 2)
        self.assertEqual(ast_to_data(returned)["node"], "ReturnStmt")

        _, void_statements, void_diagnostics = main_statements("public int main() { return; };")
        self.assertFalse(void_diagnostics.has_errors, [item.to_dict() for item in void_diagnostics.items])
        self.assertIsNone(void_statements[0].expression)

    def test_return_expression_preserves_operator_precedence(self):
        _, statements, diagnostics = main_statements("public int main() { return 10 + 2 * 3; };")
        self.assertFalse(diagnostics.has_errors, [item.to_dict() for item in diagnostics.items])
        expression = statements[0].expression
        self.assertIsInstance(expression, Binary)
        self.assertEqual(expression.operator, "+")
        self.assertIsInstance(expression.right, Binary)
        self.assertEqual(expression.right.operator, "*")

    def test_break_and_continue_construct_distinct_statement_nodes(self):
        _, statements, diagnostics = main_statements(
            "public int main() { while (ready) { break; continue; }; return 0; };"
        )
        self.assertFalse(diagnostics.has_errors, [item.to_dict() for item in diagnostics.items])
        loop = statements[0]
        self.assertIsInstance(loop, WhileStmt)
        self.assertIsInstance(loop.body.statements[0], BreakStmt)
        self.assertIsInstance(loop.body.statements[1], ContinueStmt)
        self.assertEqual(ast_to_data(loop.body.statements[0])["node"], "BreakStmt")
        self.assertEqual(ast_to_data(loop.body.statements[1])["node"], "ContinueStmt")

    def test_control_transfer_nodes_parse_inside_nested_blocks_and_conditionals(self):
        _, statements, diagnostics = main_statements(
            "public int main() { while (ready) { if (done) { break; } else { continue; }; }; "
            "do { return result; } while (again); return 0; };"
        )
        self.assertFalse(diagnostics.has_errors, [item.to_dict() for item in diagnostics.items])
        loop = statements[0]
        self.assertIsInstance(loop, WhileStmt)
        branch = loop.body.statements[0]
        self.assertIsInstance(branch, IfStmt)
        self.assertIsInstance(branch.branches[0][1].statements[0], BreakStmt)
        self.assertIsInstance(branch.else_block.statements[0], ContinueStmt)
        post_test = statements[1]
        self.assertIsInstance(post_test, DoWhileStmt)
        self.assertIsInstance(post_test.body.statements[0], ReturnStmt)

    def test_control_transfer_spans_include_keyword_expression_and_semicolon(self):
        snippets = (
            "return;",
            "return answer + 1;",
            "break;",
            "continue;",
        )
        for snippet in snippets:
            with self.subTest(snippet=snippet):
                source_text = f"public int main() {{ {snippet} return 0; }};"
                source, statements, diagnostics = main_statements(source_text)
                self.assertFalse(diagnostics.has_errors, [item.to_dict() for item in diagnostics.items])
                node = statements[0]
                self.assertIs(node.span.source, source)
                self.assertEqual(source_text[node.span.start:node.span.end], snippet)

    def test_each_control_transfer_requires_its_frozen_semicolon(self):
        cases = (
            ("return 1", "ARC216"),
            ("break", "ARC217"),
            ("continue", "ARC218"),
        )
        for statement, diagnostic in cases:
            with self.subTest(statement=statement):
                _, _, diagnostics = parse_program(f"public int main() {{ {statement} }};")
                self.assertIn(diagnostic, {item.code for item in diagnostics.items})

    def test_malformed_return_expression_is_rejected(self):
        _, _, diagnostics = parse_program("public int main() { return 1 + ; };")
        self.assertTrue(diagnostics.has_errors)

    def test_generated_audit_and_project_board_status_match_task_manifest(self):
        manifest = json.loads((ROOT / "docs" / "task-115-control-transfer-parsing.json").read_text(encoding="utf-8"))
        audit = json.loads((ROOT / "docs" / "task-audit-1-770.json").read_text(encoding="utf-8"))
        board = json.loads((ROOT / "docs" / "project-board.json").read_text(encoding="utf-8"))
        audit_task = next(item for item in audit["records"] if item["task"] == 115)
        board_task = next(task for phase in board["phases"] for task in phase["tasks"] if task["id"] == 115)
        self.assertEqual(audit_task["definition"], TASK_DEFINITION)
        self.assertEqual(board_task["definition"], TASK_DEFINITION)
        self.assertEqual(audit_task["status"], board_task["status"])
        if os.environ.get("ARC_AUDIT_GENERATION") != "1":
            self.assertEqual(audit_task["status"], manifest["status"])


if __name__ == "__main__":
    unittest.main()
