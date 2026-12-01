# SPDX-License-Identifier: Apache-2.0

"""Focused verification for Global Task 66 runtime semantics."""

from __future__ import annotations

import io
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from compiler.stage0.arc0.pipeline import run_source


ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / "docs" / "task-066-runtime-semantics.md"
SPEC = ROOT / "spec" / "runtime-semantics.md"
REQUIRED_DEFINITION = (
    "Write `spec/runtime-semantics.md` with startup, output, exit status, "
    "and runtime failure behavior."
)


class Task66RuntimeSemanticsTests(unittest.TestCase):
    def run_cli(self, *arguments: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, "-m", "compiler.stage0.arc0", *arguments],
            cwd=ROOT,
            text=True,
            capture_output=True,
            check=False,
        )

    def test_authoritative_record_and_spec_cover_task66(self):
        self.assertTrue(RECORD.is_file())
        self.assertTrue(SPEC.is_file())
        for path in (RECORD, SPEC):
            text = " ".join(path.read_text(encoding="utf-8").lower().split())
            self.assertIn(REQUIRED_DEFINITION.lower(), text)
            for topic in (
                "startup",
                "output",
                "exit status",
                "runtime failure",
                "reference evaluator",
                "not native compilation",
            ):
                self.assertIn(topic, text)

        record = " ".join(RECORD.read_text(encoding="utf-8").lower().split())
        for evidence in (
            "evaluationresult.exit_code",
            "runtimefailure",
            "arc423",
            "stdout",
            "stderr",
            "python remains only the temporary stage 0 bootstrap",
        ):
            self.assertIn(evidence, record)

    def test_startup_runs_main_once_and_preserves_output_and_exit_status(self):
        stream = io.StringIO()
        result, execution, failure = run_source(
            'public int main() { print("started"); return 17; };',
            "Task066Success.Arc",
            output=stream,
        )

        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertIsNotNone(execution)
        self.assertEqual(execution.output, "started\n")
        self.assertEqual(stream.getvalue(), "started\n")
        self.assertEqual(execution.exit_code, 17)

    def test_runtime_failure_is_structured_and_keeps_prior_output(self):
        stream = io.StringIO()
        result, execution, failure = run_source(
            'public int main() { print("before"); return 1 / 0; };',
            "Task066Runtime.Arc",
            output=stream,
        )

        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertIsNone(execution)
        self.assertIsNotNone(failure)
        self.assertEqual(failure.code, "ARC423")
        self.assertEqual(failure.span.source.path, "Task066Runtime.Arc")
        self.assertEqual(stream.getvalue(), "before\n")

    def test_cli_maps_runtime_failure_to_nonzero_status_and_stderr(self):
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / "Task066CliRuntime.Arc"
            path.write_text('public int main() { print("before"); return 1 / 0; };\n', encoding="utf-8")
            completed = self.run_cli("run", str(path))

        self.assertEqual(completed.returncode, 1)
        self.assertEqual(completed.stdout, "before\n")
        self.assertIn("error ARC423", completed.stderr)


if __name__ == "__main__":
    unittest.main()
