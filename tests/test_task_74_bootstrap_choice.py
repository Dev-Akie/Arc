# SPDX-License-Identifier: Apache-2.0

"""Test-first verification for Global Task 74's bootstrap choice."""

from __future__ import annotations

import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / "docs" / "task-074-bootstrap-choice.md"
ADR = ROOT / "decisions" / "0017-task-074-bootstrap-choice.md"
REGISTER = ROOT / "docs" / "bootstrap-dependency-register.json"


class Task74BootstrapChoiceTests(unittest.TestCase):
    exact_definition = (
        "Finalize the documented bootstrap choice: temporary implementation-language "
        "seed compiler, or a deliberately larger assembly seed compiler."
    )

    def test_authoritative_definition_and_task_artifacts_exist(self):
        arc = (ROOT / "Arc.md").read_text(encoding="utf-8")
        self.assertIn("74. " + self.exact_definition, arc)
        self.assertTrue(RECORD.is_file())
        self.assertTrue(ADR.is_file())
        record = RECORD.read_text(encoding="utf-8")
        self.assertIn("Status: implemented_not_verified", record)
        self.assertIn(self.exact_definition, record)

    def test_choice_is_explicit_and_assembly_is_evaluated(self):
        record = RECORD.read_text(encoding="utf-8")
        adr = ADR.read_text(encoding="utf-8")
        for text in (record, adr):
            self.assertIn("Python 3.13.17", text)
            self.assertIn("temporary Stage 0", text)
            self.assertIn("assembly", text.lower())
            self.assertIn("not selected", text.lower())
            self.assertIn("self-hosting", text.lower())

    def test_bootstrap_boundary_and_evaluator_separation_are_preserved(self):
        record = RECORD.read_text(encoding="utf-8")
        self.assertIn("must not translate Arc source into Python", record)
        self.assertIn("separate reference evaluator", record)
        self.assertIn("not native compilation", record)
        self.assertIn("not a permanent Arc compiler", record)

    def test_dependency_register_matches_the_finalized_choice(self):
        data = json.loads(REGISTER.read_text(encoding="utf-8"))
        self.assertEqual(data["temporary_implementation_language"], "Python")
        self.assertEqual(data["temporary_runtime"], "Python 3.13.17")
        self.assertEqual(data["status"], "bootstrap_compiler")
        self.assertTrue(data["components"])
        self.assertTrue(all(item["status"] == "bootstrap_only" for item in data["components"]))
        self.assertIn("Reference evaluator used as a substitute for native compilation", data["prohibited_permanent_roles"])

    def test_existing_bootstrap_decisions_are_linked(self):
        record = RECORD.read_text(encoding="utf-8")
        for relative_path in (
            "decisions/0001-bootstrap-strategy.md",
            "decisions/0008-bootstrap-candidates.md",
            "decisions/0009-bootstrap-selection-and-backend.md",
            "decisions/0010-initial-subset-target-and-stage-plan.md",
        ):
            self.assertIn(relative_path, record)


if __name__ == "__main__":
    unittest.main()
