# SPDX-License-Identifier: Apache-2.0

"""Test-first verification for Global Task 82 result/error contracts."""

from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from compiler.stage0.arc0.diagnostics import CompilerError, Diagnostic
from compiler.stage0.arc0.pipeline import CompilerResult, compile_source, run_source


ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / "docs" / "task-082-compiler-results.md"
ADR = ROOT / "decisions" / "0025-task-082-compiler-results.md"
TASK_DEFINITION = "Implement internal compiler result/error types; avoid uncontrolled process termination for ordinary source errors."


class Task82CompilerResultTests(unittest.TestCase):
    def test_authority_and_task_artifacts_exist(self):
        arc = (ROOT / "Arc.md").read_text(encoding="utf-8")
        self.assertIn("82. " + TASK_DEFINITION, arc)
        self.assertTrue(RECORD.is_file())
        self.assertTrue(ADR.is_file())
        record = " ".join(RECORD.read_text(encoding="utf-8").split())
        self.assertIn("Status: implemented_not_verified", record)
        self.assertIn(TASK_DEFINITION, record)

    def test_compile_result_is_a_structured_result_with_typed_errors(self):
        invalid = compile_source("public int main() { return missing; };", "Task082Invalid.Arc")
        self.assertIsInstance(invalid, CompilerResult)
        self.assertFalse(invalid.ok)
        self.assertIsNone(invalid.value)
        self.assertGreaterEqual(len(invalid.errors), 1)
        self.assertTrue(all(isinstance(error, CompilerError) for error in invalid.errors))
        unknown_name_error = next(error for error in invalid.errors if error.code == "ARC324")
        self.assertEqual(unknown_name_error.phase, "semantic")
        self.assertEqual(unknown_name_error.to_dict()["category"], "semantic")

        valid = compile_source("public int main() { return 3; };", "Task082Valid.Arc")
        self.assertTrue(valid.ok)
        self.assertIsNotNone(valid.value)
        self.assertEqual(valid.errors, ())

    def test_result_factories_preserve_success_and_failure_without_exiting(self):
        diagnostic = Diagnostic("ARC324", "error", "unknown name")
        error = CompilerError(diagnostic, "semantic")
        success = CompilerResult.success(7)
        failure = CompilerResult.failure(error)

        self.assertTrue(success.ok)
        self.assertEqual(success.value, 7)
        self.assertEqual(success.errors, ())
        self.assertFalse(failure.ok)
        self.assertIsNone(failure.value)
        self.assertEqual(failure.errors, (error,))

        try:
            run_source("public int main() { return missing; };", "Task082Library.Arc")
        except SystemExit as unexpected:
            self.fail(f"library source errors must not call SystemExit: {unexpected}")

    def test_cli_maps_ordinary_source_errors_to_controlled_status_without_traceback(self):
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / "Task082Cli.Arc"
            path.write_text("public int main() { return missing; };\n", encoding="utf-8")
            result = subprocess.run(
                [sys.executable, "-m", "compiler.stage0.arc0", "check", str(path)],
                cwd=ROOT,
                text=True,
                capture_output=True,
                check=False,
            )

        self.assertEqual(result.returncode, 1)
        self.assertIn("error ARC324", result.stderr)
        self.assertNotIn("Traceback", result.stderr)


if __name__ == "__main__":
    unittest.main()
