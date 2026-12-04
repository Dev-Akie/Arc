# SPDX-License-Identifier: Apache-2.0
"""Focused parser contract for Global Task 113 switch syntax."""

from __future__ import annotations

import json
import os
from pathlib import Path
import unittest

from compiler.stage0.arc0.ast import Literal, SwitchStmt, ast_to_data
from compiler.stage0.arc0.diagnostics import DiagnosticBag
from compiler.stage0.arc0.lexer import Lexer
from compiler.stage0.arc0.parser import Parser
from compiler.stage0.arc0.source import SourceFile


ROOT = Path(__file__).resolve().parents[1]
TASK_DEFINITION = "Implement `switch`, `option`, and `default` parsing."


def parse_program(text: str):
    source = SourceFile("Task113.Arc", text)
    diagnostics = DiagnosticBag()
    program = Parser(Lexer(source, diagnostics).tokenize(), diagnostics).parse()
    return source, program, diagnostics


def main_switch(source: str) -> tuple[SourceFile, SwitchStmt, DiagnosticBag]:
    source_file, program, diagnostics = parse_program(source)
    if diagnostics.has_errors:
        return source_file, None, diagnostics  # type: ignore[return-value]
    function = next(item for item in program.declarations if getattr(item, "name", None) == "main")
    statement = next(item for item in function.body.statements if isinstance(item, SwitchStmt))
    return source_file, statement, diagnostics


