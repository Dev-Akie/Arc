# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import unittest
from pathlib import Path

from compiler.stage0.arc0.diagnostics import DiagnosticBag
from compiler.stage0.arc0.lexer import Lexer
from compiler.stage0.arc0.source import SourceFile


ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / "docs" / "task-092-string-literals.md"
SPEC = ROOT / "spec" / "string-policy.md"
TASK_DEFINITION = (
    "Implement string literals, escape sequences, invalid escape diagnostics, "
    "and unterminated-string diagnostics."
)


def lex_one(source: str):
    diagnostics = DiagnosticBag()
    tokens = Lexer(SourceFile("<task-092>", source), diagnostics).tokenize()
    return tokens[0], diagnostics


class Task92StringLiteralTests(unittest.TestCase):
    def test_authority_record_preserves_the_exact_task_boundary(self):
        self.assertIn(f"92. {TASK_DEFINITION}", (ROOT / "Arc.md").read_text(encoding="utf-8"))
        self.assertTrue(RECORD.is_file())
        self.assertTrue(SPEC.is_file())
        record = RECORD.read_text(encoding="utf-8")
        self.assertIn(TASK_DEFINITION, record)
        self.assertIn("Status: implemented_not_verified", record)
        self.assertIn("string-policy.md", record)

    def test_normal_strings_decode_the_frozen_escape_set(self):
        token, diagnostics = lex_one('"A\\n\\r\\t\\\\\\\"\\u{1F600}"')
        self.assertFalse(diagnostics.has_errors, [item.to_dict() for item in diagnostics.items])
        self.assertEqual(token.kind, "STRING")
        self.assertEqual(token.value, 'A\n\r\t\\"😀')
        self.assertTrue(token.interpolated)

    def test_raw_strings_preserve_backslashes_and_braces(self):
        token, diagnostics = lex_one(r'r"C:\Arc\{name}\n"')
        self.assertFalse(diagnostics.has_errors, [item.to_dict() for item in diagnostics.items])
        self.assertEqual(token.kind, "STRING")
        self.assertEqual(token.value, r"C:\Arc\{name}\n")
        self.assertFalse(token.interpolated)

    def test_invalid_simple_and_unicode_escapes_have_stable_diagnostics(self):
        for source, code in (
            ('"bad\\q"', "ARC104"),
            ('"bad\\u{}"', "ARC103"),
            ('"bad\\u{D800}"', "ARC103"),
            ('"bad\\u{110000}"', "ARC103"),
        ):
            with self.subTest(source=source):
                _, diagnostics = lex_one(source)
                self.assertTrue(diagnostics.has_errors)
                self.assertEqual(diagnostics.items[0].code, code)

    def test_newline_and_eof_without_a_closing_quote_report_unterminated_string(self):
        _, newline_diagnostics = lex_one('"line\nnext')
        self.assertEqual(
            [item.code for item in newline_diagnostics.items],
            ["ARC102", "ARC105"],
        )
        _, eof_diagnostics = lex_one('"not closed')
        self.assertEqual([item.code for item in eof_diagnostics.items], ["ARC105"])

    def test_escaped_quote_and_backslash_remain_one_string_token(self):
        token, diagnostics = lex_one('"quote: \\\" and slash: \\\\"')
        self.assertFalse(diagnostics.has_errors, [item.to_dict() for item in diagnostics.items])
        self.assertEqual(token.kind, "STRING")
        self.assertEqual(token.value, 'quote: " and slash: \\')
        self.assertEqual(token.lexeme, '"quote: \\\" and slash: \\\\"')


if __name__ == "__main__":
    unittest.main()
