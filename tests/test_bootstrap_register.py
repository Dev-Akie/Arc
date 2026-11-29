# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class BootstrapDependencyRegisterTests(unittest.TestCase):
    def test_task_773_register_assigns_every_bootstrap_component(self):
        register_path = ROOT / "docs" / "bootstrap-dependency-register.json"
        self.assertTrue(register_path.is_file())
        register = json.loads(register_path.read_text(encoding="utf-8"))

        self.assertEqual(register["schema"], "arc-bootstrap-dependency-register-v1")
        self.assertEqual(register["status"], "bootstrap_compiler")
        self.assertEqual(register["temporary_implementation_language"], "Python")
        self.assertTrue(register["prohibited_permanent_roles"])
        self.assertGreaterEqual(len(register["components"]), 5)

        for component in register["components"]:
            self.assertTrue(component["id"])
            self.assertTrue(component["owner"])
            self.assertEqual(component["status"], "bootstrap_only")
            self.assertTrue(component["replacement_task"] >= 831)
            self.assertTrue(component["removal_criterion"])
            for relative_path in component["paths"]:
                self.assertTrue((ROOT / relative_path).is_file(), relative_path)

        evaluator = next(item for item in register["components"] if item["id"] == "stage0.reference_evaluator")
        self.assertIn("oracle", evaluator["boundary"].lower())
        self.assertIn("not the compiler", evaluator["boundary"].lower())

    def test_task_773_decisions_name_the_selected_bootstrap_and_backend_boundary(self):
        candidates = ROOT / "decisions" / "0008-bootstrap-candidates.md"
        selection = ROOT / "decisions" / "0009-bootstrap-selection-and-backend.md"
        self.assertTrue(candidates.is_file())
        self.assertTrue(selection.is_file())
        self.assertIn("Python", candidates.read_text(encoding="utf-8"))
        self.assertIn("temporary", selection.read_text(encoding="utf-8").lower())
        self.assertIn("native", selection.read_text(encoding="utf-8").lower())


if __name__ == "__main__":
    unittest.main()