class Task113SwitchParsingTests(unittest.TestCase):
    def test_authoritative_definition_and_frozen_switch_grammar_are_preserved(self):
        roadmap = (ROOT / "Arc.md").read_text(encoding="utf-8")
        grammar = (ROOT / "spec" / "Arc.ebnf").read_text(encoding="utf-8")
        policy = (ROOT / "spec" / "control-flow-policy.md").read_text(encoding="utf-8")
        self.assertIn(f"113. {TASK_DEFINITION}", roadmap)
        self.assertIn('SwitchStatement       = "switch" "(" Expression ")" "{"', grammar)
        self.assertIn('{ OptionClause } [ DefaultClause ] "}" ";" ;', grammar)
        self.assertIn('OptionClause          = "option" Expression { "," Expression }', grammar)
        self.assertIn('[ "if" Expression ] Block ;', grammar)
        self.assertIn('DefaultClause         = "default" Block ;', grammar)
        normalized_policy = " ".join(policy.split())
        for required in (
            "Option clauses precede the optional single `default` clause.",
            "Static duplicate pattern values report `ARC314`",
            "duplicate defaults report `ARC230`",
            "an option after default reports `ARC262`",
            "requires its trailing semicolon (`ARC233`)",
        ):
            self.assertIn(required, normalized_policy)

    def test_task_record_decision_and_gate_registration_cover_task_113(self):
        required = (
            "docs/task-113-switch-parsing.md",
            "docs/task-113-switch-parsing.json",
            "decisions/0055-task-113-switch-parsing.md",
            "tests/test_task_113_switch_parsing.py",
        )
        for relative in required:
            with self.subTest(path=relative):
                path = ROOT / relative
                self.assertTrue(path.is_file(), path)
                self.assertIn(TASK_DEFINITION, path.read_text(encoding="utf-8"))
        marker = "tests.test_task_113_switch_parsing"
        for relative in (
            ".github/workflows/arc-bootstrap.yml",
            "scripts/check_contributor_reproduction.py",
            "tests/test_task_30_contributor_reproduction.py",
        ):
            with self.subTest(gate=relative):
                self.assertIn(marker, (ROOT / relative).read_text(encoding="utf-8"))

    def test_switch_without_clauses_and_switch_without_default_parse(self):
        _, empty, diagnostics = main_switch(
            "public int main() { switch (1) { }; return 0; };"
        )
        self.assertFalse(diagnostics.has_errors, [item.to_dict() for item in diagnostics.items])
        self.assertIsInstance(empty, SwitchStmt)
        self.assertEqual(empty.options, [])
        self.assertIsNone(empty.default_block)

        _, no_default, diagnostics = main_switch(
            "public int main() { switch (2) { option 1 { return 1; } "
            "option 2 { return 2; } }; return 0; };"
        )
        self.assertFalse(diagnostics.has_errors, [item.to_dict() for item in diagnostics.items])
        self.assertEqual(len(no_default.options), 2)
        self.assertIsNone(no_default.default_block)

    def test_options_preserve_expression_order_multiple_patterns_and_optional_guard(self):
        _, switch, diagnostics = main_switch(
            "public int main() { switch (3) { "
            "option 1, 2 + 1, 4 if true { return 8; } "
            "option 5 if false { return 9; } }; return 0; };"
        )
        self.assertFalse(diagnostics.has_errors, [item.to_dict() for item in diagnostics.items])
        self.assertEqual(len(switch.options), 2)
        first, second = switch.options
        self.assertEqual([item.value for item in first.patterns if isinstance(item, Literal)], [1, 4])
        self.assertEqual(first.patterns[1].operator, "+")
        self.assertIsInstance(first.guard, Literal)
        self.assertTrue(first.guard.value)
        self.assertIsInstance(second.guard, Literal)
        self.assertFalse(second.guard.value)
        self.assertEqual(len(first.body.statements), 1)

    def test_default_is_optional_single_final_clause_and_ast_serializes(self):
        _, switch, diagnostics = main_switch(
            "public int main() { switch (2) { option 1 { return 1; } "
            "default { return 2; } }; return 0; };"
        )
        self.assertFalse(diagnostics.has_errors, [item.to_dict() for item in diagnostics.items])
        self.assertIsNotNone(switch.default_block)
        serialized = ast_to_data(switch)
        self.assertEqual(serialized["node"], "SwitchStmt")
        self.assertEqual(len(serialized["options"]), 1)
        self.assertIsNotNone(serialized["default_block"])

    def test_nested_switches_parse_inside_option_and_default_blocks(self):
        _, outer, diagnostics = main_switch(
            "public int main() { switch (1) { option 1 { "
            "switch (2) { option 2 { return 1; } }; "
            "} default { switch (3) { default { return 3; } }; } }; return 0; };"
        )
        self.assertFalse(diagnostics.has_errors, [item.to_dict() for item in diagnostics.items])
        self.assertIsInstance(outer.options[0].body.statements[0], SwitchStmt)
        self.assertIsInstance(outer.default_block.statements[0], SwitchStmt)

    def test_switch_span_includes_required_semicolon_and_excludes_following_statement(self):
        source = "public int main() { switch (1) { default { return 1; } }; return 0; };"
        source_file, switch, diagnostics = main_switch(source)
        self.assertFalse(diagnostics.has_errors, [item.to_dict() for item in diagnostics.items])
        self.assertIs(switch.span.source, source_file)
        self.assertEqual(source[switch.span.start:switch.span.end], "switch (1) { default { return 1; } };")

    def test_required_delimiters_and_clause_blocks_are_diagnosed(self):
        cases = (
            ("switch 1 { };", "ARC227"),
            ("switch (1 { };", "ARC228"),
            ("switch (1) option 1 { };", "ARC229"),
            ("switch (1) { option 1 return 1; };", "ARC221"),
            ("switch (1) { default return 1; };", "ARC221"),
            ("switch (1) { option 1 { }", None),
        )
        for statement, expected in cases:
            with self.subTest(statement=statement):
                _, _, diagnostics = parse_program(f"public int main() {{ {statement} return 0; }};")
                codes = {item.code for item in diagnostics.items}
                if expected is not None:
                    self.assertIn(expected, codes)
                else:
                    self.assertTrue(codes)

    def test_malformed_clause_order_duplicate_default_and_terminator_are_rejected(self):
        cases = (
            ("switch (1) { default { } option 1 { } };", "ARC262"),
            ("switch (1) { default { } default { } };", "ARC230"),
            ("switch (1) { option 1 { } @ };", None),
            ("switch (1) { option 1 { } } return 0;", "ARC233"),
        )
        for statement, expected in cases:
            with self.subTest(statement=statement):
                _, _, diagnostics = parse_program(f"public int main() {{ {statement} return 0; }};")
                codes = {item.code for item in diagnostics.items}
                self.assertTrue(codes)
                if expected is not None:
                    self.assertIn(expected, codes)

    def test_generated_audit_and_board_status_agree_with_manifest(self):
        manifest = json.loads((ROOT / "docs" / "task-113-switch-parsing.json").read_text(encoding="utf-8"))
        audit = json.loads((ROOT / "docs" / "task-audit-1-770.json").read_text(encoding="utf-8"))
        board = json.loads((ROOT / "docs" / "project-board.json").read_text(encoding="utf-8"))
        audit_task = next(item for item in audit["records"] if item["task"] == 113)
        board_task = next(task for phase in board["phases"] for task in phase["tasks"] if task["id"] == 113)
        self.assertEqual(audit_task["definition"], TASK_DEFINITION)
        self.assertEqual(board_task["definition"], TASK_DEFINITION)
        self.assertEqual(audit_task["status"], board_task["status"])
        if os.environ.get("ARC_AUDIT_GENERATION") != "1":
            self.assertEqual(audit_task["status"], manifest["status"])


if __name__ == "__main__":
    unittest.main()
