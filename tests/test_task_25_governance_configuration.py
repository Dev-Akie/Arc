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

    def test_branch_and_release_policy_records_hosted_evidence(self) -> None:
        governance = self.documents["docs/task-025-governance-configuration.md"].lower()
        for phrase in (
            "branch protection",
            "required review",
            "status checks",
            "force push",
            "branch deletion",
            "code ownership",
            "https://github.com/dev-akie/arc",
            "require a pull request",
            "require one approval",
            "dismiss stale",
            "require review from code owners",
            "stage0",
            "up to date",
            "conversation resolution",
            "task 25 is **verified**",
            "task 26 remains `verified`",
            "task 111 is the next active task",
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
            "active github ruleset",
            "28332066",
            "refs/tags/v*",
            "enforcement: `active`",
        ):
            self.assertIn(phrase, release, phrase)
        self.assertNotIn("remain blocked by the absent git remote", release)

    def test_current_hosted_recheck_records_observed_settings(self) -> None:
        governance = " ".join(self.documents["docs/task-025-governance-configuration.md"].lower().split())
        inspection = " ".join(self.documents["docs/task-025-hosting-access-inspection.md"].lower().split())
        for text, phrases in (
            (
                governance,
                (
                    "current hosted-state recheck",
                    "2026-12-04",
                    "repository metadata api",
                    "visibility=public",
                    "default_branch=main",
                    "main.protected=true",
                    "a68bcaa118e1c9d0641a0db724c282370eb08325",
                    "ruleset id=28332066",
                    "refs/tags/v*",
                    "enforcement=active",
                ),
            ),
            (
                inspection,
                (
                    "current hosted-state recheck",
                    "authenticated github page says the signed-in account owns `dev-akie/arc`",
                    "require a pull request before merging",
                    "require approvals: 1",
                    "require review from code owners",
                    "stage0",
                    "branches to be up to date",
                    "http 401",
                    "task 56 remains globally earliest incomplete (`deferred`)",
                    "task 111 is the next active task",
                ),
            ),
        ):
            for phrase in phrases:
                with self.subTest(phrase=phrase):
                    self.assertIn(phrase, text)

    def test_authorized_main_push_and_bypass_are_recorded_without_ci_claim(self) -> None:
        governance = " ".join(self.documents["docs/task-025-governance-configuration.md"].lower().split())
        inspection = " ".join(self.documents["docs/task-025-hosting-access-inspection.md"].lower().split())
        for phrase in (
            "authorized main push",
            "0 19",
            "1ec1317..f3b97ea",
            "f3b97ead7392dba32791bfeb5e89af9576c7fd68",
            'required status check "stage0" is expected',
            "it is not evidence of a pull-request review",
            "not evidence of a pull-request review, a successful `stage0` run",
            "main.protected=true",
            "rate-limited",
        ):
            self.assertIn(phrase, governance)
        for phrase in (
            "authorized push and post-push inspection",
            "git push --dry-run origin head:refs/heads/main",
            "bypassed the rules",
            "not establish a reviewed pull request",
            "git ls-remote origin refs/heads/main",
            "protected=true",
            "not used or modified",
        ):
            self.assertIn(phrase, inspection)

    def test_saved_verification_results_and_next_task_are_current(self) -> None:
        tracker = (ROOT / "docs/task-tracker.md").read_text(encoding="utf-8").lower()
        audit = (ROOT / "docs/task-audit-1-770.md").read_text(encoding="utf-8").lower()
        for text in (tracker, audit):
            flat = " ".join(text.split())
            self.assertIn("f3b97ead7392dba32791bfeb5e89af9576c7fd68", flat)
            self.assertTrue("task126" in flat or "task 126" in flat, "next global task missing")
            self.assertIn("bypass", flat, "GitHub's push response is missing")
            self.assertIn("696 tests in 618.622 seconds", flat)
            self.assertIn("12/12", flat)

        arc = " ".join(self.arc.lower().split())
        self.assertIn("f3b97ead7392dba32791bfeb5e89af9576c7fd68", arc)
        self.assertIn("696 tests in 618.622 seconds", arc)
        self.assertIn("native_output=false", arc)
        self.assertIn("lock_valid=true", arc)

    def test_hosting_access_inspection_records_independent_hosted_checks(self) -> None:
        inspection = self.documents["docs/task-025-hosting-access-inspection.md"].lower()
        for phrase in (
            "git remote -v",
            ".openai/hosting.json",
            "https://github.com/dev-akie/arc",
            "full_name       dev-akie/arc",
            "main.protected  true",
            "baseline main_sha=a68bcaa118e1c9d0641a0db724c282370eb08325",
            "branch protection rule created",
            "https://github.com/dev-akie/arc/settings/rules/28332066",
            "active",
            "v*",
            "restrict updates",
            "restrict deletions",
            "block force pushes",
            "46252378458",
            "task 25 is `verified`",
            "task 26 is also `verified`",
            "task 111 is the next active task",
        ):
            self.assertIn(phrase, inspection, phrase)

    def test_authenticated_github_inventory_rejects_unrelated_repository(self) -> None:
        inspection = self.documents["docs/task-025-hosting-access-inspection.md"].lower()
        for phrase in (
            "authenticated github account",
            "dev-akie/arc",
            "default_branch  main",
            "visibility      public",
            "owner           dev-akie",
            "not used or modified",
            "administrator capabilities",
        ):
            self.assertIn(phrase, inspection, phrase)

    def test_latest_authenticated_post_push_settings_are_recorded(self) -> None:
        inspection = " ".join(self.documents["docs/task-025-hosting-access-inspection.md"].lower().split())
        governance = " ".join(self.documents["docs/task-025-governance-configuration.md"].lower().split())
        for phrase in (
            "authenticated_login=dev-akie",
            "permissions: admin=true",
            "default_branch=main",
            "pre-push divergence=0 10",
            "dd2646b..ebbbd6a",
            "main_sha=ebbbd6aa190ef9066214c642e2094a7c9c1aa08c",
            "enforce_admins=true",
            "required_approving_review_count=1",
            "require_code_owner_reviews=true",
            "required_checks=[\"stage0\"]",
            "ruleset id=28332066",
            "refs/tags/v*",
            "bypass_actors=[]",
            "bug_report.md",
            "feature_request.md",
            "* @dev-akie",
            "bcbc03dbae7d4e5e340e08449a500999bf1e29fc",
            "6f031ae4e6acc9083f9b31e21c7e5a3f8a53751311f7f9bbf0bae89a9d8b8588",
            "ab4b825063267f6375231da9c2eb5f6e69532c64",
            "13/13 in 0.137 seconds",
            "749 tests in 701.484 seconds",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, inspection)
                self.assertIn(phrase, governance)

        for path in ("Arc.md", "docs/task-tracker.md", "docs/task-audit-1-770.md"):
            text = " ".join((ROOT / path).read_text(encoding="utf-8").lower().split())
            with self.subTest(path=path):
                self.assertIn("authenticated hosted revalidation", text)
                self.assertIn("main_sha=ebbbd6aa190ef9066214c642e2094a7c9c1aa08c", text)
                self.assertIn("enforce_admins=true", text)

        for path in ("Arc.md", "docs/task-tracker.md"):
            text = " ".join((ROOT / path).read_text(encoding="utf-8").lower().split())
            with self.subTest(sequence_path=path):
                self.assertIn("task138 is verified", text)
                self.assertIn("task139 is the next global task", text)

    def test_issue_templates_start_with_github_front_matter(self) -> None:
        for name in (
            ".github/ISSUE_TEMPLATE/bug_report.md",
            ".github/ISSUE_TEMPLATE/feature_request.md",
        ):
            text = self.documents[name]
            self.assertTrue(text.startswith("---\n"), name)
            self.assertIn("\n---\n", text, name)
            self.assertIn("<!-- SPDX-License-Identifier: Apache-2.0 -->", text, name)

    def test_codeownership_assigns_the_authorized_arc_maintainer(self) -> None:
        owners = self.documents[".github/CODEOWNERS"]
        self.assertIn("* @Dev-Akie", owners)
        self.assertIn("authorized Arc maintainer", owners)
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
