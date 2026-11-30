# SPDX-License-Identifier: Apache-2.0

"""Focused verification for Global Task 62's Arc 0.1 lexical rules."""

from __future__ import annotations

import re
import unittest
from pathlib import Path

from compiler.stage0.arc0.diagnostics import DiagnosticBag
from compiler.stage0.arc0.lexer import (
    CONTEXTUAL_KEYWORDS,
    KEYWORDS,
    ONE_CHAR_OPERATORS,
    PUNCTUATION,
    TWO_CHAR_OPERATORS,
    Lexer,
)
from compiler.stage0.arc0.source import SourceFile


ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / "spec" / "lexical-rules.md"
TASK_RECORD = ROOT / "docs" / "task-062-lexical-rules.md"
TASK_DEFINITION = "Write `spec/lexical-rules.md` with token definitions and examples."


def lex(source: str):
    diagnostics = DiagnosticBag()
    tokens = Lexer(SourceFile("Task062.Arc", source), diagnostics).tokenize()
    return tokens, diagnostics


class Task62LexicalRulesTests(unittest.TestCase):
    def test_authoritative_definition_and_required_sections_are_present(self):
        roadmap = (ROOT / "Arc.md").read_text(encoding="utf-8")
        record = RECORD.read_text(encoding="utf-8")
        task_record = TASK_RECORD.read_text(encoding="utf-8")
        self.assertIn(f"62. {TASK_DEFINITION}", roadmap)
        self.assertIn(TASK_DEFINITION, record)
        self.assertIn(TASK_DEFINITION, task_record)
        for heading in (
            "Token model",
            "Whitespace and comments",
            "Identifiers and keywords",
            "Operators and punctuation",
            "Numeric literal tokens",
            "String and character tokens",
            "Tokenization examples",
            "Source-span metadata",
            "Examples",
            "Invalid lexical forms",
            "Verification boundary",
        ):
            with self.subTest(heading=heading):
                self.assertIn(heading.lower(), record.lower())

    def test_record_defines_every_lexer_inventory_item(self):
        record = RECORD.read_text(encoding="utf-8")
        for token_kind in (
            "EOF",
            "IDENT",
            "KEYWORD",
            "INT",
            "FLOAT",
            "STRING",
            "CHAR",
            "DOC_COMMENT",
            "INVALID_NUMBER",
        ):
            with self.subTest(token_kind=token_kind):
                self.assertRegex(record, rf"\b{re.escape(token_kind)}\b")
        for spelling in sorted(TWO_CHAR_OPERATORS | ONE_CHAR_OPERATORS | PUNCTUATION, key=lambda value: (-len(value), value)):
            with self.subTest(spelling=spelling):
                self.assertIn(spelling, record)
        for word in sorted(KEYWORDS):
            with self.subTest(keyword=word):
                self.assertRegex(record, rf"(?<![A-Za-z0-9_]){re.escape(word)}(?![A-Za-z0-9_])")
        self.assertTrue(CONTEXTUAL_KEYWORDS <= KEYWORDS)

    def test_valid_examples_match_the_existing_lexer_and_retain_metadata(self):
        source = (
            "/// entry\n"
            "public int main() { var answer = 0x2A + 1_000; "
            "string text = r'not raw'; return answer; };"
        )
        # The canonical raw spelling is r"..."; keep the example source
        # focused on token boundaries and use a separate raw-string check.
        source = source.replace("r'not raw'", 'r"not raw"')
        tokens, diagnostics = lex(source)
        self.assertFalse(diagnostics.has_errors, [item.to_dict() for item in diagnostics.items])
        self.assertEqual(tokens[0].kind, "DOC_COMMENT")
        self.assertEqual(tokens[1].kind, "KEYWORD")
        self.assertEqual(tokens[1].lexeme, "public")
        hexadecimal = next(token for token in tokens if token.lexeme == "0x2A")
        self.assertEqual(hexadecimal.kind, "INT")
        self.assertEqual(hexadecimal.value, 42)
        self.assertEqual(hexadecimal.numeric_base, 16)
        decimal = next(token for token in tokens if token.lexeme == "1_000")
        self.assertEqual(decimal.kind, "INT")
        self.assertEqual(decimal.numeric_base, 10)
        self.assertEqual(tokens[-1].kind, "EOF")
        self.assertEqual(tokens[1].span.line, 2)
        self.assertEqual(tokens[1].span.column, 1)
        raw_tokens, raw_diagnostics = lex('r"\\n{value}"')
        self.assertFalse(raw_diagnostics.has_errors)
        self.assertEqual(raw_tokens[0].kind, "STRING")
        self.assertFalse(raw_tokens[0].interpolated)
        self.assertEqual(raw_tokens[0].value, r"\n{value}")

    def test_invalid_examples_preserve_stable_diagnostic_categories(self):
        cases = (
            ("0b102", "ARC109"),
            ("1__0", "ARC109"),
            ("1i7", "ARC110"),
            ('"unterminated', "ARC105"),
            ("'ab'", "ARC107"),
            ("/* unterminated", "ARC101"),
            ("@", "ARC100"),
        )
        for source, code in cases:
            with self.subTest(source=source):
                _, diagnostics = lex(source)
                self.assertTrue(diagnostics.has_errors)
                self.assertIn(code, {item.code for item in diagnostics.items})


if __name__ == "__main__":
    unittest.main()
