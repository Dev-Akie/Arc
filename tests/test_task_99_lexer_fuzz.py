# SPDX-License-Identifier: Apache-2.0

"""Test-first contract for Global Task 99 bounded lexer fuzzing."""

from __future__ import annotations

import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ROADMAP = ROOT / "Arc.md"
RECORD = ROOT / "docs" / "task-099-lexer-fuzz.md"
MANIFEST = ROOT / "docs" / "task-099-lexer-fuzz.json"
RUNNER = ROOT / "tests" / "fuzz" / "lexer_fuzz.py"

TASK_DEFINITION = (
    "Add fuzz tests for arbitrary byte and Unicode input; lexer must never "
    "panic or read outside bounds."
)
REQUIRED_INPUT_CLASSES = {"arbitrary_bytes", "unicode_scalars"}


def load_manifest() -> dict:
    if not RECORD.is_file():
        raise AssertionError("Task 99 evidence record is missing")
    if not MANIFEST.is_file():
        raise AssertionError("Task 99 fuzz manifest is missing")
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    if manifest.get("schema") != "arc-task-099-lexer-fuzz-v1":
        raise AssertionError("Task 99 manifest schema is not authoritative")
    return manifest


class Task99LexerFuzzTests(unittest.TestCase):
    def test_authority_record_preserves_exact_definition_and_boundary(self):
        manifest = load_manifest()
        self.assertEqual(manifest["task"], 99)
        self.assertEqual(manifest["definition"], TASK_DEFINITION)
        self.assertEqual(set(manifest["required_input_classes"]), REQUIRED_INPUT_CLASSES)
        self.assertTrue(RUNNER.is_file())
        roadmap = ROADMAP.read_text(encoding="utf-8")
        self.assertIn(f"99. {TASK_DEFINITION}", roadmap)
        record = RECORD.read_text(encoding="utf-8")
        self.assertIn(TASK_DEFINITION, record)
        self.assertRegex(record, r"Status: (?:implemented_not_verified|verified)")
        self.assertIn("bounded", record.lower())
        self.assertIn("temporary Python Stage 0", record)
        self.assertIn("reference evaluator", record)
        self.assertIn("Task 100", record)

    def test_manifest_declares_bounded_byte_and_unicode_campaigns(self):
        manifest = load_manifest()
        bounds = manifest["bounds"]
        self.assertGreaterEqual(bounds["byte_case_count"], 96)
        self.assertGreaterEqual(bounds["unicode_case_count"], 96)
        self.assertGreaterEqual(bounds["max_source_length"], 256)
        self.assertEqual(manifest["seeds"]["bytes"], 99099)
        self.assertEqual(manifest["seeds"]["unicode"], 99101)
        self.assertEqual(manifest["validation"]["span_units"], ["characters", "utf8_bytes"])
        self.assertEqual(manifest["validation"]["failure_policy"], "any_exception_is_failure")

    def test_fuzz_runner_proves_byte_and_unicode_safety(self):
        manifest = load_manifest()
        from tests.fuzz.lexer_fuzz import run_campaign

        report = run_campaign(manifest)
        self.assertEqual(report["schema"], "arc-task-099-lexer-fuzz-report-v1")
        self.assertTrue(report["all_cases_passed"], report)
        self.assertEqual(report["byte_cases"], manifest["bounds"]["byte_case_count"])
        self.assertEqual(report["unicode_cases"], manifest["bounds"]["unicode_case_count"])
        self.assertEqual(report["failures"], [])
        self.assertGreater(report["diagnostics_observed"], 0)
        self.assertGreater(report["tokens_observed"], report["byte_cases"] + report["unicode_cases"])

    def test_fuzz_campaign_is_deterministic_and_reports_invariants(self):
        manifest = load_manifest()
        from tests.fuzz.lexer_fuzz import run_campaign

        first = run_campaign(manifest)
        second = run_campaign(manifest)
        self.assertEqual(first, second)
        self.assertTrue(first["invariants"]["token_spans_within_character_bounds"])
        self.assertTrue(first["invariants"]["token_spans_within_utf8_bounds"])
        self.assertTrue(first["invariants"]["diagnostic_spans_within_bounds"])
        self.assertTrue(first["invariants"]["single_eof_token"])


if __name__ == "__main__":
    unittest.main()
