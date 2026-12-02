# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
TASK_DEFINITION = "Add a clean-checkout build test for the Stage 0 executable."


def run(command: list[str], cwd: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(command, cwd=cwd, text=True, capture_output=True, check=False)


class Task86CleanCheckoutTests(unittest.TestCase):
    def test_authority_record_and_boundary_are_explicit(self):
        self.assertIn(f"86. {TASK_DEFINITION}", (ROOT / "Arc.md").read_text(encoding="utf-8"))
        record = ROOT / "docs" / "task-086-clean-checkout-build.md"
        decision = ROOT / "decisions" / "0029-task-086-clean-checkout-build.md"
        self.assertTrue(record.is_file())
        self.assertTrue(decision.is_file())
        record_text = record.read_text(encoding="utf-8")
        decision_text = decision.read_text(encoding="utf-8")
        self.assertIn("Status: verified", record_text)
        self.assertIn(TASK_DEFINITION, record_text)
        self.assertIn(TASK_DEFINITION, decision_text)
        self.assertIn("python -m compiler.stage0.arc0", record_text)
        self.assertIn("native output is not claimed", record_text)
        self.assertIn("reference evaluator remains separate", decision_text)
        workflow = (ROOT / ".github" / "workflows" / "arc-bootstrap.yml").read_text(encoding="utf-8")
        self.assertIn("python scripts/check_clean_checkout_stage0.py --source .", workflow)

    def test_clean_checkout_builds_and_runs_stage0_entry_point(self):
        gate = ROOT / "scripts" / "check_clean_checkout_stage0.py"
        self.assertTrue(gate.is_file())

        with tempfile.TemporaryDirectory(prefix="arc-task86-source-") as temporary:
            source = Path(temporary) / "source"
            shutil.copytree(
                ROOT,
                source,
                ignore=shutil.ignore_patterns(".git", "__pycache__", "*.pyc"),
            )
            self.assertEqual(run(["git", "init", "-b", "main"], source).returncode, 0)
            self.assertEqual(run(["git", "config", "user.name", "Arc Task 86 Test"], source).returncode, 0)
            self.assertEqual(run(["git", "config", "user.email", "task86@example.invalid"], source).returncode, 0)
            self.assertEqual(run(["git", "add", "--all"], source).returncode, 0)
            committed = run(["git", "commit", "-m", "test: create task 86 source checkout"], source)
            self.assertEqual(committed.returncode, 0, committed.stderr)

            result = subprocess.run(
                [sys.executable, str(gate), "--source", str(source)],
                cwd=ROOT,
                text=True,
                capture_output=True,
                check=False,
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            report = json.loads(result.stdout)
            self.assertEqual(report["schema"], "arc-stage0-clean-checkout-build-v1")
            self.assertEqual(report["clone_mode"], "local_git_clone")
            self.assertTrue(report["clean_checkout"])
            self.assertTrue(report["build_check_passed"])
            self.assertTrue(report["manifest_match"])
            self.assertTrue(report["stage0_executable_passed"])
            self.assertTrue(report["sample_check_passed"])
            self.assertTrue(report["clean_tree_after_checks"])
            self.assertEqual(report["hidden_local_files"], [])
            self.assertEqual(report["manifest"]["native_output"], False)
            self.assertEqual(report["manifest"]["entry_point"], "python -m compiler.stage0.arc0")


if __name__ == "__main__":
    unittest.main()
