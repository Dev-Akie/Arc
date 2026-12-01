# SPDX-License-Identifier: Apache-2.0

"""Test-first coverage checks for Global Task 71 language decisions."""

from __future__ import annotations

import json
import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "docs" / "task-071-language-decisions.json"
RECORD = ROOT / "docs" / "task-071-language-decisions.md"
ADR = ROOT / "decisions" / "0014-task-071-language-decisions.md"


class Task71LanguageDecisionTests(unittest.TestCase):
    exact_definition = "Create a language decision record for every disputed or deferred syntax/semantics point."
    required_fields = (
        "problem_statement",
        "options_considered",
        "chosen_rule",
        "rejected_alternatives",
        "compatibility_impact",
        "security_impact",
        "performance_impact",
        "examples",
        "tests",
    )

    def test_authoritative_definition_and_artifacts_exist(self):
        arc = (ROOT / "Arc.md").read_text(encoding="utf-8")
        self.assertIn("71. " + self.exact_definition, arc)
        self.assertTrue(MANIFEST.is_file())
        self.assertTrue(RECORD.is_file())
        self.assertTrue(ADR.is_file())
        record = RECORD.read_text(encoding="utf-8")
        self.assertIn("Status: verified", record)
        self.assertIn("temporary Python Stage 0", record)
        self.assertIn("separate reference evaluator", record)
        self.assertIn("not native compilation", record)
        self.assertIn("Verification record", record)

    def test_manifest_has_one_complete_record_for_each_covered_point(self):
        data = json.loads(MANIFEST.read_text(encoding="utf-8"))
        self.assertEqual(data["schema"], "arc-task-071-language-decisions-v1")
        self.assertEqual(data["task"], 71)
        self.assertEqual(data["definition"], self.exact_definition)
        self.assertEqual(data["required_record_fields"], list(self.required_fields))
        self.assertGreaterEqual(len(data["records"]), 30)

        record_text = RECORD.read_text(encoding="utf-8")
        adr_text = ADR.read_text(encoding="utf-8")
        ids = [item["id"] for item in data["records"]]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual(set(data["statuses"]), {"accepted", "deferred"})
        for item in data["records"]:
            with self.subTest(decision=item["id"]):
                self.assertRegex(item["id"], r"^LDR-(?:A|F)\d{2}$")
                self.assertIn(item["status"], data["statuses"])
                self.assertTrue(item["topic"])
                self.assertTrue(item["authority"])
                self.assertTrue(item["source_record"])
                for field in self.required_fields:
                    value = item[field]
                    self.assertTrue(value, field)
                    self.assertIn(item["id"], record_text)
                    self.assertIn(item["id"], adr_text)
                if item["status"] == "deferred":
                    self.assertIn("defer", item["chosen_rule"].lower())

    def test_authoritative_inventories_and_existing_decisions_are_linked(self):
        data = json.loads(MANIFEST.read_text(encoding="utf-8"))
        authorities = "\n".join(item["authority"] for item in data["records"])
        for required in (
            "Arc.md:6460",
            "Arc.md:6488",
            "Arc.md:7059",
            "Arc.md:8017",
            "decisions/0003-arc-0.1-language-subset.md",
            "docs/task-040-type-membership-decisions.md",
            "docs/task-056-overloading-policy.md",
            "docs/task-060-source-module-policy.md",
            "spec/operator-policy.md",
            "spec/function-policy.md",
        ):
            with self.subTest(authority=required):
                self.assertIn(required, authorities)

        record = RECORD.read_text(encoding="utf-8")
        for required in (
            "Arc 0.1 disputed/deferred inventory",
            "Future-edition deferred inventory",
            "Coverage rule",
            "required record fields",
            "No Task 72 work",
        ):
            with self.subTest(text=required):
                self.assertIn(required, record)

    def test_record_sections_match_manifest_and_keep_boundaries_explicit(self):
        data = json.loads(MANIFEST.read_text(encoding="utf-8"))
        record = RECORD.read_text(encoding="utf-8")
        for item in data["records"]:
            section = re.search(
                rf"^## {re.escape(item['id'])} — .*?(?=^## LDR-|^## Verification boundary)",
                record,
                flags=re.MULTILINE | re.DOTALL,
            )
            self.assertIsNotNone(section, item["id"])
            if section:
                for label in (
                    "Problem statement",
                    "Options considered",
                    "Chosen rule",
                    "Rejected alternatives",
                    "Compatibility impact",
                    "Security impact",
                    "Performance impact",
                    "Examples",
                    "Tests",
                ):
                    self.assertIn(f"**{label}:**", section.group(0), item["id"])


if __name__ == "__main__":
    unittest.main()
