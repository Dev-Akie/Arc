# SPDX-License-Identifier: Apache-2.0

"""Public-seam tests for Global Task 90 identifier and keyword recognition."""

from __future__ import annotations

import unittest
from pathlib import Path

from compiler.stage0.arc0.diagnostics import DiagnosticBag
from compiler.stage0.arc0.lexer import KEYWORDS, Lexer
from compiler.stage0.arc0.source import SourceFile


ROOT = Path(__file__).resolve().parents[1]
ROADMAP = ROOT / "Arc.md"
RECORD = ROOT / "docs" / "task-090-identifiers-keywords.md"
DECISION = ROOT / "decisions" / "0033-task-090-identifiers-keywords.md"
POLICY = ROOT / "spec" / "identifier-policy.md"
LEXICAL_RULES = ROOT / "spec" / "lexical-rules.md"
TASK_DEFINITION = "Implement identifiers and case-sensitive keyword recognition."


def lex(text: str):
    source = SourceFile("Task090.Arc", text)
    diagnostics = DiagnosticBag()
    tokens = Lexer(source, diagnostics).tokenize()
    return source, tokens, diagnostics


class Task90IdentifierKeywordTests(unittest.TestCase):
    def test_authority_records_and_exact_definition_are_present(self):
        roadmap = ROADMAP.read_text(encoding="utf-8")
        self.assertIn("90. " + TASK_DEFINITION, roadmap)
        self.assertTrue(RECORD.is_file())
        self.assertTrue(DECISION.is_file())
        record = RECORD.read_text(encoding="utf-8")
        decision = DECISION.read_text(encoding="utf-8")
        for text in (record, decision):
            self.assertIn(TASK_DEFINITION, text)
            self.assertRegex(text, r"Status: (?:implemented_not_verified|verified)")
            self.assertIn("spec/identifier-policy.md", text)

    def test_ascii_identifiers_accept_valid_start_and_continuation_forms(self):
        _, tokens, diagnostics = lex("alpha alpha2 _cache2 MixedCase")

        self.assertFalse(diagnostics.has_errors, diagnostics.as_json())
        self.assertEqual(
            [(token.kind, token.lexeme, token.value) for token in tokens],
            [
                ("IDENT", "alpha", "alpha"),
                ("IDENT", "alpha2", "alpha2"),
                ("IDENT", "_cache2", "_cache2"),
                ("IDENT", "MixedCase", "MixedCase"),
                ("EOF", "", None),
            ],
        )

    def test_identifier_matching_is_case_sensitive(self):
        _, tokens, diagnostics = lex("answer Answer ANSWER")

        self.assertFalse(diagnostics.has_errors, diagnostics.as_json())
        self.assertEqual([token.kind for token in tokens[:-1]], ["IDENT", "IDENT", "IDENT"])
        self.assertEqual([token.value for token in tokens[:-1]], ["answer", "Answer", "ANSWER"])
        self.assertEqual(len({token.value for token in tokens[:-1]}), 3)

    def test_every_frozen_keyword_is_recognized_and_case_variants_are_identifiers(self):
        _, keyword_tokens, keyword_diagnostics = lex(" ".join(sorted(KEYWORDS)))

        self.assertFalse(keyword_diagnostics.has_errors, keyword_diagnostics.as_json())
        self.assertEqual([token.kind for token in keyword_tokens[:-1]], ["KEYWORD"] * len(KEYWORDS))
        self.assertEqual({token.lexeme for token in keyword_tokens[:-1]}, set(KEYWORDS))

        _, variant_tokens, variant_diagnostics = lex("If PUBLIC Return Option")
        self.assertFalse(variant_diagnostics.has_errors, variant_diagnostics.as_json())
        self.assertEqual([token.kind for token in variant_tokens[:-1]], ["IDENT"] * 4)

    def test_identifier_and_keyword_spans_preserve_line_and_column_positions(self):
        source, tokens, diagnostics = lex("\n  alpha\n\tBeta return")

        self.assertFalse(diagnostics.has_errors, diagnostics.as_json())
        alpha, beta, keyword, eof = tokens
        self.assertEqual((alpha.kind, alpha.lexeme), ("IDENT", "alpha"))
        self.assertEqual((alpha.span.line, alpha.span.column), (2, 3))
        self.assertEqual((alpha.span.start, alpha.span.end), (3, 8))
        self.assertEqual((beta.kind, beta.lexeme), ("IDENT", "Beta"))
        self.assertEqual((beta.span.line, beta.span.column), (3, 2))
        self.assertEqual((keyword.kind, keyword.lexeme), ("KEYWORD", "return"))
        self.assertEqual((keyword.span.line, keyword.span.column), (3, 7))
        self.assertEqual(eof.span.start, len(source.text))


if __name__ == "__main__":
    unittest.main()
