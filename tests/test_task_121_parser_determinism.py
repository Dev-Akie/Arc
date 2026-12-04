# SPDX-License-Identifier: Apache-2.0
"""Repeated-run parser and AST equivalence contract for Global Task 121."""

from __future__ import annotations

import json
import os
import unittest
from pathlib import Path

from tests.test_task_118_positive_grammar import POSITIVE_CASES
from tests.test_task_119_negative_parser import NEGATIVE_CASES


ROOT = Path(__file__).resolve().parents[1]
TASK_DEFINITION = "Verify parser determinism and AST equivalence across repeated runs."
RECORD = ROOT / "docs" / "task-121-parser-determinism.md"
MANIFEST = ROOT / "docs" / "task-121-parser-determinism.json"
REPORT = ROOT / "docs" / "task-121-parser-determinism-report.json"
RUNNER = ROOT / "scripts" / "check_parser_determinism.py"
DECISION = ROOT / "decisions" / "0063-task-121-parser-determinism.md"


class Task121ParserDeterminismTests(unittest.TestCase):
    def test_authoritative_definition_and_evidence_artifacts_exist(self):
        roadmap = (ROOT / "Arc.md").read_text(encoding="utf-8")
        self.assertIn(f"121. {TASK_DEFINITION}", roadmap)
        for path in (RECORD, MANIFEST, REPORT, RUNNER, DECISION):
            self.assertTrue(path.is_file(), path)
        record = RECORD.read_text(encoding="utf-8")
        self.assertIn(TASK_DEFINITION, record)
        self.assertIn("temporary Python Stage 0", record)
        self.assertIn("separate reference evaluator", record)
        self.assertIn("not native compilation", record)
        self.assertIn("Task 122", record)

    def test_corpus_covers_the_complete_verified_positive_and_negative_parser_sets(self):
        self.assertEqual(len(POSITIVE_CASES), 88)
        self.assertEqual(sum(len(sources) for sources in POSITIVE_CASES.values()), 93)
        self.assertEqual(set(NEGATIVE_CASES), {
            "missing_semicolons",
            "missing_braces",
            "malformed_declarations",
            "malformed_calls",
            "malformed_control_flow",
        })
        self.assertEqual(sum(len(cases) for cases in NEGATIVE_CASES.values()), 15)
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        corpus = manifest["corpus"]
        self.assertEqual(corpus["positive_production_count"], 88)
        self.assertEqual(corpus["positive_example_count"], 93)
        self.assertEqual(corpus["negative_category_count"], 5)
        self.assertEqual(corpus["negative_example_count"], 15)
        self.assertEqual(corpus["total_case_count"], 108)

    def test_independent_runs_have_equivalent_asts_spans_and_diagnostics(self):
        report = json.loads(REPORT.read_text(encoding="utf-8"))
        self.assertEqual(report["schema"], "arc-task-121-parser-determinism-report-v1")
        self.assertEqual(report["task"], 121)
        self.assertEqual(report["definition"], TASK_DEFINITION)
        self.assertEqual(report["hash_seeds"], [0, 120121])
        self.assertEqual(report["case_count"], 108)
        self.assertEqual(report["positive_cases"], 93)
        self.assertEqual(report["negative_cases"], 15)
        self.assertEqual(report["mismatches"], [])
        self.assertEqual(report["failures"], [])
        self.assertTrue(report["all_cases_equivalent"])
        self.assertEqual(len(report["cases"]), report["case_count"])
        for case in report["cases"]:
            with self.subTest(case=case["id"]):
                self.assertTrue(case["ast_equal"])
                self.assertTrue(case["spans_equal"])
                self.assertTrue(case["diagnostics_equal"])
                self.assertEqual(case["expected_ok"], case["observed_ok"])

    def test_task_status_agrees_across_manifest_audit_and_project_board(self):
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        audit = json.loads((ROOT / "docs" / "task-audit-1-770.json").read_text(encoding="utf-8"))
        audit_task = next(item for item in audit["records"] if item["task"] == 121)
        board = json.loads((ROOT / "docs" / "project-board.json").read_text(encoding="utf-8"))
        board_task = next(item for phase in board["phases"] for item in phase["tasks"] if item["id"] == 121)
        self.assertEqual(manifest["definition"], TASK_DEFINITION)
        if os.environ.get("ARC_AUDIT_GENERATION") != "1":
            self.assertEqual(manifest["status"], audit_task["status"])
            self.assertEqual(manifest["status"], board_task["status"])
        self.assertIn(manifest["status"], {"implemented_not_verified", "verified"})

    def test_workflow_contributor_gate_and_audit_generator_register_the_contract(self):
        workflow = (ROOT / ".github" / "workflows" / "arc-bootstrap.yml").read_text(encoding="utf-8")
        reproduction = (ROOT / "scripts" / "check_contributor_reproduction.py").read_text(encoding="utf-8")
        audit_generator = (ROOT / "scripts" / "generate_task_audit.py").read_text(encoding="utf-8")
        self.assertIn("tests.test_task_121_parser_determinism", workflow)
        self.assertIn("tests.test_task_121_parser_determinism", reproduction)
        self.assertIn("docs/task-121-parser-determinism-report.json", reproduction)
        self.assertIn("verify_task_121_focused_tests", audit_generator)


if __name__ == "__main__":
    unittest.main()
