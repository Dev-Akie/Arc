# SPDX-License-Identifier: Apache-2.0

"""Focused parser contract for Global Task 112 conditionals."""

from __future__ import annotations

import json
import os
from pathlib import Path
import unittest

from compiler.stage0.arc0.ast import IfStmt, Literal, ast_to_data
from compiler.stage0.arc0.diagnostics import DiagnosticBag
from compiler.stage0.arc0.lexer import Lexer
from compiler.stage0.arc0.parser import Parser
from compiler.stage0.arc0.source import SourceFile


ROOT = Path(__file__).resolve().parents[1]
TASK_DEFINITION = "Implement `if`, `else if`, and `else` parsing, including nested conditionals."


def parse_program(text: str):
    source = SourceFile("Task112.Arc", text)
    diagnostics = DiagnosticBag()
    program = Parser(Lexer(source, diagnostics).tokenize(), diagnostics).parse()
    return source, program, diagnostics


def main_if(source: str) -> tuple[SourceFile, IfStmt, DiagnosticBag]:
    source_file, program, diagnostics = parse_program(source)
    if diagnostics.has_errors:
        return source_file, None, diagnostics  # type: ignore[return-value]
    function = next(item for item in program.declarations if getattr(item, "name", None) == "main")
    conditional = next(item for item in function.body.statements if isinstance(item, IfStmt))
    return source_file, conditional, diagnostics


