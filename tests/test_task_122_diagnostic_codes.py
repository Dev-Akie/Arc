# SPDX-License-Identifier: Apache-2.0
"""Acceptance tests for the stable lexer/parser diagnostic code catalogue."""

from __future__ import annotations

import ast
import json
import os
import re
import unittest
from pathlib import Path

from compiler.stage0.arc0.diagnostics import DiagnosticBag, resolve_error_code
from compiler.stage0.arc0.lexer import Lexer
from compiler.stage0.arc0.parser import Parser
from compiler.stage0.arc0.source import SourceFile


ROOT = Path(__file__).resolve().parents[1]
TASK_DEFINITION = "Define stable diagnostic codes for lexer and parser errors."
RECORD = ROOT / "docs" / "task-122-diagnostic-codes.md"
MANIFEST = ROOT / "docs" / "task-122-diagnostic-codes.json"
CATALOG = ROOT / "spec" / "diagnostic-codes.md"
DECISION = ROOT / "decisions" / "0064-task-122-diagnostic-codes.md"

EXPECTED_LEXER_CODES = {f"ARC{number:03d}" for number in range(100, 111)}
EXPECTED_PARSER_CODES = {
    *(f"ARC{number:03d}" for number in range(200, 263)),
    "ARC264",
}

# Parser/lexer diagnostic codes not explicitly named in the prior regression
# tests. These malformed programs pin their public behavior at the front-end
# boundary, including the stable code that Task 122 documents.
PREVIOUSLY_UNTESTED_CASES = {
    "ARC106": "'",
    "ARC201": "import module;",
    "ARC203": "public int value = 1;",
    "ARC212": "public int main() { ; return 0; };",
    "ARC219": "public int main() { function; return 0; };",
    "ARC231": "public int main() { switch (1) { other {} } ; return 0; };",
    "ARC232": "public int main() { switch (1) { default {} ",
    "ARC234": "public int main() { repeat each (, item) in values {}; return 0; };",
    "ARC236": "public int main() { repeat each (index, ) in values {}; return 0; };",
    "ARC237": "public int main() { repeat each (index, item in values {}; return 0; };",
    "ARC253": "int[ value = 1;",
    "ARC256": "public int main() { var values = [1]; values[0; return 0; };",
    "ARC257": "public int main() { var value = 1; value.; return 0; };",
    "ARC259": "public int main() { var values = [1; return 0; };",
}


def literal_codes(path: Path, *, methods: dict[str, int]) -> set[str]:
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    found: set[str] = set()
    for node in ast.walk(tree):
        if not isinstance(node, ast.Call):
            continue
        method = node.func.attr if isinstance(node.func, ast.Attribute) else ""
        argument_index = methods.get(method)
        if argument_index is None or len(node.args) <= argument_index:
            continue
        candidate = node.args[argument_index]
        if isinstance(candidate, ast.Constant) and isinstance(candidate.value, str):
            if re.fullmatch(r"ARC\d{3}", candidate.value):
                found.add(candidate.value)
    return found


def parse_diagnostic_codes(text: str) -> list[str]:
    source = SourceFile("Task122.Arc", text)
    diagnostics = DiagnosticBag()
    tokens = Lexer(source, diagnostics).tokenize()
    Parser(tokens, diagnostics).parse()
    return [item.code for item in diagnostics.items]


class Task122DiagnosticCodeTests(unittest.TestCase):
    def test_exact_authoritative_definition_and_evidence_artifacts_exist(self):
        roadmap = (ROOT / "Arc.md").read_text(encoding="utf-8")
        self.assertIn(f"122. {TASK_DEFINITION}", roadmap)
        for path in (RECORD, MANIFEST, CATALOG, DECISION):
            self.assertTrue(path.is_file(), path)
        record = " ".join(RECORD.read_text(encoding="utf-8").split())
        self.assertIn(TASK_DEFINITION, record)
        self.assertIn("Python remains the temporary Stage 0", record)
        self.assertIn("reference evaluator remains separate", record)
        self.assertIn("no native compilation", record)
        self.assertIn("Task123", record)

    def test_catalogue_covers_every_literal_lexer_and_parser_code_site(self):
        lexer_codes = literal_codes(
            ROOT / "compiler" / "stage0" / "arc0" / "lexer.py",
            methods={"add": 0},
        )
        parser_codes = literal_codes(
            ROOT / "compiler" / "stage0" / "arc0" / "parser.py",
            methods={"fail": 1, "expect": 1, "expect_identifier": 0},
        )
        self.assertEqual(lexer_codes, EXPECTED_LEXER_CODES)
        self.assertEqual(parser_codes, EXPECTED_PARSER_CODES)

        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        entries = manifest["codes"]
        by_code = {entry["code"]: entry for entry in entries}
        self.assertEqual(len(by_code), len(entries), "diagnostic code IDs must be unique")
        self.assertEqual(set(by_code), lexer_codes | parser_codes)
        self.assertEqual(manifest["inventory"], {"lexer": 11, "parser": 64, "total": 75})
        for code in sorted(lexer_codes | parser_codes):
            with self.subTest(code=code):
                entry = by_code[code]
                resolved = resolve_error_code(code)
                self.assertEqual(entry["phase"], "lexer" if code in lexer_codes else "parser")
                self.assertEqual(entry["category"], resolved.category.value)
                self.assertEqual(entry["category"], "lexical" if code in lexer_codes else "syntax")
                self.assertTrue(entry["meaning"].strip())
                self.assertTrue(entry["source"].startswith("compiler/stage0/arc0/"))
        self.assertNotIn("ARC263", by_code, "ARC263 is reserved and must not be silently introduced")

    def test_previously_untested_diagnostic_codes_are_emitted_by_their_public_seams(self):
        self.assertEqual(len(PREVIOUSLY_UNTESTED_CASES), 14)
        for code, source in PREVIOUSLY_UNTESTED_CASES.items():
            with self.subTest(code=code, source=source):
                self.assertIn(code, parse_diagnostic_codes(source))

    def test_catalogue_freezes_numeric_ranges_and_non_reuse_policy(self):
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        self.assertEqual(
            manifest["ranges"],
            {
                "lexer": {"first": 100, "last": 199, "category": "lexical"},
                "parser": {"first": 200, "last": 299, "category": "syntax"},
            },
        )
        policy = CATALOG.read_text(encoding="utf-8")
        self.assertIn("must never be reused", policy)
        self.assertIn("ARC263", policy)
        self.assertIn("message wording can be clarified", policy)
        self.assertIn("no Arc grammar or type-system change", policy)
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        self.assertIn("ARC213", manifest["known_site_limitations"])
        self.assertIn("presently unreachable", manifest["known_site_limitations"]["ARC213"])
        self.assertIn("ARC224", manifest["known_site_limitations"])

    def test_task_status_agrees_across_manifest_audit_and_project_board(self):
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        audit = json.loads((ROOT / "docs" / "task-audit-1-770.json").read_text(encoding="utf-8"))
        audit_task = next(item for item in audit["records"] if item["task"] == 122)
        board = json.loads((ROOT / "docs" / "project-board.json").read_text(encoding="utf-8"))
        board_task = next(item for phase in board["phases"] for item in phase["tasks"] if item["id"] == 122)
        self.assertEqual(manifest["definition"], TASK_DEFINITION)
        if os.environ.get("ARC_AUDIT_GENERATION") != "1":
            self.assertEqual(manifest["status"], audit_task["status"])
            self.assertEqual(manifest["status"], board_task["status"])
        self.assertIn(manifest["status"], {"implemented_not_verified", "verified"})


if __name__ == "__main__":
    unittest.main()
