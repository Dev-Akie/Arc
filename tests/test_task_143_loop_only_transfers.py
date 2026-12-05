# SPDX-License-Identifier: Apache-2.0

"""Acceptance tests for Global Task 143 loop-only control transfers."""

from __future__ import annotations

import json
import unittest
from pathlib import Path

from compiler.stage0.arc0.diagnostics import DiagnosticCategory, DiagnosticSeverity
from compiler.stage0.arc0.pipeline import compile_source, run_source


ROOT = Path(__file__).resolve().parents[1]
TASK_DEFINITION = "Validate `break` and `continue` only inside loop contexts; reject them when used merely to terminate a switch or switch option."
RECORD = ROOT / "docs" / "task-143-loop-only-transfers.md"
MANIFEST = ROOT / "docs" / "task-143-loop-only-transfers.json"


def diagnostics_with_code(result, code: str):
    return [item for item in result.diagnostics.items if item.code == code]


class Task143LoopOnlyTransferTests(unittest.TestCase):
    def test_authoritative_definition_and_evidence_are_recorded(self):
        roadmap = (ROOT / "Arc.md").read_text(encoding="utf-8")
        self.assertIn(f"143. {TASK_DEFINITION}", roadmap)
        self.assertTrue(RECORD.is_file(), f"missing Task143 record: {RECORD}")
        self.assertTrue(MANIFEST.is_file(), f"missing Task143 manifest: {MANIFEST}")
        record = RECORD.read_text(encoding="utf-8")
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        self.assertIn(TASK_DEFINITION, record)
        self.assertEqual(manifest["schema"], "arc-task-143-loop-only-transfers-v1")
        self.assertEqual(manifest["task"], 143)
        self.assertEqual(manifest["definition"], TASK_DEFINITION)
        self.assertIn(manifest["status"], {"implemented_not_verified", "verified"})
        self.assertEqual(manifest["tests"]["focused_count"], 8)

    def test_break_and_continue_outside_every_loop_report_arc316(self):
        for transfer in ("break", "continue"):
            with self.subTest(transfer=transfer):
                result = compile_source(
                    f"public int main() {{ {transfer}; return 0; }};",
                    f"Task143OutsideLoop{transfer}.Arc",
                )
                errors = diagnostics_with_code(result, "ARC316")
                self.assertFalse(result.ok)
                self.assertEqual(len(errors), 1)
                self.assertEqual(errors[0].severity, DiagnosticSeverity.ERROR)
                self.assertEqual(errors[0].category, DiagnosticCategory.SEMANTIC)

    def test_switch_break_without_an_enclosing_loop_is_rejected(self):
        result = compile_source(
            "public int main() { switch (1) { option 1 { break; } }; return 0; };",
            "Task143SwitchBreakNoLoop.Arc",
        )
        self.assertFalse(result.ok)
        self.assertEqual(len(diagnostics_with_code(result, "ARC316")), 1)

    def test_switch_continue_without_an_enclosing_loop_is_rejected(self):
        result = compile_source(
            "public int main() { switch (1) { option 1 { continue; } }; return 0; };",
            "Task143SwitchContinueNoLoop.Arc",
        )
        self.assertFalse(result.ok)
        self.assertEqual(len(diagnostics_with_code(result, "ARC316")), 1)

    def test_break_inside_loop_is_valid_and_exits_that_loop(self):
        source = "public int main() { var value = 0; while (true) { value = 7; break; }; return value; };"
        result, execution, failure = run_source(source, "Task143LoopBreak.Arc")
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertEqual(diagnostics_with_code(result, "ARC316"), [])
        self.assertIsNone(failure)
        self.assertEqual(execution.exit_code, 7)

    def test_continue_inside_loop_reaches_the_next_iteration(self):
        source = (
            "public int main() { var total = 0; "
            "repeat i from 0 to 4 { if (i == 2) { continue; }; total += i; }; "
            "return total; };"
        )
        result, execution, failure = run_source(source, "Task143LoopContinue.Arc")
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertEqual(diagnostics_with_code(result, "ARC316"), [])
        self.assertIsNone(failure)
        self.assertEqual(execution.exit_code, 8)

    def test_nested_loop_transfer_targets_the_nearest_loop(self):
        source = (
            "public int main() { var iterations = 0; var result = 0; "
            "while (iterations < 2) { iterations += 1; "
            "repeat i from 0 to 3 { if (i == 1) { break; }; result += 1; }; "
            "result += 10; }; return result; };"
        )
        result, execution, failure = run_source(source, "Task143NearestLoop.Arc")
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertEqual(diagnostics_with_code(result, "ARC316"), [])
        self.assertIsNone(failure)
        self.assertEqual(execution.exit_code, 22)

    def test_switch_nested_in_loop_does_not_capture_loop_transfers(self):
        source = (
            "public int main() { var value = 0; while (value < 3) { value += 1; "
            "switch (value) { option 1 { continue; } option 2 { break; } "
            "default { value += 1; } }; value += 100; }; return value; };"
        )
        result, execution, failure = run_source(source, "Task143SwitchInsideLoop.Arc")
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertEqual(diagnostics_with_code(result, "ARC316"), [])
        self.assertIsNone(failure)
        self.assertEqual(execution.exit_code, 2)


if __name__ == "__main__":
    unittest.main()
