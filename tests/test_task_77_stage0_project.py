# SPDX-License-Identifier: Apache-2.0

"""Test-first verification for Global Task 77's Stage 0 project/build script."""

from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
STAGE0 = ROOT / "compiler" / "stage0"
PACKAGE = STAGE0 / "arc0"
BUILD = ROOT / "scripts" / "build_stage0.py"
RECORD = ROOT / "docs" / "task-077-stage0-project.md"
ADR = ROOT / "decisions" / "0020-task-077-stage0-project.md"


class Task77Stage0ProjectTests(unittest.TestCase):
    exact_definition = "Create the `compiler/stage0` project and its build script."

    def test_authority_and_task_artifacts_exist(self):
        arc = (ROOT / "Arc.md").read_text(encoding="utf-8")
        self.assertIn("77. " + self.exact_definition, arc)
        self.assertTrue(RECORD.is_file())
        self.assertTrue(ADR.is_file())
        record = RECORD.read_text(encoding="utf-8")
        self.assertIn("Status: implemented_not_verified", record)
        self.assertIn(self.exact_definition, record)

    def test_stage0_project_layout_and_package_are_present(self):
        self.assertTrue(STAGE0.is_dir())
        self.assertTrue(PACKAGE.is_dir())
        self.assertTrue((STAGE0 / "__init__.py").is_file())
        self.assertTrue((PACKAGE / "__init__.py").is_file())
        self.assertTrue((PACKAGE / "__main__.py").is_file())
        self.assertTrue((STAGE0 / "README.md").is_file())
        for path in PACKAGE.glob("*.py"):
            self.assertIn("SPDX-License-Identifier: Apache-2.0", path.read_text(encoding="utf-8"))

    def test_build_script_has_deterministic_bootstrap_manifest(self):
        self.assertTrue(BUILD.is_file())
        script = BUILD.read_text(encoding="utf-8")
        self.assertIn("arc-stage0-build-manifest-v1", script)
        self.assertIn("native_output", script)
        self.assertIn('ROOT / "compiler" / "stage0" / "arc0"', script)
        first = subprocess.run(
            [sys.executable, "scripts/build_stage0.py", "--check"],
            cwd=ROOT,
            text=True,
            capture_output=True,
            check=False,
        )
        second = subprocess.run(
            [sys.executable, "scripts/build_stage0.py", "--check"],
            cwd=ROOT,
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(first.returncode, 0, first.stderr)
        self.assertEqual(second.returncode, 0, second.stderr)
        self.assertEqual(first.stdout, second.stdout)
        manifest = json.loads(first.stdout)
        self.assertEqual(manifest["schema"], "arc-stage0-build-manifest-v1")
        self.assertEqual(manifest["status"], "bootstrap_compiler")
        self.assertFalse(manifest["native_output"])
        self.assertTrue(manifest["source_files"])

    def test_build_script_requires_explicit_check_and_does_not_claim_native_build(self):
        result = subprocess.run(
            [sys.executable, "scripts/build_stage0.py"],
            cwd=ROOT,
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("native build remains a later roadmap task", result.stderr)

    def test_task_record_preserves_bootstrap_and_self_hosting_boundaries(self):
        record = RECORD.read_text(encoding="utf-8")
        adr = ADR.read_text(encoding="utf-8")
        combined = record + "\n" + adr
        self.assertIn("temporary Python Stage 0", combined)
        self.assertIn("reference evaluator remains separate", combined)
        self.assertIn("native output", combined)
        self.assertIn("Arc self-hosting", combined)


if __name__ == "__main__":
    unittest.main()
