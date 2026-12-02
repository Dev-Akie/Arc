# SPDX-License-Identifier: Apache-2.0

"""Test-first contract checks for Global Task 87's complete token enum."""

from __future__ import annotations

import unittest
from pathlib import Path

from compiler.stage0.arc0.lexer import (
    KEYWORDS,
    ONE_CHAR_OPERATORS,
    PUNCTUATION,
    TWO_CHAR_OPERATORS,
    Lexer,
)
from compiler.stage0.arc0.source import SourceFile
from compiler.stage0.arc0.tokens import TokenKind


ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / "docs" / "task-087-token-enum.md"
ADR = ROOT / "decisions" / "0030-task-087-token-enum.md"

REQUIRED_DEFINITION = "Define the complete token enum from " + chr(96) + "Arc.ebnf" + chr(96) + "."

# This is an independent transcription of the token-producing terminals in
# spec/Arc.ebnf. Delimiters inside string/character literals are payload, not
# standalone token-stream entries.
GRAMMAR_TOKEN_SPELLINGS = frozenset(
    {
        "var",
        "const",
        "public",
        "private",
        "protected",
        "internal",
        "if",
        "else",
        "switch",
        "option",
        "default",
        "repeat",
        "each",
        "from",
        "to",
        "step",
        "in",
        "while",
        "do",
        "break",
        "continue",
        "return",
        "and",
        "or",
        "true",
        "false",
        "bool",
        "i8",
        "i16",
        "i32",
        "i64",
        "i128",
        "u8",
        "u16",
        "u32",
        "u64",
        "u128",
        "f32",
        "f64",
        "string",
        "int",
        "float",
        "char",
        "void",
        "=",
        "+=",
        "-=",
        "*=",
        "/=",
        "%=",
        "||",
        "&&",
        "|",
        "^",
        "&",
        "==",
        "!=",
        "<",
        "<=",
        ">",
        ">=",
        "<<",
        ">>",
        "+",
        "-",
        "*",
        "/",
        "%",
        "!",
        "~",
        "->",
        "(",
        ")",
        "[",
        "]",
        "{",
        "}",
        ";",
        ",",
        ".",
        ":",
    }
)


class Task87TokenEnumTests(unittest.TestCase):
    def test_authoritative_definition_and_records_exist(self):
        arc = (ROOT / "Arc.md").read_text(encoding="utf-8")
        self.assertIn("87. " + REQUIRED_DEFINITION, arc)
        self.assertTrue(RECORD.is_file())
        self.assertTrue(ADR.is_file())

        record = RECORD.read_text(encoding="utf-8")
        decision = ADR.read_text(encoding="utf-8")
        self.assertIn(REQUIRED_DEFINITION, record)
        self.assertIn(REQUIRED_DEFINITION, decision)
        self.assertIn("temporary Python Stage 0", record)
        self.assertIn("separate reference evaluator", record)
        self.assertIn("not native compilation", record)

    def test_enum_covers_every_token_producing_grammar_terminal(self):
        for spelling in sorted(GRAMMAR_TOKEN_SPELLINGS):
            with self.subTest(spelling=spelling):
                member = TokenKind.from_spelling(spelling)
                self.assertIsNotNone(member)
                self.assertEqual(member.value, spelling)

    def test_keyword_inventory_is_explicit_and_case_sensitive(self):
        self.assertEqual(set(TokenKind.keyword_spellings()), set(KEYWORDS))
        for spelling in KEYWORDS:
            with self.subTest(spelling=spelling):
                member = TokenKind.from_spelling(spelling)
                self.assertIsNotNone(member)
                self.assertTrue(member.is_keyword)
        self.assertIsNone(TokenKind.from_spelling("If"))

    def test_operator_and_punctuation_inventories_are_complete(self):
        enum_operators = set(TokenKind.operator_spellings())
        self.assertTrue(set(TWO_CHAR_OPERATORS) <= enum_operators)
        self.assertTrue({"<<", ">>"} <= enum_operators)
        self.assertEqual(set(ONE_CHAR_OPERATORS), {value for value in enum_operators if len(value) == 1})
        self.assertEqual(set(PUNCTUATION), set(TokenKind.punctuation_spellings()))

    def test_lexer_emits_enum_members_without_breaking_string_compatibility(self):
        tokens = Lexer(SourceFile("Task087.Arc", "public int main() { return 1 + 2; };")).tokenize()
        self.assertTrue(all(isinstance(token.kind, TokenKind) for token in tokens))
        self.assertEqual(tokens[0].kind, "KEYWORD")
        self.assertEqual(TokenKind.from_spelling(tokens[0].lexeme), TokenKind.PUBLIC)
        self.assertEqual(tokens[-1].kind, TokenKind.EOF)
        self.assertEqual(str(TokenKind.PLUS), "+")
        self.assertEqual(TokenKind.PLUS, "+")


if __name__ == "__main__":
    unittest.main()