class Task112ConditionalParsingTests(unittest.TestCase):
    def test_authoritative_definition_and_frozen_grammar_are_preserved(self):
        roadmap = (ROOT / "Arc.md").read_text(encoding="utf-8")
        grammar = (ROOT / "spec" / "Arc.ebnf").read_text(encoding="utf-8")
        policy = (ROOT / "spec" / "control-flow-policy.md").read_text(encoding="utf-8")
        self.assertIn(f"112. {TASK_DEFINITION}", roadmap)
        self.assertIn('IfStatement           = "if" "(" Expression ")" Block', grammar)
        self.assertIn('{ "else" "if" "(" Expression ")" Block }', grammar)
        self.assertIn('[ "else" Block ] ";" ;', grammar)
        normalized_policy = " ".join(policy.split())
        for required in (
            "nested conditional",
            "At most one final `else` is allowed, and it cannot be followed by a new `else if`.",
            "ARC223",
        ):
            self.assertIn(required, normalized_policy)

    def test_task_record_and_decision_preserve_exact_scope(self):
        record = ROOT / "docs" / "task-112-conditional-parsing.md"
        manifest = ROOT / "docs" / "task-112-conditional-parsing.json"
        decision = ROOT / "decisions" / "0054-task-112-conditional-parsing.md"
        for path in (record, manifest, decision):
            self.assertTrue(path.is_file(), path)
            self.assertIn(TASK_DEFINITION, path.read_text(encoding="utf-8"))

    def test_task_contract_is_registered_in_ci_and_contributor_reproduction(self):
        marker = "tests.test_task_112_conditionals"
        for relative in (
            ".github/workflows/arc-bootstrap.yml",
            "scripts/check_contributor_reproduction.py",
            "tests/test_task_30_contributor_reproduction.py",
        ):
            with self.subTest(path=relative):
                self.assertIn(marker, (ROOT / relative).read_text(encoding="utf-8"))

    def test_manifest_generated_audit_and_project_board_statuses_agree(self):
        manifest = json.loads((ROOT / "docs" / "task-112-conditional-parsing.json").read_text(encoding="utf-8"))
        audit = json.loads((ROOT / "docs" / "task-audit-1-770.json").read_text(encoding="utf-8"))
        board = json.loads((ROOT / "docs" / "project-board.json").read_text(encoding="utf-8"))
        audit_task = next(item for item in audit["records"] if item["task"] == 112)
        board_task = next(task for phase in board["phases"] for task in phase["tasks"] if task["id"] == 112)
        self.assertEqual(audit_task["definition"], TASK_DEFINITION)
        self.assertEqual(board_task["definition"], TASK_DEFINITION)
        self.assertEqual(audit_task["status"], board_task["status"])
        if os.environ.get("ARC_AUDIT_GENERATION") != "1":
            self.assertEqual(audit_task["status"], manifest["status"])

    def test_if_without_else_is_one_condition_and_no_fallback(self):
        _, conditional, diagnostics = main_if(
            "public int main() { if (true) { return 1; }; return 0; };"
        )
        self.assertFalse(diagnostics.has_errors, [item.to_dict() for item in diagnostics.items])
        self.assertEqual(len(conditional.branches), 1)
        condition, body = conditional.branches[0]
        self.assertIsInstance(condition, Literal)
        self.assertEqual(condition.value, True)
        self.assertIsNotNone(body.span)
        self.assertIsNone(conditional.else_block)

    def test_multiple_else_if_branches_keep_source_order_and_optional_else(self):
        _, conditional, diagnostics = main_if(
            "public int main() { if (false) { return 1; } "
            "else if (true) { return 2; } else if (false) { return 3; } "
            "else { return 4; }; return 0; };"
        )
        self.assertFalse(diagnostics.has_errors, [item.to_dict() for item in diagnostics.items])
        self.assertEqual(len(conditional.branches), 3)
        self.assertEqual([branch[0].value for branch in conditional.branches], [False, True, False])
        self.assertIsNotNone(conditional.else_block)

    def test_nested_conditionals_parse_in_each_branch_body(self):
        source = """public int main() {
    if (true) {
        if (false) { return 1; } else { return 2; };
    } else if (false) {
        if (true) { return 3; };
    } else {
        if (true) { return 4; } else if (false) { return 5; } else { return 6; };
    };
    return 0;
};"""
        _, conditional, diagnostics = main_if(source)
        self.assertFalse(diagnostics.has_errors, [item.to_dict() for item in diagnostics.items])
        self.assertEqual(len(conditional.branches), 2)
        self.assertIsInstance(conditional.branches[0][1].statements[0], IfStmt)
        self.assertIsInstance(conditional.branches[1][1].statements[0], IfStmt)
        self.assertIsInstance(conditional.else_block.statements[0], IfStmt)
        serialized = ast_to_data(conditional)
        self.assertEqual(serialized["node"], "IfStmt")
        self.assertEqual(len(serialized["branches"]), 2)

    def test_conditional_span_includes_final_semicolon_and_not_following_statement(self):
        source = "public int main() { if (true) { return 1; }; return 0; };"
        source_file, conditional, diagnostics = main_if(source)
        self.assertFalse(diagnostics.has_errors, [item.to_dict() for item in diagnostics.items])
        self.assertIsNotNone(conditional.span)
        self.assertIs(conditional.span.source, source_file)
        self.assertEqual(source[conditional.span.start:conditional.span.end], "if (true) { return 1; };")

    def test_missing_complete_conditional_terminator_is_rejected(self):
        _, _, diagnostics = parse_program("public int main() { if (true) { return 1; } return 0; };")
        self.assertIn("ARC223", {item.code for item in diagnostics.items})

    def test_required_condition_parentheses_are_diagnosed(self):
        _, _, opening = parse_program("public int main() { if true { return 1; }; return 0; };")
        _, _, closing = parse_program("public int main() { if (true { return 1; }; return 0; };")
        self.assertIn("ARC225", {item.code for item in opening.items})
        self.assertIn("ARC226", {item.code for item in closing.items})

    def test_else_if_requires_a_condition_parenthesis_and_block(self):
        _, _, diagnostics = parse_program(
            "public int main() { if (true) { return 1; } else if { return 2; }; return 0; };"
        )
        self.assertIn("ARC225", {item.code for item in diagnostics.items})

        _, _, malformed_else_if = parse_program(
            "public int main() { if (true) { return 1; } else (false) { return 2; }; return 0; };"
        )
        self.assertIn("ARC224", {item.code for item in malformed_else_if.items})

    def test_second_final_else_and_else_if_after_else_are_rejected(self):
        invalid_sources = (
            "public int main() { if (true) { return 1; } else { return 2; } else { return 3; }; return 0; };",
            "public int main() { if (true) { return 1; } else { return 2; } else if (false) { return 3; }; return 0; };",
        )
        for source in invalid_sources:
            with self.subTest(source=source):
                _, _, diagnostics = parse_program(source)
                self.assertTrue(diagnostics.has_errors)

    def test_else_cannot_be_detached_after_the_complete_conditional(self):
        _, _, diagnostics = parse_program(
            "public int main() { if (true) { return 1; }; else { return 2; }; return 0; };"
        )
        self.assertTrue(diagnostics.has_errors)


if __name__ == "__main__":
    unittest.main()
