# SPDX-License-Identifier: Apache-2.0

"""Public-seam tests for Global Task 89 comment scanning."""

from __future__ import annotations

import unittest
from pathlib import Path

from compiler.stage0.arc0.diagnostics import DiagnosticBag
from compiler.stage0.arc0.lexer import Lexer
from compiler.stage0.arc0.source import SourceFile


ROOT = Path(__file__).resolve().parents[1]
ROADMAP = ROOT / "Arc.md"
RECORD = ROOT / "docs" / "task-089-comments.md"
DECISION = ROOT / "decisions" / "0032-task-089-comments.md"
POLICY = ROOT / "spec" / "comment-policy.md"
TASK_DEFINITION = "Implement single-line comments and block comments, including unterminated-comment diagnostics."


def lex(text: str):
    source = SourceFile("Task089.Arc", text)
    diagnostics = DiagnosticBag()
    tokens = Lexer(source, diagnostics).tokenize()
    return source, tokens, diagnostics


def signature(tokens):
    return [(token.kind, token.lexeme) for token in tokens]


class Task89CommentTests(unittest.TestCase):
    def test_authority_records_and_exact_definition_are_present(self):
        roadmap = ROADMAP.read_text(encoding="utf-8")
        self.assertIn("89. " + TASK_DEFINITION, roadmap)
        self.assertTrue(RECORD.is_file())
        self.assertTrue(DECISION.is_file())
        record = RECORD.read_text(encoding="utf-8")
        decision = DECISION.read_text(encoding="utf-8")
        for text in (record, decision):
            self.assertIn(TASK_DEFINITION, text)
            self.assertRegex(text, r"Status: (?:implemented_not_verified|verified)")
            self.assertIn("spec/comment-policy.md", text)

    def test_single_line_comments_end_at_lf_or_eof_and_preserve_next_position(self):
        source, tokens, diagnostics = lex("return 0; // through LF\nreturn 1; // through EOF")
        _, without_comments, without_diagnostics = lex("return 0;\nreturn 1;")

        self.assertFalse(diagnostics.has_errors, diagnostics.as_json())
        self.assertFalse(without_diagnostics.has_errors, without_diagnostics.as_json())
        self.assertEqual(signature(tokens), signature(without_comments))
        second_return = tokens[3]
        self.assertEqual(second_return.lexeme, "return")
        self.assertEqual((second_return.span.line, second_return.span.column), (2, 1))
        self.assertEqual(tokens[-1].span.end, len(source.text))

    def test_block_comments_span_lines_and_close_at_the_first_delimiter(self):
        source, tokens, diagnostics = lex("return /* outer\n inner /* marker */ 1; /* tail */;")

        self.assertFalse(diagnostics.has_errors, diagnostics.as_json())
        self.assertEqual(
            signature(tokens),
            [("KEYWORD", "return"), ("INT", "1"), (";", ";"), (";", ";"), ("EOF", "")],
        )
        self.assertEqual(tokens[1].span.line, 2)
        self.assertEqual(tokens[1].span.column, 21)
        self.assertEqual(source.text[tokens[1].span.start:tokens[1].span.end], "1")

    def test_comment_markers_inside_literals_are_literal_text(self):
        _, tokens, diagnostics = lex('string s = "/* not a comment */ // still"; char c = \'/\';')

        self.assertFalse(diagnostics.has_errors, diagnostics.as_json())
        string_token = next(token for token in tokens if token.kind == "STRING")
        char_token = next(token for token in tokens if token.kind == "CHAR")
        self.assertEqual(string_token.value, "/* not a comment */ // still")
        self.assertEqual(char_token.value, "/")

    def test_unterminated_block_comments_report_arc101_at_the_opening_delimiter(self):
        source, tokens, diagnostics = lex("return /* never closes")

        self.assertEqual(tokens[-1].kind, "EOF")
        self.assertTrue(diagnostics.has_errors, diagnostics.as_json())
        self.assertEqual(len(diagnostics.items), 1)
        diagnostic = diagnostics.items[0]
        self.assertEqual(diagnostic.code, "ARC101")
        self.assertEqual((diagnostic.span.line, diagnostic.span.column), (1, 8))
        self.assertEqual((diagnostic.span.start, diagnostic.span.end), (7, len(source.text)))


if __name__ == "__main__":
    unittest.main()
