# SPDX-License-Identifier: Apache-2.0

"""Test-first verification for Global Task 72 grammar determinism."""

from __future__ import annotations

import hashlib
import json
import unittest
from pathlib import Path

from compiler.stage0.arc0.ast import ast_to_data
from compiler.stage0.arc0.pipeline import compile_source


ROOT = Path(__file__).resolve().parents[1]
GRAMMAR = ROOT / "spec" / "Arc.ebnf"
REPORT = ROOT / "docs" / "task-072-grammar-determinism.json"
RECORD = ROOT / "docs" / "task-072-grammar-determinism.md"
ADR = ROOT / "decisions" / "0015-task-072-grammar-determinism.md"


class Task72GrammarDeterminismTests(unittest.TestCase):
    exact_definition = "Review the grammar for ambiguity and verify that the parser can implement it deterministically."

    def test_authoritative_definition_and_artifacts_exist(self):
        arc = (ROOT / "Arc.md").read_text(encoding="utf-8")
        self.assertIn("72. " + self.exact_definition, arc)
        self.assertTrue(GRAMMAR.is_file())
        self.assertTrue(REPORT.is_file())
        self.assertTrue(RECORD.is_file())
        self.assertTrue(ADR.is_file())
        record = RECORD.read_text(encoding="utf-8")
        self.assertIn("Status: implemented_not_verified", record)
        self.assertIn("temporary Python Stage 0", record)
        self.assertIn("separate reference evaluator", record)
        self.assertIn("not native compilation", record)

    def test_static_grammar_review_has_no_unresolved_structural_conflicts(self):
        data = json.loads(REPORT.read_text(encoding="utf-8"))
        self.assertEqual(data["schema"], "arc-task-072-grammar-determinism-v1")
        self.assertEqual(data["task"], 72)
        self.assertEqual(data["definition"], self.exact_definition)
        canonical_grammar = GRAMMAR.read_bytes().replace(b"\r\n", b"\n").replace(b"\r", b"\n")
        grammar_hash = hashlib.sha256(canonical_grammar).hexdigest()
        self.assertEqual(data["grammar_sha256"], grammar_hash)
        analysis = data["analysis"]
        self.assertEqual(analysis["undefined_nonterminals"], [])
        self.assertEqual(analysis["unreachable_nonterminals"], [])
        self.assertEqual(analysis["left_recursive_nonterminals"], [])
        self.assertEqual(analysis["unexpected_first_conflicts"], [])
        self.assertGreaterEqual(analysis["production_count"], 70)
        self.assertGreaterEqual(len(analysis["accepted_multi_token_decisions"]), 7)
        self.assertGreaterEqual(len(analysis["lexical_boundary_decisions"]), 4)
        self.assertIn("CompilationUnit", analysis["reachable_nonterminals"])

    def test_parser_decision_table_covers_the_authoritative_lookahead_boundaries(self):
        data = json.loads(REPORT.read_text(encoding="utf-8"))
        decisions = {item["id"]: item for item in data["parser_decisions"]}
        for decision_id in (
            "top_level_type_declaration",
            "statement_type_declaration",
            "repeat_form",
            "else_form",
            "switch_clause",
            "postfix_operation",
            "assignment_operator",
        ):
            with self.subTest(decision=decision_id):
                self.assertIn(decision_id, decisions)
                self.assertTrue(decisions[decision_id]["lookahead"])
                self.assertTrue(decisions[decision_id]["parser_evidence"])
                self.assertTrue(decisions[decision_id]["grammar_evidence"])
                self.assertTrue(decisions[decision_id]["outcomes"])

    def test_representative_valid_and_invalid_sources_parse_deterministically(self):
        data = json.loads(REPORT.read_text(encoding="utf-8"))
        cases = data["determinism_cases"]
        self.assertGreaterEqual(len(cases), 12)
        for case in cases:
            with self.subTest(case=case["id"]):
                source = case["source"]
                left = compile_source(source, case["id"] + ".Arc")
                right = compile_source(source, case["id"] + ".Arc")
                self.assertEqual(ast_to_data(left.program), ast_to_data(right.program))
                left_diagnostics = [item.to_dict() for item in left.diagnostics.items]
                right_diagnostics = [item.to_dict() for item in right.diagnostics.items]
                self.assertEqual(left_diagnostics, right_diagnostics)
                self.assertEqual(left.ok, right.ok)
                self.assertEqual(case["expected_ok"], left.ok)


if __name__ == "__main__":
    unittest.main()
