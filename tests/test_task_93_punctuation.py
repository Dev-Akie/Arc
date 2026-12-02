# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import unittest
from pathlib import Path

from compiler.stage0.arc0.diagnostics import DiagnosticBag
from compiler.stage0.arc0.lexer import Lexer
from compiler.stage0.arc0.source import SourceFile


ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / "docs" / "task-093-punctuation.md"
LEXICAL_RULES = ROOT / "spec" / "lexical-rules.md"
TASK_DEFINITION = "Implement all punctuation and grouping symbols."
PUNCTUATION = ("(", ")", "{", "}", "[", "]", ";", ",", ".", ":", "?")


def lex(source: str):
    diagnostics = DiagnosticBag()
    tokens = Lexer(SourceFile("<task-093>", source), diagnostics).tokenize()
    return tokens, diagnostics


class Task93PunctuationTests(unittest.TestCase):
    def test_authority_record_preserves_the_exact_task_boundary(self):
        self.assertIn(f"93. {TASK_DEFINITION}", (ROOT / "Arc.md").read_text(encoding="utf-8"))
        self.assertTrue(RECORD.is_file())
        self.assertTrue(LEXICAL_RULES.is_file())
        record = RECORD.read_text(encoding="utf-8")
        self.assertIn(TASK_DEFINITION, record)
        self.assertIn("Status: implemented_not_verified", record)
        self.assertIn("grouping", record.lower())

    def test_every_frozen_punctuation_spelling_is_emitted_as_itself(self):
        tokens, diagnostics = lex(" ".join(PUNCTUATION))
        self.assertFalse(diagnostics.has_errors, [item.to_dict() for item in diagnostics.items])
        self.assertEqual([token.kind for token in tokens[:-1]], list(PUNCTUATION))
        self.assertEqual([token.lexeme for token in tokens[:-1]], list(PUNCTUATION))

    def test_grouping_symbols_preserve_line_and_column_positions(self):
        tokens, diagnostics = lex("(\n  [value]\n)")
        self.assertFalse(diagnostics.has_errors, [item.to_dict() for item in diagnostics.items])
        punctuation = [token for token in tokens if token.kind in {"(", "[", "]", ")"}]
        self.assertEqual(
            [(token.lexeme, token.span.line, token.span.column) for token in punctuation],
            [("(", 1, 1), ("[", 2, 3), ("]", 2, 9), (")", 3, 1)],
        )

    def test_member_dot_is_punctuation_but_decimal_point_stays_numeric(self):
        tokens, diagnostics = lex("value.field .5")
        self.assertFalse(diagnostics.has_errors, [item.to_dict() for item in diagnostics.items])
        self.assertEqual([token.kind for token in tokens[:-1]], ["IDENT", ".", "IDENT", "FLOAT"])
        self.assertEqual([token.lexeme for token in tokens[:-1]], ["value", ".", "field", ".5"])

    def test_punctuation_inside_literals_and_comments_does_not_escape_their_seams(self):
        tokens, diagnostics = lex('r"{}[];,.?" // {} [] ; , . : ?\n')
        self.assertFalse(diagnostics.has_errors, [item.to_dict() for item in diagnostics.items])
        self.assertEqual([token.kind for token in tokens], ["STRING", "EOF"])
        self.assertEqual(tokens[0].value, "{}[];,.?")


if __name__ == "__main__":
    unittest.main()
