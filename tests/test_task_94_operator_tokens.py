# SPDX-License-Identifier: Apache-2.0

"""Test-first verification for Global Task 94's Arc 0.1 operator tokens."""

from __future__ import annotations

import unittest
from pathlib import Path

from compiler.stage0.arc0 import operator_policy
from compiler.stage0.arc0.diagnostics import DiagnosticBag
from compiler.stage0.arc0.lexer import Lexer
from compiler.stage0.arc0.source import SourceFile


ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / "docs" / "task-094-operator-tokens.md"
TASK_DEFINITION = (
    "Implement all arithmetic, comparison, logical, bitwise, shift, assignment, "
    "and compound-assignment tokens selected for 0.1."
)


def lex(source: str):
    diagnostics = DiagnosticBag()
    tokens = Lexer(SourceFile("Task094.Arc", source), diagnostics).tokenize()
    return tokens, diagnostics


class Task94OperatorTokenTests(unittest.TestCase):
    def test_authority_record_preserves_the_exact_task_boundary(self):
        roadmap = (ROOT / "Arc.md").read_text(encoding="utf-8")
        self.assertIn(f"94. {TASK_DEFINITION}", roadmap)
        self.assertTrue(RECORD.is_file())
        record = RECORD.read_text(encoding="utf-8")
        self.assertIn(TASK_DEFINITION, record)
        self.assertIn("Status: implemented_not_verified", record)
        self.assertIn("shift", record.lower())
        self.assertIn("compound-assignment", record.lower())

    def test_every_selected_symbolic_operator_is_emitted_as_one_exact_token(self):
        symbolic = tuple(
            sorted(operator_policy.ARC_01_SELECTED_OPERATORS - operator_policy.ARC_01_LOGICAL_ALIASES,
                   key=lambda spelling: (-len(spelling), spelling))
        )
        tokens, diagnostics = lex(" ".join(symbolic))
        self.assertFalse(diagnostics.has_errors, [item.to_dict() for item in diagnostics.items])
        self.assertEqual([token.kind for token in tokens[:-1]], list(symbolic))
        self.assertEqual([token.lexeme for token in tokens[:-1]], list(symbolic))

    def test_logical_word_aliases_remain_case_sensitive_keywords(self):
        tokens, diagnostics = lex("and or And Or")
        self.assertFalse(diagnostics.has_errors, [item.to_dict() for item in diagnostics.items])
        self.assertEqual([token.kind for token in tokens[:-1]], ["KEYWORD", "KEYWORD", "IDENT", "IDENT"])
        self.assertEqual([token.lexeme for token in tokens[:-1]], ["and", "or", "And", "Or"])

    def test_longest_match_keeps_shifts_and_compound_forms_intact(self):
        source = "left<<right >> amount += delta == other && ready | mask ^ bit & flag"
        tokens, diagnostics = lex(source)
        self.assertFalse(diagnostics.has_errors, [item.to_dict() for item in diagnostics.items])
        self.assertEqual(
            [token.lexeme for token in tokens[:-1]],
            ["left", "<<", "right", ">>", "amount", "+=", "delta", "==", "other", "&&", "ready", "|", "mask", "^", "bit", "&", "flag"],
        )

    def test_operator_characters_inside_literals_and_comments_keep_their_seams(self):
        tokens, diagnostics = lex('r"<< += && | ^ ~ >>" // << += && | ^ ~ >>\n')
        self.assertFalse(diagnostics.has_errors, [item.to_dict() for item in diagnostics.items])
        self.assertEqual([token.kind for token in tokens], ["STRING", "EOF"])
        self.assertEqual(tokens[0].value, r"<< += && | ^ ~ >>")


if __name__ == "__main__":
    unittest.main()
