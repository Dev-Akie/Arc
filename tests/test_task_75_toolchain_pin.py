# SPDX-License-Identifier: Apache-2.0

"""Test-first verification for Global Task 75's Stage 0 toolchain procedure."""

from __future__ import annotations

import json
import re
import subprocess
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / "docs" / "task-075-stage0-toolchain.md"
ADR = ROOT / "decisions" / "0018-task-075-stage0-toolchain.md"
LOCK = ROOT / "docs" / "toolchain-lock.json"


class Task75ToolchainPinTests(unittest.TestCase):
    exact_definition = "Pin the Stage 0 toolchain version and record its exact installation/build procedure."

    def test_authoritative_definition_and_task_artifacts_exist(self):
        arc = (ROOT / "Arc.md").read_text(encoding="utf-8")
        self.assertIn("75. " + self.exact_definition, arc)
        self.assertTrue(RECORD.is_file())
        self.assertTrue(ADR.is_file())
        record = RECORD.read_text(encoding="utf-8")
        self.assertIn("Status: implemented_not_verified", record)
        self.assertIn(self.exact_definition, record)

    def test_installation_procedure_is_pinned_to_actual_winget_metadata(self):
        record = RECORD.read_text(encoding="utf-8")
        self.assertIn("Python.Python.3.13", record)
        self.assertIn("3.13.17", record)
        self.assertIn("5da012101ba2e17113a9a1cd901e9ce1441086f2b7ecb5de06ec94163899a190", record)
        self.assertIn("winget install --id Python.Python.3.13", record)
        self.assertIn("C:\\Users\\Administrator\\AppData\\Local\\Programs\\Python\\Python313\\python.exe", record)
        self.assertRegex(record, r"Installer SHA-256: [0-9a-f]{64}")

    def test_build_and_verification_procedure_is_exact(self):
        record = RECORD.read_text(encoding="utf-8")
        for command in (
            "python scripts/validate_toolchain_lock.py",
            "python scripts/build_stage0.py --check",
            "python -m compileall -q compiler",
            "python -m unittest discover -s tests -q",
        ):
            self.assertIn(command, record)
        self.assertIn("native_output=false", record)
        self.assertIn("native status `blocked`", record)

    def test_lock_matches_the_task_75_stage0_pin(self):
        data = json.loads(LOCK.read_text(encoding="utf-8"))
        bootstrap = data["bootstrap"]
        self.assertEqual(bootstrap["language"], "Python")
        self.assertEqual(bootstrap["version"], "3.13.17")
        self.assertEqual(bootstrap["executable_path"], "C:\\Users\\Administrator\\AppData\\Local\\Programs\\Python\\Python313\\python.exe")
        self.assertTrue(bootstrap["standard_library_only"])
        self.assertEqual(bootstrap["test_runner"], "python -m unittest discover -s tests -v")
        self.assertEqual(data["policy"], "Python is temporary Stage 0 only; no high-level-language transpilation is permitted.")

    def test_recorded_checks_pass_without_claiming_native_output(self):
        build = subprocess.run(
            [sys.executable, "scripts/build_stage0.py", "--check"],
            cwd=ROOT,
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(build.returncode, 0, build.stdout + build.stderr)
        self.assertIn('"native_output": false', build.stdout)
        validate = subprocess.run(
            [sys.executable, "scripts/validate_toolchain_lock.py"],
            cwd=ROOT,
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(validate.returncode, 0, validate.stdout + validate.stderr)
        self.assertIn('"lock_valid": true', validate.stdout)
        self.assertIn('"status": "blocked"', validate.stdout)


if __name__ == "__main__":
    unittest.main()
