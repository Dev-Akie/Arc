# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class Task27ArchitectureDecisionTests(unittest.TestCase):
    def test_authoritative_definition_is_preserved(self):
        arc = (ROOT / "Arc.md").read_text(encoding="utf-8")
        self.assertIn(
            "27. Create architecture decision records for bootstrap, initial target, "
            "compiler architecture, language edition, license, and package trust model.",
            arc,
        )

    def test_required_decision_records_exist_and_cover_each_scope(self):
        records = {
            "bootstrap": ROOT / "decisions" / "0001-bootstrap-strategy.md",
            "initial target": ROOT / "decisions" / "0002-first-target.md",
            "compiler architecture": ROOT / "decisions" / "0011-compiler-architecture.md",
            "language edition": ROOT / "decisions" / "0012-language-edition.md",
            "license": ROOT / "decisions" / "0005-license-status.md",
            "package trust model": ROOT / "decisions" / "0013-package-trust-model.md",
        }
        for scope, path in records.items():
            with self.subTest(scope=scope):
                self.assertTrue(path.is_file(), path)
                text = path.read_text(encoding="utf-8")
                self.assertTrue(text.strip(), path)
                self.assertIn("Status", text)
                self.assertIn("## Decision", text)
                self.assertIn("## Consequences", text)

    def test_task_record_maps_the_six_decisions_and_boundaries(self):
        record = ROOT / "docs" / "task-027-architecture-decisions.md"
        self.assertTrue(record.is_file())
        text = record.read_text(encoding="utf-8").lower()
        for phrase in (
            "27. create architecture decision records",
            "bootstrap",
            "initial target",
            "compiler architecture",
            "language edition",
            "license",
            "package trust model",
            "python",
            "temporary stage 0",
            "reference evaluator",
            "separate",
            "native compilation",
            "self-hosting",
        ):
            self.assertIn(phrase, text, phrase)
        self.assertIn("status after verification: `verified`", text)
        self.assertIn("146 tests", text)

    def test_records_state_evidence_and_revisit_rules(self):
        paths = (
            ROOT / "decisions" / "0011-compiler-architecture.md",
            ROOT / "decisions" / "0012-language-edition.md",
            ROOT / "decisions" / "0013-package-trust-model.md",
        )
        for path in paths:
            with self.subTest(path=path.name):
                text = path.read_text(encoding="utf-8")
                self.assertIn("Evidence", text)
                self.assertIn("Review", text)


if __name__ == "__main__":
    unittest.main()
