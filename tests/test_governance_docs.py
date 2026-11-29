# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class GovernanceDocumentationTests(unittest.TestCase):
    def test_contributor_workflow_names_review_triage_and_release_gates(self):
        text = (ROOT / "CONTRIBUTING.md").read_text(encoding="utf-8").lower()
        for phrase in (
            "pull request",
            "review",
            "triage",
            "release branching",
            "python scripts/build_stage0.py --check",
            "self-hosting",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)


if __name__ == "__main__":
    unittest.main()
