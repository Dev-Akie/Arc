# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import unittest
from pathlib import Path

from compiler.stage0.arc0.diagnostics import DiagnosticBag
from compiler.stage0.arc0.lexer import Lexer
from compiler.stage0.arc0.source import SourceFile


ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / "docs" / "task-091-numeric-literals.md"
SPEC = ROOT / "spec" / "numeric-literal-policy.md"
TASK_DEFINITION = (
    "Implement numeric literals: decimal integers, other approved bases, "
    "floating-point numbers, exponents, and suffixes."
)


def lex(source: str):
    diagnostics = DiagnosticBag()
    tokens = Lexer(SourceFile("<task-091>", source), diagnostics).tokenize()
    return tokens, diagnostics


class Task91NumericLiteralTests(unittest.TestCase):
    def test_authority_record_preserves_the_exact_task_boundary(self):
        self.assertIn(f"91. {TASK_DEFINITION}", (ROOT / "Arc.md").read_text(encoding="utf-8"))
        self.assertTrue(RECORD.is_file())
        self.assertTrue(SPEC.is_file())
        record = RECORD.read_text(encoding="utf-8")
        self.assertIn(TASK_DEFINITION, record)
        self.assertIn("Status: implemented_not_verified", record)
        self.assertIn("numeric-literal-policy.md", record)

    def test_decimal_integers_approved_bases_and_separators_have_values(self):
        tokens, diagnostics = lex("0123 0b1010 0o755 0xFF 1_000_000")
        self.assertFalse(diagnostics.has_errors, [item.to_dict() for item in diagnostics.items])
        self.assertEqual(
            [
                (token.kind, token.value, token.numeric_base, token.numeric_suffix)
                for token in tokens[:-1]
            ],
            [
                ("INT", 123, 10, None),
                ("INT", 10, 2, None),
                ("INT", 493, 8, None),
                ("INT", 255, 16, None),
                ("INT", 1_000_000, 10, None),
            ],
        )

    def test_decimal_floats_exponents_and_fraction_separators_have_values(self):
        tokens, diagnostics = lex(".5 1. 1.25e-4 1e3 1E+3 1_000.25_0e-3")
        self.assertFalse(diagnostics.has_errors, [item.to_dict() for item in diagnostics.items])
        self.assertEqual([token.kind for token in tokens[:-1]], ["FLOAT"] * 6)
        for token, expected in zip(
            tokens[:-1],
            (0.5, 1.0, 0.000125, 1000.0, 1000.0, 1.00025),
        ):
            self.assertAlmostEqual(token.value, expected)
            self.assertEqual(token.numeric_base, 10)
            self.assertIsNone(token.numeric_suffix)

    def test_approved_suffixes_are_recognized_and_preserved(self):
        source = "1i8 2i16 3i32 4i64 5i128 6u8 7u16 8u32 9u64 10u128 1f32 2f64 0xFFu8"
        tokens, diagnostics = lex(source)
        self.assertFalse(diagnostics.has_errors, [item.to_dict() for item in diagnostics.items])
        numeric = tokens[:-1]
        self.assertEqual(
            [token.numeric_suffix for token in numeric],
            ["i8", "i16", "i32", "i64", "i128", "u8", "u16", "u32", "u64", "u128", "f32", "f64", "u8"],
        )
        self.assertEqual([token.kind for token in numeric[:10]], ["INT"] * 10)
        self.assertEqual([token.kind for token in numeric[10:12]], ["FLOAT", "FLOAT"])
        self.assertEqual(numeric[-1].value, 255)
        self.assertEqual(numeric[-1].numeric_base, 16)

    def test_unary_sign_is_separate_from_numeric_literal(self):
        tokens, diagnostics = lex("-0x2A + 1")
        self.assertFalse(diagnostics.has_errors, [item.to_dict() for item in diagnostics.items])
        self.assertEqual([token.kind for token in tokens[:-1]], ["-", "INT", "+", "INT"])
        self.assertEqual(tokens[1].lexeme, "0x2A")
        self.assertEqual(tokens[1].value, 42)

    def test_malformed_candidates_are_not_silently_split(self):
        for source, code in (
            ("0x", "ARC109"),
            ("0b102", "ARC109"),
            ("0o8", "ARC109"),
            ("0x_FF", "ARC109"),
            ("1__0", "ARC109"),
            ("1e_3", "ARC109"),
            ("1.0u8", "ARC110"),
            ("1i7", "ARC110"),
        ):
            with self.subTest(source=source):
                tokens, diagnostics = lex(source)
                self.assertTrue(diagnostics.has_errors)
                self.assertEqual(diagnostics.items[0].code, code)
                self.assertEqual(tokens[0].kind, "INVALID_NUMBER")
                self.assertEqual(tokens[0].lexeme, source)
                self.assertEqual(tokens[1].kind, "EOF")


if __name__ == "__main__":
    unittest.main()
