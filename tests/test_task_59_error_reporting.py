# SPDX-License-Identifier: Apache-2.0

"""Focused verification for Global Task 59 error/reporting conventions."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from compiler.stage0.arc0.pipeline import run_source


ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / "docs" / "task-059-error-reporting-policy.md"
SPEC = ROOT / "spec" / "runtime-semantics.md"


class Task59ErrorReportingTests(unittest.TestCase):
    def run_cli(self, *arguments: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, "-m", "compiler.stage0.arc0", *arguments],
            cwd=ROOT,
            text=True,
            capture_output=True,
            check=False,
        )

    def test_authoritative_record_and_spec_freeze_the_exact_policy(self):
        required_definition = "freeze compile-time errors versus runtime errors and their exit/reporting conventions."
        for path in (RECORD, SPEC):
            self.assertTrue(path.is_file())
            text = " ".join(path.read_text(encoding="utf-8").lower().split())
            self.assertIn(required_definition, text)
        record = " ".join(RECORD.read_text(encoding="utf-8").lower().split())
        for topic in (
            "compile-time",
            "runtime",
            "exit code",
            "stderr",
            "stdout",
            "json",
            "run_source",
            "not native compilation",
        ):
            self.assertIn(topic, record)

    def test_pipeline_separates_compile_diagnostics_from_runtime_failures(self):
        compile_result, compile_execution, compile_failure = run_source(
            "public int main() { return missing; };",
            "Task059Compile.Arc",
        )
        self.assertFalse(compile_result.ok)
        self.assertIsNone(compile_execution)
        self.assertIsNone(compile_failure)
        self.assertIn("ARC324", {item.code for item in compile_result.diagnostics.items})

        runtime_result, runtime_execution, runtime_failure = run_source(
            "public int main() { return 1 / 0; };",
            "Task059Runtime.Arc",
        )
        self.assertTrue(runtime_result.ok)
        self.assertIsNone(runtime_execution)
        self.assertIsNotNone(runtime_failure)
        self.assertEqual(runtime_failure.code, "ARC423")
        self.assertEqual(runtime_failure.span.source.path, "Task059Runtime.Arc")

    def test_compile_time_text_and_json_reporting_use_exit_one(self):
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / "CompileError.Arc"
            path.write_text("public int main() { return missing; };\n", encoding="utf-8")

            text_result = self.run_cli("run", str(path))
            json_result = self.run_cli("--json", "run", str(path))

        self.assertEqual(text_result.returncode, 1)
        self.assertEqual(text_result.stdout, "")
        self.assertIn("error ARC324", text_result.stderr)
        self.assertEqual(json_result.returncode, 1)
        self.assertEqual(json_result.stderr, "")
        diagnostics = json.loads(json_result.stdout)
        self.assertEqual(diagnostics[0]["code"], "ARC324")
        self.assertEqual(diagnostics[0]["severity"], "error")
        self.assertEqual(diagnostics[0]["file"], str(path))
        self.assertIn("range", diagnostics[0])

    def test_runtime_text_and_json_reporting_use_exit_one_and_keep_output_separate(self):
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / "RuntimeError.Arc"
            path.write_text('public int main() { print("before"); return 1 / 0; };\n', encoding="utf-8")

            text_result = self.run_cli("run", str(path))
            json_result = self.run_cli("--json", "run", str(path))

        self.assertEqual(text_result.returncode, 1)
        self.assertEqual(text_result.stdout, "before\n")
        self.assertIn("error ARC423", text_result.stderr)
        self.assertEqual(json_result.returncode, 1)
        self.assertEqual(json_result.stdout, "before\n")
        runtime_diagnostics = json.loads(json_result.stderr)
        self.assertEqual(runtime_diagnostics[0]["code"], "ARC423")
        self.assertEqual(runtime_diagnostics[0]["severity"], "error")
        self.assertEqual(runtime_diagnostics[0]["file"], str(path))
        self.assertIn("range", runtime_diagnostics[0])

    def test_source_loading_failures_use_invocation_exit_two(self):
        missing = str(Path(tempfile.gettempdir()) / "arc-task-059-missing-source.Arc")
        text_result = self.run_cli("check", missing)
        json_result = self.run_cli("--json", "check", missing)

        self.assertEqual(text_result.returncode, 2)
        self.assertEqual(text_result.stdout, "")
        self.assertIn("error ARC002", text_result.stderr)
        self.assertEqual(json_result.returncode, 2)
        self.assertEqual(json_result.stderr, "")
        diagnostics = json.loads(json_result.stdout)
        self.assertEqual(diagnostics[0]["code"], "ARC002")

    def test_successful_run_propagates_main_exit_code_and_check_is_zero(self):
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / "Success.Arc"
            path.write_text("public int main() { return 7; };\n", encoding="utf-8")

            run_result = self.run_cli("run", str(path))
            check_result = self.run_cli("check", str(path))

        self.assertEqual(run_result.returncode, 7)
        self.assertEqual(run_result.stdout, "")
        self.assertEqual(run_result.stderr, "")
        self.assertEqual(check_result.returncode, 0)
        self.assertIn("ok", check_result.stdout)
        self.assertEqual(check_result.stderr, "")


if __name__ == "__main__":
    unittest.main()
