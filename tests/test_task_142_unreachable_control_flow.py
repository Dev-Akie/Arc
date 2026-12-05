# SPDX-License-Identifier: Apache-2.0

"""Acceptance tests for Global Task 142 unreachable and control-flow diagnostics."""

from __future__ import annotations

import json
import unittest
from pathlib import Path

from compiler.stage0.arc0.diagnostics import DiagnosticCategory, DiagnosticSeverity
from compiler.stage0.arc0.pipeline import compile_source, run_source


ROOT = Path(__file__).resolve().parents[1]
TASK_DEFINITION = "Implement unreachable-code warnings and invalid control-flow errors."
RECORD = ROOT / "docs" / "task-142-unreachable-control-flow.md"
MANIFEST = ROOT / "docs" / "task-142-unreachable-control-flow.json"
POLICY = ROOT / "spec" / "unreachable-code-policy.md"


def diagnostics_with_code(result, code: str):
    return [item for item in result.diagnostics.items if item.code == code]


class Task142UnreachableControlFlowTests(unittest.TestCase):
    def test_authoritative_definition_and_evidence_are_recorded(self):
        roadmap = (ROOT / "Arc.md").read_text(encoding="utf-8")
        self.assertIn(f"142. {TASK_DEFINITION}", roadmap)
        self.assertTrue(RECORD.is_file(), f"missing Task142 record: {RECORD}")
        self.assertTrue(MANIFEST.is_file(), f"missing Task142 manifest: {MANIFEST}")
        self.assertTrue(POLICY.is_file(), f"missing Task142 policy: {POLICY}")
        record = RECORD.read_text(encoding="utf-8")
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        self.assertIn(TASK_DEFINITION, record)
        self.assertEqual(manifest["schema"], "arc-task-142-unreachable-control-flow-v1")
        self.assertEqual(manifest["task"], 142)
        self.assertEqual(manifest["definition"], TASK_DEFINITION)
        self.assertIn(manifest["status"], {"implemented_not_verified", "verified"})
        self.assertEqual(manifest["tests"]["focused_count"], 8)
        policy = POLICY.read_text(encoding="utf-8").lower()
        self.assertIn("arc360", policy)
        self.assertIn("arc316", policy)
        self.assertIn("does not make `compileresult.ok` false", policy)

    def test_statement_after_return_warns_but_does_not_reject_the_program(self):
        source = 'public int main() { return 4; print("unreachable"); };'
        result, execution, failure = run_source(source, "Task142AfterReturn.Arc")
        warnings = diagnostics_with_code(result, "ARC360")
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertEqual(len(warnings), 1)
        self.assertEqual(warnings[0].severity, DiagnosticSeverity.WARNING)
        self.assertEqual(warnings[0].category, DiagnosticCategory.SEMANTIC)
        self.assertIsNotNone(warnings[0].span)
        self.assertIn("unreachable", warnings[0].message.lower())
        self.assertIsNone(failure)
        self.assertEqual(execution.exit_code, 4)
        self.assertEqual(execution.output, "")

    def test_following_complete_if_else_is_unreachable(self):
        source = (
            'int choose(bool ready) { if (ready) { return 1; } else { return 2; }; '
            'print("dead"); return 3; };'
            "public int main() { return choose(true) - 1; };"
        )
        result = compile_source(source, "Task142CompleteBranches.Arc")
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        warnings = diagnostics_with_code(result, "ARC360")
        self.assertEqual(len(warnings), 2)
        self.assertTrue(all(item.severity == DiagnosticSeverity.WARNING for item in warnings))

    def test_partial_conditional_does_not_make_a_following_return_unreachable(self):
        source = (
            "int choose(bool ready) { if (ready) { return 1; }; return 2; };"
            "public int main() { return choose(false) - 2; };"
        )
        result = compile_source(source, "Task142PartialBranch.Arc")
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertEqual(diagnostics_with_code(result, "ARC360"), [])

    def test_unreachable_invalid_transfer_still_reports_its_error(self):
        source = "public int main() { return 0; break; };"
        result = compile_source(source, "Task142UnreachableError.Arc")
        warnings = diagnostics_with_code(result, "ARC360")
        errors = diagnostics_with_code(result, "ARC316")
        self.assertFalse(result.ok)
        self.assertEqual(len(warnings), 1)
        self.assertEqual(warnings[0].severity, DiagnosticSeverity.WARNING)
        self.assertEqual(len(errors), 1)
        self.assertEqual(errors[0].severity, DiagnosticSeverity.ERROR)

    def test_statement_after_break_or_continue_warns_inside_loop(self):
        source = (
            "public int main() { var value = 0; "
            "repeat index from 1 to 2 { break; value += index; }; "
            "while (true) { continue; value += 1; }; };"
        )
        result = compile_source(source, "Task142LoopTransfer.Arc")
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        warnings = diagnostics_with_code(result, "ARC360")
        self.assertEqual(len(warnings), 2)
        self.assertTrue(all(item.severity == DiagnosticSeverity.WARNING for item in warnings))

    def test_statement_after_non_exiting_literal_true_loop_warns(self):
        source = "public int main() { while (true) { }; return 0; };"
        result = compile_source(source, "Task142InfiniteLoop.Arc")
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        warnings = diagnostics_with_code(result, "ARC360")
        self.assertEqual(len(warnings), 1)
        self.assertEqual(warnings[0].severity, DiagnosticSeverity.WARNING)

    def test_break_and_continue_outside_loop_remain_errors(self):
        cases = (
            "public int main() { break; return 0; };",
            "public int main() { continue; return 0; };",
            "public int main() { switch (1) { option 1 { break; } }; return 0; };",
        )
        for source in cases:
            with self.subTest(source=source):
                result = compile_source(source, "Task142InvalidTransfer.Arc")
                errors = diagnostics_with_code(result, "ARC316")
                self.assertFalse(result.ok)
                self.assertEqual(len(errors), 1)
                self.assertEqual(errors[0].severity, DiagnosticSeverity.ERROR)
                self.assertEqual(errors[0].category, DiagnosticCategory.SEMANTIC)
                self.assertEqual(diagnostics_with_code(result, "ARC360"), [])


if __name__ == "__main__":
    unittest.main()
