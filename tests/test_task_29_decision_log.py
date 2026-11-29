# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LOG = ROOT / "docs" / "roadmap-deviation-log.md"
RECORD = ROOT / "docs" / "task-029-decision-log.md"


class Task29DecisionLogTests(unittest.TestCase):
    def test_authoritative_definition_is_preserved(self):
        arc = (ROOT / "Arc.md").read_text(encoding="utf-8")
        self.assertIn(
            "29. Create a decision log explaining every deliberate deviation from this roadmap.",
            arc,
        )

    def test_log_and_task_record_exist_with_verified_boundary(self):
        self.assertTrue(LOG.is_file())
        self.assertTrue(RECORD.is_file())
        log_text = LOG.read_text(encoding="utf-8").lower()
        record_text = RECORD.read_text(encoding="utf-8").lower()
        for phrase in (
            "decision log",
            "deliberate deviation",
            "rationale",
            "impact",
            "exit or correction",
            "status after verification: `verified`",
        ):
            self.assertIn(phrase, log_text, phrase)
            self.assertIn(phrase, record_text, phrase)

    def test_every_known_deviation_has_an_explicit_entry(self):
        text = LOG.read_text(encoding="utf-8")
        for entry in ("D-001", "D-002", "D-003", "D-004", "D-005", "D-006", "D-007", "D-008", "D-009"):
            with self.subTest(entry=entry):
                self.assertRegex(text, rf"(?m)^### {entry}: ")
        for evidence in (
            "604d118",
            "Part XL, Section 415",
            "0001-bootstrap-strategy.md",
            "0002-first-target.md",
            "0010-initial-subset-target-and-stage-plan.md",
            "Task 791",
            "Task 812",
            "Part XXXV",
            "docs/project-board.md",
            "docs/task-audit-1-770.md",
        ):
            self.assertIn(evidence, text, evidence)

    def test_log_preserves_non_deviation_boundaries_and_constraints(self):
        text = LOG.read_text(encoding="utf-8").lower()
        for phrase in (
            "python 3.13.17",
            "temporary stage 0",
            "reference evaluator",
            "separate semantic oracle",
            "native toolchain",
            "blocked",
            "self-hosting",
            "no external github projects board",
            "cite-track",
            "authoritative syntax",
        ):
            self.assertIn(phrase, text, phrase)

    def test_log_entries_have_evidence_and_treatment_fields(self):
        text = LOG.read_text(encoding="utf-8")
        entries = re.split(r"(?m)^### D-\d+: ", text)[1:]
        self.assertEqual(len(entries), 9)
        for entry in entries:
            self.assertIn("**Rationale:**", entry)
            self.assertIn("**Impact:**", entry)
            self.assertIn("**Evidence:**", entry)
            self.assertIn("**Exit or correction:**", entry)


if __name__ == "__main__":
    unittest.main()
