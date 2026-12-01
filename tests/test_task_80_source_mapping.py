# SPDX-License-Identifier: Apache-2.0

"""Test-first verification for Global Task 80 source mapping."""

from __future__ import annotations

import unittest
from pathlib import Path

from compiler.stage0.arc0.lexer import Lexer
from compiler.stage0.arc0.source import SourceFile, SourceSpan, make_span


ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / "docs" / "task-080-source-mapping.md"
ADR = ROOT / "decisions" / "0023-task-080-source-mapping.md"
TASK_DEFINITION = "Implement source file identity, line/column tracking, byte offsets, and source-span data structures."


class Task80SourceMappingTests(unittest.TestCase):
    def test_authority_and_task_artifacts_exist(self):
        arc = (ROOT / "Arc.md").read_text(encoding="utf-8")
        self.assertIn("80. " + TASK_DEFINITION, arc)
        self.assertTrue(RECORD.is_file())
        self.assertTrue(ADR.is_file())
        record = RECORD.read_text(encoding="utf-8")
        self.assertIn("Status: implemented_not_verified", record)
        self.assertIn(TASK_DEFINITION, record)

    def test_source_identity_and_line_maps_use_utf8_byte_offsets(self):
        source = SourceFile("memory.Arc", "aé\nβ\n")

        self.assertEqual(source.identity, "memory.Arc")
        self.assertEqual(source.line_starts, (0, 3, 5))
        self.assertEqual(source.byte_line_starts, (0, 4, 7))
        self.assertEqual(source.line_column_at(0), (1, 1))
        self.assertEqual(source.line_column_at(3), (2, 1))
        self.assertEqual(source.byte_offset_at(2), 3)
        self.assertEqual(source.byte_offset_at(3), 4)
        self.assertEqual(source.char_offset_at_byte(3), 2)
        with self.assertRaises(ValueError):
            source.char_offset_at_byte(2)

    def test_source_span_preserves_character_indices_and_exposes_byte_offsets(self):
        source = SourceFile("span.Arc", "aé\nβ")
        span = make_span(source, 1, 4, 1, 2)

        self.assertIsInstance(span, SourceSpan)
        self.assertEqual(span.lexeme, "é\nβ")
        self.assertEqual((span.start, span.end), (1, 4))
        self.assertEqual((span.start_byte, span.end_byte), (1, 6))
        self.assertEqual((span.line, span.column), (1, 2))
        self.assertEqual((span.display_end_line, span.display_end_column), (2, 2))
        self.assertEqual((span.start_byte_offset, span.end_byte_offset), (1, 6))

    def test_lexer_spans_report_line_columns_and_utf8_byte_boundaries(self):
        source = SourceFile("tokens.Arc", 'print("é");\nreturn 0;')
        tokens = Lexer(source).tokenize()
        string_token = next(token for token in tokens if token.kind == "STRING")

        self.assertEqual(string_token.lexeme, '"é"')
        self.assertEqual((string_token.span.line, string_token.span.column), (1, 7))
        self.assertEqual(string_token.span.lexeme, '"é"')
        self.assertEqual(
            string_token.span.end_byte - string_token.span.start_byte,
            len(string_token.lexeme.encode("utf-8")),
        )

    def test_source_mapping_rejects_out_of_range_offsets(self):
        source = SourceFile("bounds.Arc", "é")

        with self.assertRaises(ValueError):
            source.byte_offset_at(-1)
        with self.assertRaises(ValueError):
            source.byte_offset_at(len(source.text) + 1)
        with self.assertRaises(ValueError):
            source.char_offset_at_byte(1)
        with self.assertRaises(ValueError):
            source.char_offset_at_byte(len(source.text.encode("utf-8")) + 1)


if __name__ == "__main__":
    unittest.main()
