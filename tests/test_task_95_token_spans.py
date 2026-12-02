# SPDX-License-Identifier: Apache-2.0

"""Test-first verification for Global Task 95 token spans and source mapping."""

from __future__ import annotations

import unittest
from pathlib import Path

from compiler.stage0.arc0.diagnostics import DiagnosticBag
from compiler.stage0.arc0.lexer import Lexer
from compiler.stage0.arc0.source import SourceFile


ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / "docs" / "task-095-token-spans.md"
TASK_DEFINITION = "Implement token spans and a lossless or sufficiently precise source mapping for every token."


def lex(source: SourceFile):
    diagnostics = DiagnosticBag()
    tokens = Lexer(source, diagnostics).tokenize()
    return tokens, diagnostics


class Task95TokenSpanTests(unittest.TestCase):
    def test_authority_record_preserves_the_exact_task_boundary(self):
        roadmap = (ROOT / "Arc.md").read_text(encoding="utf-8")
        self.assertIn(f"95. {TASK_DEFINITION}", roadmap)
        self.assertTrue(RECORD.is_file())
        record = RECORD.read_text(encoding="utf-8")
        self.assertIn(TASK_DEFINITION, record)
        self.assertIn("Status: implemented_not_verified", record)
        self.assertIn("lossless", record.lower())
        self.assertIn("byte", record.lower())

    def test_every_emitted_token_round_trips_through_character_and_utf8_spans(self):
        source = SourceFile(
            "Task095.Arc",
            '/// π\npublic int main() { var value = 0x2A << 1; value += 1; "é"; \'β\'; }; (){}[];,.?:',
        )
        tokens, diagnostics = lex(source)
        self.assertFalse(diagnostics.has_errors, [item.to_dict() for item in diagnostics.items])
        self.assertGreater(len(tokens), 1)

        encoded = source.text.encode("utf-8")
        previous_end = 0
        for token in tokens:
            span = token.span
            self.assertIs(span.source, source)
            self.assertGreaterEqual(span.start, previous_end)
            self.assertLessEqual(span.start, span.end)
            self.assertEqual(span.lexeme, token.lexeme)
            self.assertEqual(source.text[span.start:span.end], token.lexeme)
            self.assertEqual(encoded[span.start_byte:span.end_byte].decode("utf-8"), token.lexeme)
            self.assertEqual((span.line, span.column), source.line_column_at(span.start))
            self.assertEqual((span.display_end_line, span.display_end_column), source.line_column_at(span.end))
            self.assertEqual(span.end_byte - span.start_byte, len(token.lexeme.encode("utf-8")))
            previous_end = span.end

        kinds = {str(token.kind) for token in tokens}
        for required in {"DOC_COMMENT", "KEYWORD", "IDENT", "INT", "STRING", "CHAR", "<<", ";", "EOF"}:
            self.assertIn(required, kinds)

    def test_multiline_and_multibyte_tokens_keep_line_columns_and_byte_boundaries(self):
        source = SourceFile("unicode.Arc", '/// é\n  "β"\n  value >> 1')
        tokens, diagnostics = lex(source)
        self.assertFalse(diagnostics.has_errors, [item.to_dict() for item in diagnostics.items])

        string_token = next(token for token in tokens if token.kind == "STRING")
        shift_token = next(token for token in tokens if token.lexeme == ">>")
        self.assertEqual((string_token.span.line, string_token.span.column), (2, 3))
        self.assertEqual((shift_token.span.line, shift_token.span.column), (3, 9))
        self.assertEqual(string_token.span.source.text[string_token.span.start:string_token.span.end], '"β"')
        self.assertEqual(string_token.span.start_byte, len("/// é\n  ".encode("utf-8")))
        self.assertEqual(string_token.span.end_byte - string_token.span.start_byte, len('"β"'.encode("utf-8")))

    def test_eof_is_a_zero_width_token_at_the_exact_source_boundary(self):
        source = SourceFile("eof.Arc", "/// é\n")
        tokens, diagnostics = lex(source)
        self.assertFalse(diagnostics.has_errors)
        eof = tokens[-1]
        self.assertEqual(eof.kind, "EOF")
        self.assertEqual(eof.lexeme, "")
        self.assertEqual(eof.span.start, eof.span.end)
        self.assertEqual(eof.span.start_byte, eof.span.end_byte)
        self.assertEqual((eof.span.line, eof.span.column), source.line_column_at(len(source.text)))
        self.assertEqual((eof.span.display_end_line, eof.span.display_end_column), source.line_column_at(len(source.text)))

    def test_token_span_byte_lengths_match_each_exact_lexeme(self):
        source = SourceFile("lengths.Arc", '"é" + "β";')
        tokens, diagnostics = lex(source)
        self.assertFalse(diagnostics.has_errors, [item.to_dict() for item in diagnostics.items])
        for token in tokens:
            self.assertEqual(token.span.end - token.span.start, len(token.lexeme))
            self.assertEqual(
                token.span.end_byte - token.span.start_byte,
                len(token.lexeme.encode("utf-8")),
            )


if __name__ == "__main__":
    unittest.main()
