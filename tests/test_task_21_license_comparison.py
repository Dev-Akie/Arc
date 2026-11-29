from __future__ import annotations

import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
RECORD_PATH = ROOT / "decisions" / "0005-license-status.md"
LICENSE_PATH = ROOT / "LICENSE"


class Task21LicenseComparisonTests(unittest.TestCase):
    def setUp(self) -> None:
        self.arc = (ROOT / "Arc.md").read_text(encoding="utf-8")
        self.record = RECORD_PATH.read_text(encoding="utf-8")
        self.license_placeholder = LICENSE_PATH.read_text(encoding="utf-8")

    def test_authoritative_definition_is_preserved(self) -> None:
        self.assertIn(
            "21. Choose and record the project license after considering compiler, "
            "runtime, SDK, package-registry, documentation, and contribution goals.",
            self.arc,
        )

    def test_all_required_candidates_and_topics_are_compared(self) -> None:
        for candidate in ("MIT", "Apache-2.0", "BSD-3-Clause", "MPL-2.0", "GPL-3.0"):
            self.assertIn(candidate, self.record)

        required_topics = (
            "compiler and toolchain",
            "runtime and standard library",
            "SDK and development tools",
            "package registry",
            "documentation and examples",
            "external contributions",
            "commercial use",
            "patent",
            "copyleft",
            "future project governance",
        )
        for topic in required_topics:
            self.assertIn(topic.lower(), self.record.lower(), topic)

    def test_each_candidate_has_advantages_obligations_and_implications(self) -> None:
        for heading in (
            "### MIT",
            "### BSD-3-Clause",
            "### Apache-2.0",
            "### MPL-2.0",
            "### GPL-3.0",
        ):
            self.assertIn(heading, self.record)

        for phrase in (
            "Advantages for Arc:",
            "Obligations and limitations:",
            "Long-term implications:",
            "Provisional recommendation — not approved",
            "Apache-2.0",
            "no license adopted",
            "Task 21 remains `deferred`, not `verified`",
        ):
            self.assertIn(phrase, self.record)

    def test_license_placeholder_is_unchanged_and_no_candidate_is_adopted(self) -> None:
        self.assertIn("intentionally not finalized yet", self.license_placeholder)
        self.assertIn("This placeholder prevents the repository", self.license_placeholder)
        self.assertNotIn("Apache License, Version 2.0", self.license_placeholder)
        self.assertNotIn("MIT License", self.license_placeholder)
        self.assertNotIn("GNU GENERAL PUBLIC LICENSE", self.license_placeholder)
        self.assertIn("No candidate has been", self.record)
        self.assertIn("selected or applied", self.record)


if __name__ == "__main__":
    unittest.main()
