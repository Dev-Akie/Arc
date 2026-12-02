# SPDX-License-Identifier: Apache-2.0

"""Test-first positive lexical corpus for Global Task 97."""

from __future__ import annotations

import json
import unittest
from pathlib import Path

from compiler.stage0.arc0.diagnostics import DiagnosticBag
from compiler.stage0.arc0.lexer import KEYWORDS, Lexer
from compiler.stage0.arc0 import operator_policy
from compiler.stage0.arc0.source import SourceFile


ROOT = Path(__file__).resolve().parents[1]
CORPUS_ROOT = ROOT / "tests" / "golden" / "lexical_positive"
MANIFEST = ROOT / "docs" / "task-097-lexical-positive-tests.json"
RECORD = ROOT / "docs" / "task-097-lexical-positive-tests.md"
TASK_DEFINITION = (
    "Implement tests for keywords, identifiers, case sensitivity, numbers, "
    "strings, comments, operators, and semicolons."
)
REQUIRED_CATEGORIES = {
    "keywords",
    "identifiers",
    "case_sensitivity",
    "numbers",
    "strings",
    "comments",
    "operators",
    "semicolons",
}


def manifest_data() -> dict:
    return json.loads(MANIFEST.read_text(encoding="utf-8"))


def case_by_name(name: str) -> dict:
    return next(item for item in manifest_data()["cases"] if item["name"] == name)


def lex_case(name: str):
    case = case_by_name(name)
    path = ROOT / case["path"]
    source = SourceFile(case["path"], path.read_text(encoding="utf-8"))
    diagnostics = DiagnosticBag()
    tokens = Lexer(source, diagnostics).tokenize()
    return source, tokens, diagnostics


def non_eof(tokens):
    return tokens[:-1]


