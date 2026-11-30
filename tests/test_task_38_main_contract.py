# SPDX-License-Identifier: Apache-2.0
"""Focused verification for Global Task 38's main/exit contract."""

from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from compiler.stage0.arc0.pipeline import compile_source, run_source


ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / "docs" / "task-038-main-entry-and-exit-contract.md"
RUNTIME_SPEC = ROOT / "spec" / "runtime-semantics.md"


class Task38MainContractTests(unittest.TestCase):
    def test_authoritative_record_freezes_signature_and_exit_contract(self):
        self.assertTrue(RECORD.is_file())
        text = RECORD.read_text(encoding="utf-8").lower()
        for required in (
            "freeze the exact `main` entry-point signature",
            "public int main()",
            "no parameters",
            "process exit code",
            "reference evaluator",
            "not native compilation",
        ):
            self.assertIn(required, text)

        runtime = RUNTIME_SPEC.read_text(encoding="utf-8").lower()
        self.assertIn("public int main()", runtime)
        self.assertIn("result becomes the process exit code", runtime)

    def test_exact_main_signature_is_accepted_and_invalid_variants_are_rejected(self):
        valid = compile_source("public int main() { return 17; };", "ValidMain.Arc")
        self.assertTrue(valid.ok, [item.message for item in valid.diagnostics.items])

        cases = {
            "private": "int main() { return 0; };",
            "parameters": "public int main(int code) { return code; };",
            "return_type": 'public string main() { return "bad"; };',
        }
        expected = {"private": "ARC304", "parameters": "ARC305", "return_type": "ARC306"}
        for name, source in cases.items():
            with self.subTest(name=name):
                result = compile_source(source, f"{name}.Arc")
                self.assertFalse(result.ok)
                self.assertIn(expected[name], {item.code for item in result.diagnostics.items})

    def test_reference_evaluator_returns_main_integer_as_exit_code(self):
        result, execution, failure = run_source("public int main() { return 17; };", "Exit17.Arc")
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertIsNotNone(execution)
        self.assertEqual(execution.exit_code, 17)

    def test_cli_run_propagates_the_reference_exit_code(self):
        with tempfile.TemporaryDirectory() as temporary:
            source_path = Path(temporary) / "Exit19.Arc"
            source_path.write_text("public int main() { return 19; };", encoding="utf-8")
            completed = subprocess.run(
                [sys.executable, "-m", "compiler.stage0.arc0", "run", str(source_path)],
                cwd=ROOT,
                text=True,
                capture_output=True,
                check=False,
            )
        self.assertEqual(completed.returncode, 19, completed.stderr)


if __name__ == "__main__":
    unittest.main()
