# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REQUIRED_FILES = (
    ".github/CODEOWNERS",
    ".github/pull_request_template.md",
    ".github/ISSUE_TEMPLATE/bug_report.md",
    ".github/ISSUE_TEMPLATE/feature_request.md",
    ".github/ISSUE_TEMPLATE/config.yml",
    "docs/task-025-governance-configuration.md",
    "docs/task-025-hosting-access-inspection.md",
    "docs/release-tagging-policy.md",
)


class Task25GovernanceConfigurationTests(unittest.TestCase):
    def setUp(self) -> None:
        self.arc = (ROOT / "Arc.md").read_text(encoding="utf-8")
        self.documents = {
            name: (ROOT / name).read_text(encoding="utf-8")
            for name in REQUIRED_FILES
            if (ROOT / name).is_file()
        }

    def test_authoritative_definition_is_preserved(self) -> None:
        self.assertIn(
            "25. Configure branch protection, pull-request review, code ownership, "
            "issue templates, and release tagging policy.",
            self.arc,
        )

    def test_repository_governance_artifacts_exist(self) -> None:
        self.assertEqual(set(self.documents), set(REQUIRED_FILES))
        for name in REQUIRED_FILES:
            with self.subTest(name=name):
                self.assertGreater(len(self.documents[name].strip()), 80)

    def test_pull_request_and_issue_workflows_are_actionable(self) -> None:
        pull_request = self.documents[".github/pull_request_template.md"].lower()
        for phrase in (
            "task number",
            "decision record",
            "positive and negative tests",
            "full test suite",
            "git diff --check",
            "python temporary",
            "reference evaluator",
        ):
            self.assertIn(phrase, pull_request, phrase)

        for name in (
            ".github/ISSUE_TEMPLATE/bug_report.md",
            ".github/ISSUE_TEMPLATE/feature_request.md",
        ):
            text = self.documents[name].lower()
            for phrase in ("description", "reproduction", "expected", "observed", "task"):
                self.assertIn(phrase, text, f"{name}: {phrase}")

        config = self.documents[".github/ISSUE_TEMPLATE/config.yml"].lower()
        self.assertIn("blank_issues_enabled: false", config)
        self.assertIn("contact_links: []", config)

    def test_branch_and_release_policy_records_local_evidence_and_blocker(self) -> None:
        governance = self.documents["docs/task-025-governance-configuration.md"].lower()
        for phrase in (
            "branch protection",
            "required review",
            "status checks",
            "force push",
            "branch deletion",
            "code ownership",
            "external blocker",
            "no git remote",
            "not verified",
        ):
            self.assertIn(phrase, governance, phrase)

        release = self.documents["docs/release-tagging-policy.md"].lower()
        for phrase in (
            "annotated",
            "v<major>.<minor>.<patch>",
            "protected",
            "changelog",
            "no tag deletion",
            "release commit",
        ):
            self.assertIn(phrase, release, phrase)

    def test_hosting_access_inspection_is_explicit_and_non_claiming(self) -> None:
        inspection = self.documents["docs/task-025-hosting-access-inspection.md"].lower()
        for phrase in (
            "git remote -v",
            "no `.openai/hosting.json`",
            "installed: false",
            "gh_available=false",
            "glab_available=false",
            "no authoritative arc hosting repository",
            "partially_implemented",
            "task 26 remains `implemented_not_verified`",
        ):
            self.assertIn(phrase, inspection, phrase)

    def test_authenticated_github_inventory_rejects_unrelated_repository(self) -> None:
        inspection = self.documents["docs/task-025-hosting-access-inspection.md"].lower()
        for phrase in (
            "authenticated github account",
            "dev-akie/cite-track",
            "default branch: `main`",
            "web/iot attendance system",
            "not arc",
            "not a member of any organizations",
            "no arc repository exists",
            "repository creation",
        ):
            self.assertIn(phrase, inspection, phrase)

    def test_codeownership_does_not_invent_a_maintainer_identity(self) -> None:
        owners = self.documents[".github/CODEOWNERS"]
        self.assertIn("no active owner assignment", owners.lower())
        self.assertIn("maintainer identity", owners.lower())
        self.assertNotIn("@example", owners.lower())

    def test_bootstrap_and_license_boundaries_are_preserved(self) -> None:
        combined = "\n".join(self.documents.values()).lower()
        self.assertIn("apache license", combined)
        self.assertIn("python", combined)
        self.assertIn("temporary", combined)
        self.assertIn("evaluator", combined)
        self.assertIn("self-hosting", combined)


if __name__ == "__main__":
    unittest.main()
