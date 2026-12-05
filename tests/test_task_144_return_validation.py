# SPDX-License-Identifier: Apache-2.0

"""Acceptance tests for Global Task 144 function return validation."""

from __future__ import annotations

import json
import os
import unittest
from pathlib import Path

from compiler.stage0.arc0.ast import ReturnStmt
from compiler.stage0.arc0.pipeline import compile_source, run_source
from compiler.stage0.arc0.semantics import Checker


ROOT = Path(__file__).resolve().parents[1]
TASK_DEFINITION = "Validate `return` only inside function bodies and match the declared return type."
RECORD = ROOT / "docs" / "task-144-return-validation.md"
MANIFEST = ROOT / "docs" / "task-144-return-validation.json"


class Task144ReturnValidationTests(unittest.TestCase):
    def test_authoritative_definition_and_evidence_manifest_are_present(self):
        roadmap = (ROOT / "Arc.md").read_text(encoding="utf-8")
        self.assertIn(f"144. {TASK_DEFINITION}", roadmap)
        self.assertTrue(RECORD.is_file(), f"missing Task144 record: {RECORD}")
        self.assertTrue(MANIFEST.is_file(), f"missing Task144 manifest: {MANIFEST}")
        record = RECORD.read_text(encoding="utf-8")
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        self.assertIn(TASK_DEFINITION, record)
        self.assertEqual(manifest["schema"], "arc-task-144-return-validation-v1")
        self.assertEqual(manifest["task"], 144)
        self.assertEqual(manifest["definition"], TASK_DEFINITION)
        self.assertIn(manifest["status"], {"implemented_not_verified", "verified"})
        self.assertEqual(manifest["tests"]["focused_count"], 9)

    def test_checker_rejects_return_when_no_function_is_active(self):
        checker = Checker()
        checker.check_statement(ReturnStmt(None, None), checker.global_scope)
        codes = [item.code for item in checker.diagnostics.items]
        self.assertEqual(codes, ["ARC309"])

    def test_source_level_return_outside_a_function_is_rejected(self):
        result = compile_source("return 1;", "Task144ModuleReturn.Arc")
        self.assertFalse(result.ok)
        self.assertIn("ARC252", {item.code for item in result.diagnostics.items})

    def test_matching_integer_return_executes_with_declared_type(self):
        source = "public int answer() { return 42; }; public int main() { return answer(); };"
        result, execution, failure = run_source(source, "Task144IntReturn.Arc")
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.exit_code, 42)

    def test_matching_string_return_is_accepted(self):
        source = 'public string label() { return "Arc"; }; public int main() { print(label()); return 0; };'
        result, execution, failure = run_source(source, "Task144StringReturn.Arc")
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.output, "Arc\n")
        self.assertEqual(execution.exit_code, 0)

    def test_void_function_accepts_bare_return(self):
        source = "public void finish() { return; }; public int main() { finish(); return 0; };"
        result, execution, failure = run_source(source, "Task144VoidReturn.Arc")
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.exit_code, 0)

    def test_return_type_errors_use_the_stable_diagnostics(self):
        cases = (
            ("public int value() { return; }; public int main() { return 0; };", "ARC310"),
            ("public void value() { return 1; }; public int main() { return 0; };", "ARC311"),
            ('public int value() { return "wrong"; }; public int main() { return 0; };', "ARC312"),
        )
        for source, code in cases:
            with self.subTest(code=code):
                result = compile_source(source, f"Task144{code}.Arc")
                self.assertFalse(result.ok)
                self.assertEqual([item.code for item in result.diagnostics.items if item.code.startswith("ARC31")], [code])

    def test_nested_returns_use_the_enclosing_function_signature(self):
        source = (
            "public int choose(bool ready) { if (ready) { return 11; } "
            "else { return 22; }; }; public int main() { return choose(false); };"
        )
        result, execution, failure = run_source(source, "Task144NestedReturn.Arc")
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.exit_code, 22)

    def test_generated_audit_and_board_match_manifest_status(self):
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        audit = json.loads((ROOT / "docs" / "task-audit-1-770.json").read_text(encoding="utf-8"))
        board = json.loads((ROOT / "docs" / "project-board.json").read_text(encoding="utf-8"))
        audit_task = next(item for item in audit["records"] if item["task"] == 144)
        board_task = next(task for phase in board["phases"] for task in phase["tasks"] if task["id"] == 144)
        self.assertEqual(audit_task["definition"], TASK_DEFINITION)
        self.assertEqual(board_task["definition"], TASK_DEFINITION)
        self.assertEqual(audit_task["status"], board_task["status"])
        if os.environ.get("ARC_AUDIT_GENERATION") != "1":
            self.assertEqual(audit_task["status"], manifest["status"])


if __name__ == "__main__":
    unittest.main()
