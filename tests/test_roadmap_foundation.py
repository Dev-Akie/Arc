# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import unittest
from pathlib import Path
import re


ROOT = Path(__file__).resolve().parents[1]


class RoadmapFoundationTests(unittest.TestCase):
    def test_candidate_evaluation_records_the_section_411_criteria(self):
        text = (ROOT / "decisions" / "0008-bootstrap-candidates.md").read_text(encoding="utf-8").lower()
        text = re.sub(r"\s+", " ", text)

        for phrase in (
            "memory-safety",
            "compiler implementation ergonomics",
            "native code-generation integration",
            "cross-platform support",
            "debugging",
            "package/tool maturity",
            "cost of replacing",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)

    def test_bootstrap_selection_and_exit_plan_are_explicit(self):
        selection = (ROOT / "decisions" / "0009-bootstrap-selection-and-backend.md").read_text(encoding="utf-8")
        plan = (ROOT / "decisions" / "0010-initial-subset-target-and-stage-plan.md").read_text(encoding="utf-8")

        for phrase in ("Python 3.13.17", "Windows", "x86-64 Linux", "System V AMD64", "temporary", "native backend"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, selection)
        for phrase in ("Arc-written replacements", "Two successive self-compilation generations", "clean build", "Native target"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, plan)

    def test_dependency_register_keeps_evaluator_separate_from_compiler(self):
        text = (ROOT / "docs" / "bootstrap-dependency-register.json").read_text(encoding="utf-8").lower()

        self.assertIn("reference evaluator", text)
        self.assertIn("not the compiler", text)
        self.assertIn("python implementation of arc language semantics in the final compiler", text)


if __name__ == "__main__":
    unittest.main()
