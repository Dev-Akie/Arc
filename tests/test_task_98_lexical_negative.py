# SPDX-License-Identifier: Apache-2.0

"""Test-first manifest-driven negative lexical corpus for Global Task 98."""

from __future__ import annotations

import json
import unittest
from pathlib import Path

from compiler.stage0.arc0.diagnostics import DiagnosticBag
from compiler.stage0.arc0.lexer import Lexer
from compiler.stage0.arc0.source import SourceFile


ROOT = Path(__file__).resolve().parents[1]
ROADMAP = ROOT / "Arc.md"
RECORD = ROOT / "docs" / "task-098-lexical-negative-tests.md"
MANIFEST = ROOT / "docs" / "task-098-lexical-negative-tests.json"
CORPUS_ROOT = ROOT / "tests" / "golden" / "lexical_negative"

TASK_DEFINITION = (
    "Implement negative tests for malformed characters, literals, comments, "
    "and invalid escape sequences."
)
REQUIRED_CATEGORIES = {
    "malformed_characters",
    "malformed_literals",
    "malformed_comments",
    "invalid_escape_sequences",
}


def load_manifest() -> dict:
    if not RECORD.is_file():
        raise AssertionError("Task 98 evidence record is missing")
    if not MANIFEST.is_file():
        raise AssertionError("Task 98 negative corpus manifest is missing")
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    if manifest.get("schema") != "arc-task-098-lexical-negative-v1":
        raise AssertionError("Task 98 manifest schema is not authoritative")
    return manifest


class Task98LexicalNegativeTests(unittest.TestCase):
    def test_authority_record_and_manifest_preserve_exact_definition(self):
        manifest = load_manifest()
        self.assertEqual(manifest["task"], 98)
        self.assertEqual(manifest["definition"], TASK_DEFINITION)
        self.assertEqual(set(manifest["required_categories"]), REQUIRED_CATEGORIES)
        self.assertEqual(manifest["validation"]["diagnostic_count"], "manifest_exact")
        self.assertEqual(manifest["validation"]["diagnostic_category"], "lexical")
        record = RECORD.read_text(encoding="utf-8")
        self.assertIn(TASK_DEFINITION, record)
        self.assertRegex(record, r"Status: (?:implemented_not_verified|verified)")
        self.assertIn("temporary Python Stage 0", record)
        self.assertIn("not native compilation", record)
        self.assertIn("reference evaluator", record)
        self.assertIn("Task 99", record)
        self.assertIn("Task 101", record)
        self.assertIn(TASK_DEFINITION, ROADMAP.read_text(encoding="utf-8"))

    def test_manifest_has_a_complete_four_category_fixture_shape(self):
        manifest = load_manifest()
        cases = manifest["cases"]
        self.assertGreaterEqual(len(cases), 16)
        self.assertEqual(manifest["count"], len(cases))
        paths = [case["path"] for case in cases]
        self.assertEqual(len(paths), len(set(paths)))
        self.assertTrue(all(path.startswith("tests/golden/lexical_negative/") for path in paths))
        self.assertTrue(all(path.endswith(".Arc") for path in paths))
        self.assertTrue(all((ROOT / path).is_file() for path in paths))
        categories = {case["category"] for case in cases}
        self.assertEqual(categories, REQUIRED_CATEGORIES)
        for category in REQUIRED_CATEGORIES:
            self.assertGreaterEqual(sum(case["category"] == category for case in cases), 2)

    def test_every_fixture_reports_the_manifest_expected_lexical_diagnostics(self):
        manifest = load_manifest()
        for case in manifest["cases"]:
            with self.subTest(path=case["path"]):
                path = ROOT / case["path"]
                source = SourceFile(case["path"], path.read_text(encoding="utf-8"))
                diagnostics = DiagnosticBag()
                tokens = Lexer(source, diagnostics).tokenize()
                expected_diagnostics = case["diagnostics"] if "diagnostics" in case else [case["diagnostic"]]
                self.assertEqual(len(diagnostics.items), len(expected_diagnostics))
                for diagnostic, expected in zip(diagnostics.items, expected_diagnostics):
                    self.assertEqual(diagnostic.code, expected["code"])
                    self.assertEqual(diagnostic.severity.value, "error")
                    self.assertEqual(diagnostic.category.value, "lexical")
                    self.assertIsNotNone(diagnostic.span)
                    self.assertEqual(diagnostic.span.line, expected["start"]["line"])
                    self.assertEqual(diagnostic.span.column, expected["start"]["column"])
                    self.assertIn(expected["message_contains"], diagnostic.message)
                self.assertEqual(tokens[-1].kind, "EOF")
                self.assertEqual(sum(token.kind == "EOF" for token in tokens), 1)

    def test_category_code_matrix_covers_the_authoritative_negative_boundary(self):
        manifest = load_manifest()
        by_category: dict[str, set[str]] = {category: set() for category in REQUIRED_CATEGORIES}
        for case in manifest["cases"]:
            expected_diagnostics = case["diagnostics"] if "diagnostics" in case else [case["diagnostic"]]
            by_category[case["category"]].update(item["code"] for item in expected_diagnostics)
        self.assertEqual(by_category["malformed_characters"], {"ARC100"})
        self.assertTrue(by_category["malformed_literals"] >= {"ARC105", "ARC107", "ARC108", "ARC109", "ARC110"})
        self.assertEqual(by_category["malformed_comments"], {"ARC101"})
        self.assertTrue(by_category["invalid_escape_sequences"] >= {"ARC103", "ARC104"})

    def test_manifest_records_recovery_without_claiming_later_tasks(self):
        manifest = load_manifest()
        self.assertIn("lexer", manifest["scope"])
        self.assertIn("source spans", manifest["scope"])
        self.assertNotIn("fuzz", manifest["scope"])
        self.assertNotIn("determinism", manifest["scope"])


if __name__ == "__main__":
    unittest.main()
