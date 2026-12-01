# SPDX-License-Identifier: Apache-2.0

"""Focused verification for Global Task 67's valid Arc fixture corpus."""

from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

from compiler.stage0.arc0.diagnostics import DiagnosticBag
from compiler.stage0.arc0.lexer import Lexer
from compiler.stage0.arc0.pipeline import compile_source
from compiler.stage0.arc0.source import SourceFile


ROOT = Path(__file__).resolve().parents[1]
FIXTURE_ROOT = ROOT / "fixtures" / "valid"
RECORD = ROOT / "docs" / "task-067-valid-fixtures.md"
MANIFEST = ROOT / "docs" / "task-067-valid-fixtures.json"
GRAMMAR = ROOT / "spec" / "Arc.ebnf"
REQUIRED_DEFINITION = "Create at least 100 valid source fixtures that cover every 0.1 grammar production."


def grammar_productions() -> set[str]:
    text = re.sub(r"\(\*.*?\*\)", "", GRAMMAR.read_text(encoding="utf-8"), flags=re.DOTALL)
    return set(re.findall(r"(?m)^([A-Za-z][A-Za-z0-9_]*)\s*=", text))


class Task67ValidFixtureTests(unittest.TestCase):
    def test_authoritative_record_and_manifest_exist(self):
        self.assertTrue(RECORD.is_file())
        self.assertTrue(MANIFEST.is_file())
        record = " ".join(RECORD.read_text(encoding="utf-8").lower().split())
        self.assertIn(REQUIRED_DEFINITION.lower(), record)
        for topic in (
            "100",
            "every 0.1 grammar production",
            "stage 0",
            "grammar-valid",
            "not native compilation",
        ):
            self.assertIn(topic, record)

    def test_manifest_has_at_least_100_unique_fixtures_and_full_grammar_coverage(self):
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        entries = manifest["fixtures"]
        paths = sorted(path.relative_to(FIXTURE_ROOT).as_posix() for path in FIXTURE_ROOT.rglob("*.Arc"))
        names = [entry["path"] for entry in entries]

        self.assertGreaterEqual(len(entries), 100)
        self.assertEqual(len(names), len(set(names)))
        self.assertEqual(sorted(names), paths)
        self.assertTrue({entry["validation"] for entry in entries} >= {"stage0", "grammar_only"})
        coverage = manifest["coverage"]
        self.assertTrue(grammar_productions() <= set(coverage), sorted(grammar_productions() - set(coverage)))
        for production, fixture_names in coverage.items():
            self.assertTrue(fixture_names, production)
            self.assertTrue(set(fixture_names) <= set(names), production)

    def test_stage0_fixtures_compile_and_grammar_only_fixtures_are_lexically_valid(self):
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        for entry in manifest["fixtures"]:
            relative = entry["path"]
            path = FIXTURE_ROOT / Path(relative)
            source = path.read_text(encoding="utf-8")
            self.assertIn("public int main()", source, relative)
            if entry["validation"] == "stage0":
                result = compile_source(source, str(path))
                self.assertTrue(result.ok, f"{relative}: {[item.message for item in result.diagnostics.items]}")
            else:
                diagnostics = DiagnosticBag()
                Lexer(SourceFile(str(path), source), diagnostics).tokenize()
                self.assertFalse(diagnostics.has_errors, f"{relative}: {diagnostics.items}")
                for lexeme in entry["required_lexemes"]:
                    self.assertIn(lexeme, source, relative)


if __name__ == "__main__":
    unittest.main()