class Task97LexicalPositiveTests(unittest.TestCase):
    def test_authority_record_and_manifest_preserve_the_exact_task_boundary(self):
        self.assertIn(f"97. {TASK_DEFINITION}", (ROOT / "Arc.md").read_text(encoding="utf-8"))
        self.assertTrue(RECORD.is_file())
        self.assertTrue(MANIFEST.is_file())
        record = RECORD.read_text(encoding="utf-8")
        self.assertIn(TASK_DEFINITION, record)
        self.assertRegex(record, r"Status: (?:implemented_not_verified|verified)")
        self.assertIn("positive", record.lower())
        manifest = manifest_data()
        self.assertEqual(manifest["schema"], "arc-task-097-lexical-positive-v1")
        self.assertEqual(manifest["task"], 97)
        self.assertEqual(manifest["definition"], TASK_DEFINITION)
        self.assertEqual(set(manifest["required_categories"]), REQUIRED_CATEGORIES)

    def test_manifest_covers_each_required_category_with_a_real_arc_fixture(self):
        manifest = manifest_data()
        cases = manifest["cases"]
        self.assertEqual(len(cases), 7)
        self.assertEqual(len({case["name"] for case in cases}), len(cases))
        self.assertEqual(
            {category for case in cases for category in case["categories"]},
            REQUIRED_CATEGORIES,
        )
        for case in cases:
            path = ROOT / case["path"]
            self.assertTrue(path.is_file(), case["path"])
            self.assertTrue(path.is_relative_to(CORPUS_ROOT), case["path"])
            self.assertTrue(path.suffix == ".Arc", case["path"])

    def test_every_positive_fixture_lexes_without_diagnostics_or_invalid_numbers(self):
        for case in manifest_data()["cases"]:
            with self.subTest(case=case["name"]):
                _, tokens, diagnostics = lex_case(case["name"])
                self.assertFalse(diagnostics.has_errors, diagnostics.as_json())
                self.assertEqual(tokens[-1].kind, "EOF")
                self.assertEqual(tokens[-1].lexeme, "")
                self.assertEqual(sum(token.kind == "EOF" for token in tokens), 1)
                self.assertFalse(any(token.kind == "INVALID_NUMBER" for token in tokens))

    def test_keywords_are_all_recognized_and_identifier_case_is_significant(self):
        _, keyword_tokens, keyword_diagnostics = lex_case("keywords")
        self.assertFalse(keyword_diagnostics.has_errors, keyword_diagnostics.as_json())
        keywords = non_eof(keyword_tokens)
        self.assertEqual({token.lexeme for token in keywords}, set(KEYWORDS))
        self.assertTrue(all(token.kind == "KEYWORD" for token in keywords))

        _, identifier_tokens, identifier_diagnostics = lex_case("identifiers")
        self.assertFalse(identifier_diagnostics.has_errors, identifier_diagnostics.as_json())
        identifiers = non_eof(identifier_tokens)
        self.assertTrue(all(token.kind == "IDENT" for token in identifiers))
        self.assertEqual(
            [token.value for token in identifiers[:7]],
            ["alpha", "alpha2", "_cache2", "MixedCase", "answer", "Answer", "ANSWER"],
        )
        self.assertEqual(len({token.value for token in identifiers[4:7]}), 3)

    def test_positive_numeric_forms_preserve_value_base_and_suffix_metadata(self):
        _, tokens, diagnostics = lex_case("numbers")
        self.assertFalse(diagnostics.has_errors, diagnostics.as_json())
        by_lexeme = {token.lexeme: token for token in non_eof(tokens)}
        expected = {
            "0123": ("INT", 123, 10, None),
            "0b1010": ("INT", 10, 2, None),
            "0o755": ("INT", 493, 8, None),
            "0xFF": ("INT", 255, 16, None),
            "1_000_000": ("INT", 1_000_000, 10, None),
            ".5": ("FLOAT", 0.5, 10, None),
            "1.": ("FLOAT", 1.0, 10, None),
            "1.25e-4": ("FLOAT", 0.000125, 10, None),
            "1e3": ("FLOAT", 1000.0, 10, None),
            "1E+3": ("FLOAT", 1000.0, 10, None),
            "1_000.25_0e-3": ("FLOAT", 1.00025, 10, None),
            "1i8": ("INT", 1, 10, "i8"),
            "2i16": ("INT", 2, 10, "i16"),
            "3i32": ("INT", 3, 10, "i32"),
            "4i64": ("INT", 4, 10, "i64"),
            "5i128": ("INT", 5, 10, "i128"),
            "6u8": ("INT", 6, 10, "u8"),
            "7u16": ("INT", 7, 10, "u16"),
            "8u32": ("INT", 8, 10, "u32"),
            "9u64": ("INT", 9, 10, "u64"),
            "10u128": ("INT", 10, 10, "u128"),
            "1f32": ("FLOAT", 1.0, 10, "f32"),
            "2f64": ("FLOAT", 2.0, 10, "f64"),
            "0xFFu8": ("INT", 255, 16, "u8"),
        }
        self.assertEqual(set(by_lexeme), set(expected))
        for lexeme, (kind, value, base, suffix) in expected.items():
            token = by_lexeme[lexeme]
            self.assertEqual(token.kind, kind, lexeme)
            self.assertEqual(token.value, value, lexeme)
            self.assertEqual(token.numeric_base, base, lexeme)
            self.assertEqual(token.numeric_suffix, suffix, lexeme)

    def test_positive_strings_and_characters_preserve_decoded_values(self):
        _, tokens, diagnostics = lex_case("strings")
        self.assertFalse(diagnostics.has_errors, diagnostics.as_json())
        by_lexeme = {token.lexeme: token for token in non_eof(tokens)}
        self.assertEqual(by_lexeme['"hello"'].value, "hello")
        self.assertEqual(by_lexeme['"line\\n"'].value, "line\n")
        self.assertEqual(by_lexeme[r'r"C:\Arc\{name}\n"'].value, r"C:\Arc\{name}\n")
        self.assertEqual(by_lexeme['"embedded {value}"'].value, "embedded {value}")
        self.assertTrue(by_lexeme['"embedded {value}"'].interpolated)
        self.assertEqual(by_lexeme["'λ'"].value, "λ")
        self.assertEqual(by_lexeme["'\\n'"].value, "\n")
        self.assertEqual(by_lexeme["'\\u{1F600}'"].value, "😀")

    def test_comments_are_ignored_or_retained_as_documentation_at_the_lexical_seam(self):
        _, tokens, diagnostics = lex_case("comments")
        self.assertFalse(diagnostics.has_errors, diagnostics.as_json())
        self.assertEqual(
            [(token.kind, token.lexeme) for token in tokens],
            [
                ("KEYWORD", "return"),
                ("INT", "0"),
                (";", ";"),
                ("KEYWORD", "return"),
                ("INT", "1"),
                (";", ";"),
                ("DOC_COMMENT", "/// docs"),
                ("KEYWORD", "return"),
                ("INT", "2"),
                (";", ";"),
                ("EOF", ""),
            ],
        )
        self.assertEqual(tokens[6].value, "docs")

    def test_every_selected_operator_and_logical_alias_is_positive_lexical_coverage(self):
        _, tokens, diagnostics = lex_case("operators")
        self.assertFalse(diagnostics.has_errors, diagnostics.as_json())
        lexemes = [token.lexeme for token in non_eof(tokens)]
        symbolic = sorted(
            operator_policy.ARC_01_SELECTED_OPERATORS - operator_policy.ARC_01_LOGICAL_ALIASES,
            key=lambda spelling: (-len(spelling), spelling),
        )
        self.assertEqual(lexemes, symbolic + ["and", "or"])
        self.assertEqual([token.kind for token in non_eof(tokens)[-2:]], ["KEYWORD", "KEYWORD"])

    def test_semicolons_are_emitted_individually_even_when_adjacent(self):
        _, tokens, diagnostics = lex_case("semicolons")
        self.assertFalse(diagnostics.has_errors, diagnostics.as_json())
        self.assertEqual([token.lexeme for token in non_eof(tokens)], ["alpha", ";", "beta", ";", ";", "gamma", ";"])
        self.assertEqual(sum(token.kind == ";" for token in non_eof(tokens)), 4)


if __name__ == "__main__":
    unittest.main()
