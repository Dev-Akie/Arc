# SPDX-License-Identifier: Apache-2.0

"""Acceptance tests for Global Task 145 switch semantic validation."""

from __future__ import annotations

import json
import os
import unittest
from pathlib import Path

from compiler.stage0.arc0.pipeline import compile_source, run_source


ROOT = Path(__file__).resolve().parents[1]
TASK_DEFINITION = "Validate switch options, duplicates, default count, and option value compatibility."
RECORD = ROOT / "docs" / "task-145-switch-validation.md"
MANIFEST = ROOT / "docs" / "task-145-switch-validation.json"


class Task145SwitchValidationTests(unittest.TestCase):
    def test_authoritative_definition_and_evidence_manifest_are_present(self):
        roadmap = (ROOT / "Arc.md").read_text(encoding="utf-8")
        self.assertIn(f"145. {TASK_DEFINITION}", roadmap)
        self.assertTrue(RECORD.is_file(), f"missing Task145 record: {RECORD}")
        self.assertTrue(MANIFEST.is_file(), f"missing Task145 manifest: {MANIFEST}")
        record = RECORD.read_text(encoding="utf-8")
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        self.assertIn(TASK_DEFINITION, record)
        self.assertEqual(manifest["schema"], "arc-task-145-switch-validation-v1")
        self.assertEqual(manifest["task"], 145)
        self.assertEqual(manifest["definition"], TASK_DEFINITION)
        self.assertIn(manifest["status"], {"implemented_not_verified", "verified"})
        self.assertEqual(manifest["tests"]["focused_count"], 10)

    def test_compatible_int_and_string_option_values_are_accepted(self):
        cases = (
            (
                'public int main() { switch (2) { option 1 { return 10; } option 2 { return 20; } }; return 0; };',
                20,
            ),
            (
                'public int main() { switch ("Arc") { option "Arc" { return 42; } default { return 0; } }; return 1; };',
                42,
            ),
        )
        for source, expected in cases:
            with self.subTest(expected=expected):
                result, execution, failure = run_source(source, "Task145CompatibleOption.Arc")
                self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
                self.assertIsNone(failure)
                self.assertEqual(execution.exit_code, expected)
                self.assertNotIn("ARC313", {item.code for item in result.diagnostics.items})

    def test_same_typed_nonconstant_option_expression_remains_valid(self):
        source = (
            'public int main() { var key = "Arc"; switch ("Arc") { '
            "option key { return 7; } }; return 0; };"
        )
        result, execution, failure = run_source(source, "Task145DynamicOption.Arc")
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.exit_code, 7)

    def test_switch_accepts_zero_or_one_default(self):
        sources = (
            ("public int main() { switch (1) { }; return 3; };", 3),
            ("public int main() { switch (1) { default { return 7; } }; return 0; };", 7),
        )
        for source, expected in sources:
            with self.subTest(expected=expected):
                result, execution, failure = run_source(source, "Task145DefaultCountValid.Arc")
                self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
                self.assertIsNone(failure)
                self.assertEqual(execution.exit_code, expected)

    def test_duplicate_literal_patterns_within_and_across_options_report_arc314(self):
        cases = (
            "public int main() { switch (1) { option 1, 1 { } }; return 0; };",
            "public int main() { switch (1) { option 1 { } option 1 { } }; return 0; };",
            'public int main() { switch ("x") { option "x" { } option "x" { } }; return 0; };',
        )
        for source in cases:
            with self.subTest(source=source):
                result = compile_source(source, "Task145DuplicatePattern.Arc")
                self.assertFalse(result.ok)
                self.assertEqual(len([item for item in result.diagnostics.items if item.code == "ARC314"]), 1)

    def test_option_pattern_types_must_match_switch_value_type(self):
        cases = (
            ('public int main() { switch (1) { option "1" { } }; return 0; };', "ARC313"),
            ('public int main() { switch ("1") { option 1 { } }; return 0; };', "ARC313"),
            ("public int main() { switch (true) { option 1 { } }; return 0; };", "ARC313"),
        )
        for source, code in cases:
            with self.subTest(source=source):
                result = compile_source(source, "Task145OptionTypeMismatch.Arc")
                self.assertFalse(result.ok)
                self.assertIn(code, {item.code for item in result.diagnostics.items})

    def test_duplicate_default_is_rejected_with_arc230(self):
        source = "public int main() { switch (1) { default { } default { } }; return 0; };"
        result = compile_source(source, "Task145DuplicateDefault.Arc")
        self.assertFalse(result.ok)
        self.assertIn("ARC230", {item.code for item in result.diagnostics.items})

    def test_option_after_default_is_rejected_with_arc262(self):
        source = "public int main() { switch (1) { default { } option 1 { } }; return 0; };"
        result = compile_source(source, "Task145OptionAfterDefault.Arc")
        self.assertFalse(result.ok)
        self.assertIn("ARC262", {item.code for item in result.diagnostics.items})

    def test_non_boolean_option_guard_is_rejected_with_arc348(self):
        source = "public int main() { switch (1) { option 1 if (2) { } }; return 0; };"
        result = compile_source(source, "Task145NonBooleanGuard.Arc")
        self.assertFalse(result.ok)
        self.assertIn("ARC348", {item.code for item in result.diagnostics.items})

    def test_generated_audit_and_board_match_manifest_status(self):
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        audit = json.loads((ROOT / "docs" / "task-audit-1-770.json").read_text(encoding="utf-8"))
        board = json.loads((ROOT / "docs" / "project-board.json").read_text(encoding="utf-8"))
        audit_task = next(item for item in audit["records"] if item["task"] == 145)
        board_task = next(task for phase in board["phases"] for task in phase["tasks"] if task["id"] == 145)
        self.assertEqual(audit_task["definition"], TASK_DEFINITION)
        self.assertEqual(board_task["definition"], TASK_DEFINITION)
        self.assertEqual(audit_task["status"], board_task["status"])
        if os.environ.get("ARC_AUDIT_GENERATION") != "1":
            self.assertEqual(audit_task["status"], manifest["status"])


if __name__ == "__main__":
    unittest.main()
