# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / "docs" / "task-017-host-and-target-selection.md"
TARGET_CONFIG = ROOT / "docs" / "target-config.json"


class Task17HostTargetSelectionTests(unittest.TestCase):
    def setUp(self) -> None:
        self.record = RECORD.read_text(encoding="utf-8")
        self.target = json.loads(TARGET_CONFIG.read_text(encoding="utf-8"))

    def test_record_preserves_exact_definition_and_evidence_references(self):
        self.assertIn(
            "Choose and document the first host environment and first target. "
            "Keep the first target to x86-64 Linux unless a documented constraint "
            "requires another choice.",
            self.record,
        )
        for reference in (
            "Arc.md:7943",
            "decisions/0002-first-target.md",
            "decisions/0009-bootstrap-selection-and-backend.md",
            "decisions/0010-initial-subset-target-and-stage-plan.md",
            "docs/target-config.json",
            "tests/test_toolchain_config.py",
        ):
            with self.subTest(reference=reference):
                self.assertIn(reference, self.record)

        for relative_path in (
            "Arc.md",
            "decisions/0002-first-target.md",
            "decisions/0009-bootstrap-selection-and-backend.md",
            "decisions/0010-initial-subset-target-and-stage-plan.md",
            "docs/target-config.json",
            "tests/test_toolchain_config.py",
        ):
            with self.subTest(relative_path=relative_path):
                self.assertTrue((ROOT / relative_path).is_file())

    def test_record_and_config_separate_bootstrap_host_from_first_native_target(self):
        self.assertIn("Bootstrap host: Windows x86-64", self.record)
        self.assertIn("First native target: x86-64 Linux", self.record)
        self.assertEqual(self.target["host"], {
            "os": "windows",
            "architecture": "x86_64",
            "role": "bootstrap_development_host",
        })
        self.assertEqual(self.target["first_native_target"]["architecture"], "x86_64")
        self.assertEqual(self.target["first_native_target"]["os"], "linux")
        self.assertEqual(self.target["first_native_target"]["object_format"], "ELF")
        self.assertEqual(self.target["first_native_target"]["abi"], "System V AMD64")

    def test_record_discloses_constraint_and_rejects_native_availability_claim(self):
        self.assertIn("native target availability: false", self.record)
        self.assertIn("Windows host has no verified x86-64 Linux/ELF assembler-linker path", self.record)
        self.assertFalse(self.target["first_native_target"]["available"])
        self.assertNotIn('"available": true', self.record)
        self.assertIn("not native compilation evidence", self.record)

    def test_record_preserves_stage_and_evaluator_boundaries(self):
        self.assertIn("Python 3.13.17 is temporary Stage 0 bootstrap infrastructure", self.record)
        self.assertIn("reference evaluator remains a separate semantic oracle", self.record)
        self.assertIn("Arc self-hosting remains a required future milestone", self.record)
        self.assertIn("does not claim native code generation, native executable output, or self-hosting", self.record)


if __name__ == "__main__":
    unittest.main()
