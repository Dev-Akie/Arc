# SPDX-License-Identifier: Apache-2.0

"""Test-first verification for Global Task 101 fixture tokenization."""

from __future__ import annotations

import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ROADMAP = ROOT / "Arc.md"
RECORD = ROOT / "docs" / "task-101-tokenization-determinism.md"
MANIFEST = ROOT / "docs" / "task-101-tokenization-determinism.json"
RUNNER = ROOT / "scripts" / "check_fixture_tokenization_determinism.py"

TASK_DEFINITION = "Verify that tokenizing the entire valid and invalid fixture corpus is deterministic."


def load_manifest() -> dict:
    if not RECORD.is_file():
        raise AssertionError("Task 101 evidence record is missing")
    if not MANIFEST.is_file():
        raise AssertionError("Task 101 determinism manifest is missing")
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    if manifest.get("schema") != "arc-task-101-tokenization-determinism-v1":
        raise AssertionError("Task 101 manifest schema is not authoritative")
    return manifest


class Task101TokenizationDeterminismTests(unittest.TestCase):
    def test_authority_record_preserves_exact_definition_and_boundary(self):
        manifest = load_manifest()
        self.assertEqual(manifest["task"], 101)
        self.assertEqual(manifest["definition"], TASK_DEFINITION)
        self.assertEqual(manifest["corpus"]["roots"], {"valid": "fixtures/valid", "invalid": "fixtures/invalid"})
        self.assertTrue(RUNNER.is_file())
        self.assertIn(f"101. {TASK_DEFINITION}", ROADMAP.read_text(encoding="utf-8"))
        record = RECORD.read_text(encoding="utf-8")
        self.assertIn(TASK_DEFINITION, record)
        self.assertRegex(record, r"Status: (?:implemented_not_verified|verified)")
        self.assertIn("arc-token-stream-v1", record)
        self.assertIn("temporary Python Stage 0", record)
        self.assertIn("reference evaluator", record)
        self.assertIn("Task 102", record)

    def test_manifest_declares_the_complete_valid_and_invalid_fixture_corpus(self):
        manifest = load_manifest()
        counts = manifest["corpus"]["counts"]
        self.assertEqual(counts, {"valid": 100, "invalid": 105, "total": 205})
        self.assertTrue(manifest["corpus"]["includes_legacy_invalid_fixtures"])
        self.assertEqual(manifest["validation"]["runs_per_fixture"], 2)
        self.assertEqual(manifest["validation"]["ordering"], "relative-posix-path-ascending")
        from scripts.check_fixture_tokenization_determinism import discover_fixture_paths

        paths = discover_fixture_paths(ROOT, manifest)
        self.assertEqual(len(paths), counts["total"])
        self.assertEqual(sum(item.kind == "valid" for item in paths), counts["valid"])
        self.assertEqual(sum(item.kind == "invalid" for item in paths), counts["invalid"])
        self.assertEqual([item.relative_path for item in paths], sorted(item.relative_path for item in paths))

    def test_every_fixture_has_identical_canonical_tokens_and_diagnostics_on_two_runs(self):
        manifest = load_manifest()
        from scripts.check_fixture_tokenization_determinism import run_corpus

        first = run_corpus(ROOT, manifest)
        second = run_corpus(ROOT, manifest)
        self.assertEqual(first, second)
        self.assertTrue(first["all_deterministic"], first)
        self.assertEqual(first["fixture_count"], 205)
        self.assertEqual(first["valid_fixture_count"], 100)
        self.assertEqual(first["invalid_fixture_count"], 105)
        self.assertEqual(first["source_load_failures"], [])
        self.assertGreater(first["token_count"], 205)
        self.assertGreater(first["diagnostic_count"], 0)
        self.assertEqual(first["digests"]["combined_sha256"], manifest["expected"]["combined_sha256"])

    def test_report_covers_lexer_safety_and_does_not_claim_compilation(self):
        manifest = load_manifest()
        from scripts.check_fixture_tokenization_determinism import run_corpus

        report = run_corpus(ROOT, manifest)
        self.assertTrue(report["all_eof_invariants_passed"])
        self.assertTrue(report["all_source_spans_within_bounds"])
        self.assertEqual(report["scope"], "lexer tokenization and diagnostics only")
        self.assertNotIn("native compilation", report["scope"])


if __name__ == "__main__":
    unittest.main()
