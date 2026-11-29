# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REQUIRED_FILES = (
    "CONTRIBUTING.md",
    "CODE_OF_CONDUCT.md",
    "SECURITY.md",
    "SUPPORT.md",
    "CHANGELOG.md",
)


class Task22GovernanceDocumentationTests(unittest.TestCase):
    def setUp(self) -> None:
        self.arc = (ROOT / "Arc.md").read_text(encoding="utf-8")
        self.documents = {
            name: (ROOT / name).read_text(encoding="utf-8")
            for name in REQUIRED_FILES
            if (ROOT / name).is_file()
        }

    def test_authoritative_definition_is_preserved(self) -> None:
        self.assertIn(
            "22. Create `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`, "
            "`SUPPORT.md`, and `CHANGELOG.md`.",
            self.arc,
        )

    def test_all_required_documents_exist_and_are_nonempty(self) -> None:
        self.assertEqual(set(self.documents), set(REQUIRED_FILES))
        for name in REQUIRED_FILES:
            with self.subTest(name=name):
                self.assertGreater(len(self.documents[name].strip()), 80)

    def test_contributing_document_covers_project_workflow(self) -> None:
        text = self.documents["CONTRIBUTING.md"].lower()
        for phrase in (
            "pull request",
            "decision",
            "positive and negative tests",
            "review",
            "triage",
            "release branching",
            "python",
            "self-hosting",
            "apache license",
            "code of conduct",
            "security",
            "support",
            "changelog",
        ):
            self.assertIn(phrase, text, phrase)

    def test_code_of_conduct_covers_scope_behavior_and_enforcement(self) -> None:
        text = self.documents["CODE_OF_CONDUCT.md"].lower()
        for phrase in (
            "scope",
            "expected behavior",
            "unacceptable behavior",
            "enforcement",
            "report",
            "private",
            "retaliation",
        ):
            self.assertIn(phrase, text, phrase)

    def test_security_document_covers_private_reporting_and_disclosure(self) -> None:
        text = self.documents["SECURITY.md"].lower()
        for phrase in (
            "security policy",
            "vulnerability",
            "private",
            "public issue",
            "disclosure",
            "supported",
            "temporary stage 0",
        ):
            self.assertIn(phrase, text, phrase)

    def test_support_document_does_not_invent_a_contact_channel(self) -> None:
        text = self.documents["SUPPORT.md"].lower()
        for phrase in (
            "getting help",
            "self-service",
            "bug report",
            "feature request",
            "issue tracker",
            "no public support channel",
            "security",
        ):
            self.assertIn(phrase, text, phrase)
        self.assertNotIn("@example.com", text)

    def test_changelog_and_license_links_are_present(self) -> None:
        changelog = self.documents["CHANGELOG.md"]
        self.assertIn("Unreleased", changelog)
        self.assertIn("Task 21", changelog)
        self.assertIn("Apache License", changelog)
        for document in self.documents.values():
            self.assertIn("Apache", document)


if __name__ == "__main__":
    unittest.main()
