# SPDX-License-Identifier: Apache-2.0

"""Test-first verification for Global Task 76's Stage 0 boundary."""

from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / "docs" / "task-076-stage0-arc-boundary.md"
ADR = ROOT / "decisions" / "0019-task-076-stage0-arc-boundary.md"
REGISTER = ROOT / "docs" / "bootstrap-dependency-register.json"


class Task76Stage0BoundaryTests(unittest.TestCase):
    exact_definition = (
        "Define the boundary between Stage 0 and Arc: Stage 0 may implement the compiler, "
        "but must not transpile Arc source into another high-level language."
    )

    def test_authority_and_task_artifacts_exist(self):
        arc = (ROOT / "Arc.md").read_text(encoding="utf-8")
        self.assertIn("76. " + self.exact_definition, arc)
        self.assertTrue(RECORD.is_file())
        self.assertTrue(ADR.is_file())
        record = RECORD.read_text(encoding="utf-8")
        self.assertIn("Status: implemented_not_verified", record)
        self.assertIn(self.exact_definition, record)

    def test_boundary_allows_bootstrap_compiler_but_prohibits_transpilation(self):
        record = RECORD.read_text(encoding="utf-8")
        adr = ADR.read_text(encoding="utf-8")
        for text in (record, adr):
            self.assertIn("Stage 0 may implement the compiler", text)
            self.assertIn("must not transpile Arc source into another high-level language", text)
            self.assertIn("Python is temporary Stage 0 only", text)
            self.assertIn("Arc-written compiler", text)

    def test_registered_components_preserve_the_boundary(self):
        data = json.loads(REGISTER.read_text(encoding="utf-8"))
        self.assertIn("high-level translation target", data["scope_rule"])
        prohibited = " ".join(data["prohibited_permanent_roles"])
        self.assertIn("Python implementation of Arc language semantics", prohibited)
        self.assertIn("Arc-to-Python source translation", prohibited)
        evaluator = next(item for item in data["components"] if item["id"] == "stage0.reference_evaluator")
        self.assertIn("not the compiler", evaluator["boundary"])
        self.assertIn("transpilation target", evaluator["boundary"])

    def test_stage0_manifest_is_not_native_or_a_translation_result(self):
        result = subprocess.run(
            [sys.executable, "scripts/build_stage0.py", "--check"],
            cwd=ROOT,
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        manifest = json.loads(result.stdout)
        self.assertEqual(manifest["status"], "bootstrap_compiler")
        self.assertFalse(manifest["native_output"])
        self.assertEqual(manifest["entry_point"], "python -m compiler.stage0.arc0")

    def test_reference_evaluator_and_self_hosting_boundaries_are_explicit(self):
        record = RECORD.read_text(encoding="utf-8")
        adr = ADR.read_text(encoding="utf-8")
        combined = record + "\n" + adr
        self.assertIn("reference evaluator remains a separate semantic oracle", combined)
        self.assertIn("not native compilation", combined)
        self.assertIn("self-hosting", combined)
        self.assertIn("native output remains unavailable", combined)


if __name__ == "__main__":
    unittest.main()
