# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import unittest
from pathlib import Path

from compiler.stage0.arc0.diagnostics import DiagnosticBag
from compiler.stage0.arc0.lexer import (
    CONTEXTUAL_KEYWORDS,
    KEYWORDS,
    RESERVED_WORDS,
    Lexer,
)
from compiler.stage0.arc0.pipeline import compile_source
from compiler.stage0.arc0.source import SourceFile


ROOT = Path(__file__).resolve().parents[1]
POLICY = ROOT / "docs" / "task-035-identifier-policy.md"
SPEC_POLICY = ROOT / "spec" / "identifier-policy.md"
TASK_DEFINITION = "Freeze identifier start/continuation rules, Unicode identifier policy, reserved words, contextual keywords, and naming conventions."


EXPECTED_RESERVED_WORDS = {
    "var", "const", "type", "record", "struct", "class", "enum", "interface", "trait", "property",
    "public", "private", "protected", "internal", "static", "virtual", "abstract", "final",
    "extends", "implements", "new", "this", "super", "as", "is",
    "if", "else", "switch", "repeat", "while", "do", "break", "continue", "return",
    "throw", "try", "catch", "finally", "defer", "guard", "using", "assert",
    "async", "await", "spawn", "yield", "move", "borrow", "mut", "unsafe", "throws", "extern",
    "import", "export", "namespace", "package",
    "true", "false", "null", "void", "and", "or", "not",
    # This is intentionally reserved for the stable obsolete-syntax diagnostic.
    "function",
}

EXPECTED_CONTEXTUAL_KEYWORDS = {"option", "default", "each", "from", "to", "step", "in"}


def token_signature(text: str) -> list[tuple[str, str]]:
    diagnostics = DiagnosticBag()
    tokens = Lexer(SourceFile("<identifier-policy>", text), diagnostics).tokenize()
    if diagnostics.has_errors:
        raise AssertionError([item.to_dict() for item in diagnostics.items])
    return [(token.kind, token.lexeme) for token in tokens]


class Task35IdentifierPolicyTests(unittest.TestCase):
    def test_authoritative_definition_and_policy_cover_every_required_topic(self):
        self.assertIn(f"35. {TASK_DEFINITION}", (ROOT / "Arc.md").read_text(encoding="utf-8"))
        policy = POLICY.read_text(encoding="utf-8").lower()
        spec = SPEC_POLICY.read_text(encoding="utf-8").lower()
        for text in (policy, spec):
            self.assertIn(TASK_DEFINITION.lower(), text)
            for term in (
                "identifier start",
                "identifier continuation",
                "ascii-only",
                "unicode",
                "case-sensitive",
                "reserved words",
                "contextual keywords",
                "naming conventions",
                "camelcase",
                "pascalcase",
                "backtick",
            ):
                with self.subTest(term=term):
                    self.assertIn(term, text)

    def test_frozen_ascii_identifier_boundaries_and_case_sensitivity(self):
        source = "userName UserName USERNAME _private value2"
        self.assertEqual(
            token_signature(source),
            [
                ("IDENT", "userName"),
                ("IDENT", "UserName"),
                ("IDENT", "USERNAME"),
                ("IDENT", "_private"),
                ("IDENT", "value2"),
                ("EOF", ""),
            ],
        )
        self.assertEqual(token_signature("9lives"), [("INT", "9"), ("IDENT", "lives"), ("EOF", "")])

    def test_unicode_identifiers_are_rejected_without_normalization(self):
        for source in ("éclair = 1;", "a\u0301 = 1;"):
            with self.subTest(source=source):
                diagnostics = DiagnosticBag()
                Lexer(SourceFile("Unicode.Arc", source), diagnostics).tokenize()
                self.assertTrue(diagnostics.has_errors)
                self.assertEqual(diagnostics.items[0].code, "ARC100")
                self.assertIn("unexpected character", diagnostics.items[0].message)

    def test_reserved_and_contextual_keyword_inventories_are_exact(self):
        self.assertEqual(set(RESERVED_WORDS), EXPECTED_RESERVED_WORDS)
        self.assertEqual(set(CONTEXTUAL_KEYWORDS), EXPECTED_CONTEXTUAL_KEYWORDS)
        self.assertEqual(set(KEYWORDS), EXPECTED_RESERVED_WORDS | EXPECTED_CONTEXTUAL_KEYWORDS)
        signatures = token_signature("if option default each from to step in")[:-1]
        self.assertTrue(all(kind == "KEYWORD" for kind, _ in signatures))

    def test_contextual_and_future_domain_words_are_not_general_identifiers(self):
        self.assertEqual(
            token_signature("method constructor case match web app page component style server route view state on"),
            [
                ("IDENT", "method"),
                ("IDENT", "constructor"),
                ("IDENT", "case"),
                ("IDENT", "match"),
                ("IDENT", "web"),
                ("IDENT", "app"),
                ("IDENT", "page"),
                ("IDENT", "component"),
                ("IDENT", "style"),
                ("IDENT", "server"),
                ("IDENT", "route"),
                ("IDENT", "view"),
                ("IDENT", "state"),
                ("IDENT", "on"),
                ("EOF", ""),
            ],
        )

    def test_reserved_words_cannot_be_declaration_names_but_method_can(self):
        for word in ("if", "option", "function", "type"):
            with self.subTest(word=word):
                result = compile_source(f"public int {word}() {{ return 0; }};", f"{word}.Arc")
                self.assertFalse(result.ok)
                self.assertTrue(result.diagnostics.items)
        method = compile_source(
            "public int method() { return 0; }; public int main() { return method(); };",
            "Method.Arc",
        )
        self.assertTrue(method.ok, [item.to_dict() for item in method.diagnostics.items])

    def test_backtick_quoted_identifiers_are_not_part_of_the_stable_grammar(self):
        diagnostics = DiagnosticBag()
        Lexer(SourceFile("Backtick.Arc", "`not an identifier`"), diagnostics).tokenize()
        self.assertTrue(diagnostics.has_errors)
        self.assertTrue(all(item.code == "ARC100" for item in diagnostics.items))

    def test_naming_conventions_are_documented_as_style_not_lexical_validity(self):
        policy = POLICY.read_text(encoding="utf-8")
        self.assertIn("camelCase", policy)
        self.assertIn("PascalCase", policy)
        self.assertIn("not a compiler error", policy)
        self.assertIn("constants do not require", policy)


if __name__ == "__main__":
    unittest.main()
