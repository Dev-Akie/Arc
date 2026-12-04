# SPDX-License-Identifier: Apache-2.0
"""Focused parser recovery and bounded-progress contract for Global Task 116."""

from __future__ import annotations

import subprocess
import sys
import os
import json
from pathlib import Path
import unittest

from compiler.stage0.arc0.ast import IfStmt, ReturnStmt
from compiler.stage0.arc0.diagnostics import DiagnosticBag
from compiler.stage0.arc0.lexer import Lexer
from compiler.stage0.arc0.parser import Parser
from compiler.stage0.arc0.source import SourceFile


ROOT = Path(__file__).resolve().parents[1]
TASK_DEFINITION = "Implement syntax error recovery at semicolons and block boundaries without infinite loops."


def parse_program(text: str):
    diagnostics = DiagnosticBag()
    source = SourceFile("Task116.Arc", text)
    program = Parser(Lexer(source, diagnostics).tokenize(), diagnostics).parse()
    return program, diagnostics


def function_named(program, name: str):
    return next(item for item in program.declarations if getattr(item, "name", None) == name)


class Task116ParserErrorRecoveryTests(unittest.TestCase):
    def test_exact_authoritative_definition_is_preserved(self):
        roadmap = (ROOT / "Arc.md").read_text(encoding="utf-8")
        self.assertIn(f"116. {TASK_DEFINITION}", roadmap)

    def test_task_record_and_focused_suite_are_registered_in_all_required_gates(self):
        manifest_path = ROOT / "docs" / "task-116-parser-error-recovery.json"
        record_path = ROOT / "docs" / "task-116-parser-error-recovery.md"
        decision_path = ROOT / "decisions" / "0058-task-116-parser-error-recovery.md"
        for path in (manifest_path, record_path, decision_path):
            self.assertTrue(path.is_file(), f"missing Task 116 artifact: {path.relative_to(ROOT)}")
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        self.assertEqual(manifest["task"], 116)
        self.assertEqual(manifest["definition"], TASK_DEFINITION)
        self.assertIn("tests.test_task_116_parser_error_recovery", (ROOT / ".github/workflows/arc-bootstrap.yml").read_text(encoding="utf-8"))
        contributor_gate = (ROOT / "scripts/check_contributor_reproduction.py").read_text(encoding="utf-8")
        self.assertIn("tests/test_task_116_parser_error_recovery.py", contributor_gate)
        self.assertIn("tests.test_task_116_parser_error_recovery", contributor_gate)
        self.assertIn("verify_task_116_focused_tests", (ROOT / "scripts/generate_task_audit.py").read_text(encoding="utf-8"))

    def test_manifest_generated_audit_and_project_board_status_agree(self):
        manifest = json.loads((ROOT / "docs/task-116-parser-error-recovery.json").read_text(encoding="utf-8"))
        audit = json.loads((ROOT / "docs/task-audit-1-770.json").read_text(encoding="utf-8"))
        board = json.loads((ROOT / "docs/project-board.json").read_text(encoding="utf-8"))
        audit_record = next(item for item in audit["records"] if item["task"] == 116)
        board_task = next(task for phase in board["phases"] for task in phase["tasks"] if task["id"] == 116)
        self.assertIn(manifest["status"], {"implemented_not_verified", "verified"})
        self.assertEqual(audit_record["definition"], TASK_DEFINITION)
        self.assertEqual(board_task["definition"], TASK_DEFINITION)
        if os.environ.get("ARC_AUDIT_GENERATION") != "1":
            self.assertEqual(manifest["status"], audit_record["status"])
            self.assertEqual(manifest["status"], board_task["status"])

    def test_block_recovery_consumes_semicolon_and_parses_later_statement(self):
        program, diagnostics = parse_program(
            "int main() { var broken = ; return 1; }; int after() { return 2; };"
        )
        self.assertTrue(diagnostics.has_errors)
        main = function_named(program, "main")
        self.assertEqual([type(statement) for statement in main.body.statements], [ReturnStmt])
        self.assertEqual(function_named(program, "after").name, "after")

    def test_block_boundary_is_left_for_closing_block_and_outer_parse_resumes(self):
        program, diagnostics = parse_program(
            "int main() { if (true) { var broken = } ; return 4; }; int after() { return 2; };"
        )
        self.assertTrue(diagnostics.has_errors)
        main = function_named(program, "main")
        self.assertIsInstance(main.body.statements[0], IfStmt)
        nested = main.body.statements[0].branches[0][1]
        self.assertEqual(nested.statements, [])
        self.assertIsInstance(main.body.statements[1], ReturnStmt)
        self.assertEqual(function_named(program, "after").name, "after")

    def test_multiple_semicolon_errors_recover_independently(self):
        program, diagnostics = parse_program(
            "int main() { var first = ; var second = ; return 9; };"
        )
        self.assertGreaterEqual(len(diagnostics.items), 2)
        main = function_named(program, "main")
        self.assertEqual([type(statement) for statement in main.body.statements], [ReturnStmt])

    def test_top_level_semicolon_recovery_keeps_later_declaration(self):
        program, diagnostics = parse_program("var broken = ; int after() { return 2; };")
        self.assertTrue(diagnostics.has_errors)
        self.assertEqual([item.name for item in program.declarations], ["after"])

    def test_unmatched_top_level_block_boundary_makes_progress(self):
        program, diagnostics = parse_program("} int after() { return 2; };")
        self.assertTrue(diagnostics.has_errors)
        self.assertEqual([item.name for item in program.declarations], ["after"])

    def test_malformed_boundary_corpus_terminates_in_isolated_process(self):
        script = r"""
from compiler.stage0.arc0.diagnostics import DiagnosticBag
from compiler.stage0.arc0.lexer import Lexer
from compiler.stage0.arc0.parser import Parser
from compiler.stage0.arc0.source import SourceFile
cases = (
    'int main() { var broken = ; return 1; };',
    'int main() { var broken = } ;',
    '} int after() { return 2; };',
    'int main() { var broken =',
    'int main() { if (true) { var broken = } ; return 4; };',
)
for repetition in range(64):
    for index, text in enumerate(cases):
        diagnostics = DiagnosticBag()
        parser = Parser(Lexer(SourceFile(f'Bounded{repetition}_{index}.Arc', text), diagnostics).tokenize(), diagnostics)
        parser.parse()
print('recovery corpus terminated')
"""
        result = subprocess.run(
            [sys.executable, "-c", script],
            cwd=ROOT,
            text=True,
            capture_output=True,
            timeout=8,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("recovery corpus terminated", result.stdout)

    def test_block_recovery_has_progress_guard_even_if_synchronizer_does_not_advance(self):
        script = r"""
from compiler.stage0.arc0.diagnostics import DiagnosticBag
from compiler.stage0.arc0.lexer import Lexer
from compiler.stage0.arc0.parser import Parser
from compiler.stage0.arc0.source import SourceFile
Parser.synchronize = lambda self, boundaries: None
source = SourceFile('NoopSynchronizer.Arc', 'int main() { var broken = ; return 1; };')
diagnostics = DiagnosticBag()
program = Parser(Lexer(source, diagnostics).tokenize(), diagnostics).parse()
assert diagnostics.has_errors
assert [item.name for item in program.declarations] == ['main']
assert len(program.declarations[0].body.statements) == 1
print('block progress guard advanced')
"""
        result = subprocess.run(
            [sys.executable, "-c", script],
            cwd=ROOT,
            text=True,
            capture_output=True,
            timeout=5,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("block progress guard advanced", result.stdout)


if __name__ == "__main__":
    unittest.main()
