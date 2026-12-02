# SPDX-License-Identifier: Apache-2.0

"""Public-seam tests for Global Task 88 whitespace and newline scanning."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from compiler.stage0.arc0.diagnostics import DiagnosticBag
from compiler.stage0.arc0.lexer import Lexer
from compiler.stage0.arc0.source import SourceFile, load_source_file


ROOT = Path(__file__).resolve().parents[1]
ROADMAP = ROOT / "Arc.md"
RECORD = ROOT / "docs" / "task-088-whitespace-newlines.md"
DECISION = ROOT / "decisions" / "0031-task-088-whitespace-newlines.md"
TASK_DEFINITION = "Implement whitespace and newline scanning while preserving source positions."


def lex(source: SourceFile):
    diagnostics = DiagnosticBag()
    tokens = Lexer(source, diagnostics).tokenize()
    return tokens, diagnostics


class Task88WhitespaceAndNewlineTests(unittest.TestCase):
    def test_authority_record_and_exact_definition_are_present(self):
        roadmap = ROADMAP.read_text(encoding="utf-8")
        self.assertIn("88. " + TASK_DEFINITION, roadmap)
        self.assertTrue(RECORD.is_file())
        self.assertTrue(DECISION.is_file())
        record = RECORD.read_text(encoding="utf-8")
        decision = DECISION.read_text(encoding="utf-8")
        for text in (record, decision):
            self.assertIn(TASK_DEFINITION, text)
            self.assertRegex(text, r"Status: (?:implemented_not_verified|verified)")

    def test_spaces_tabs_and_multiple_lf_are_ignored_without_losing_positions(self):
        source = SourceFile("whitespace.Arc", " \t\n\n  return 0;")
        tokens, diagnostics = lex(source)

        self.assertFalse(diagnostics.has_errors, diagnostics.as_json())
        self.assertEqual([token.lexeme for token in tokens], ["return", "0", ";", ""])
        return_token, number_token, semicolon, eof = tokens
        self.assertEqual((return_token.span.line, return_token.span.column), (3, 3))
        self.assertEqual((return_token.span.start, return_token.span.end), (6, 12))
        self.assertEqual((number_token.span.line, number_token.span.column), (3, 10))
        self.assertEqual((semicolon.span.line, semicolon.span.column), (3, 11))
        self.assertEqual((eof.span.line, eof.span.column), (3, 12))
        self.assertEqual(eof.span.start, len(source.text))

    def test_loader_normalizes_crlf_before_lexing_and_keeps_line_positions(self):
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / "crlf.Arc"
            path.write_bytes(b" \t\r\n\r\nreturn 0;")

            source = load_source_file(path)
            tokens, diagnostics = lex(source)

        self.assertEqual(source.text, " \t\n\nreturn 0;")
        self.assertFalse(diagnostics.has_errors, diagnostics.as_json())
        return_token = tokens[0]
        self.assertEqual(return_token.lexeme, "return")
        self.assertEqual((return_token.span.line, return_token.span.column), (3, 1))
        self.assertEqual(return_token.span.start, 4)
        self.assertEqual(source.line_starts, (0, 3, 4))

    def test_trailing_whitespace_places_eof_at_the_first_column_of_the_next_line(self):
        source = SourceFile("trailing.Arc", "return 0;  \t\n\n")
        tokens, diagnostics = lex(source)

        self.assertFalse(diagnostics.has_errors, diagnostics.as_json())
        eof = tokens[-1]
        self.assertEqual(eof.lexeme, "")
        self.assertEqual((eof.span.line, eof.span.column), (3, 1))
        self.assertEqual((eof.span.start, eof.span.end), (len(source.text), len(source.text)))


if __name__ == "__main__":
    unittest.main()
