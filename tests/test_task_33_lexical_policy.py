# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import unittest
from pathlib import Path

from compiler.stage0.arc0.ast import FunctionDecl, VarDecl
from compiler.stage0.arc0.diagnostics import DiagnosticBag
from compiler.stage0.arc0.lexer import Lexer
from compiler.stage0.arc0.pipeline import compile_source
from compiler.stage0.arc0.source import SourceFile


ROOT = Path(__file__).resolve().parents[1]
POLICY = ROOT / "docs" / "task-033-whitespace-comments-and-documentation.md"
SPEC_POLICY = ROOT / "spec" / "comment-policy.md"
TASK_DEFINITION = "Freeze whitespace, indentation significance (not significant), comments, documentation comments, and block-comment behavior."


def token_signature(text: str) -> list[tuple[str, str]]:
    diagnostics = DiagnosticBag()
    tokens = Lexer(SourceFile("<test>", text), diagnostics).tokenize()
    if diagnostics.has_errors:
        raise AssertionError([item.to_dict() for item in diagnostics.items])
    return [(token.kind, token.lexeme) for token in tokens]


class Task33LexicalPolicyTests(unittest.TestCase):
    def test_authoritative_definition_and_policy_record_cover_all_frozen_topics(self):
        self.assertIn(f"33. {TASK_DEFINITION}", (ROOT / "Arc.md").read_text(encoding="utf-8"))
        text = POLICY.read_text(encoding="utf-8").lower()
        self.assertIn(TASK_DEFINITION.lower(), text)
        spec_text = SPEC_POLICY.read_text(encoding="utf-8").lower()
        self.assertIn("task 33", spec_text)
        for term in (
            "whitespace",
            "indentation is not significant",
            "line comment",
            "block comment",
            "documentation comment",
            "unterminated",
            "///",
            "blank line",
        ):
            with self.subTest(term=term):
                self.assertIn(term, text)
                self.assertIn(term, spec_text)

    def test_whitespace_and_indentation_do_not_change_the_token_stream(self):
        compact = "public int main() { return 0; };"
        indented = "\n\t public\tint main ( ) {\n        return\t0 ;\n    } ;\n"

        self.assertEqual(token_signature(compact), token_signature(indented))

    def test_line_comments_end_at_lf_or_eof_and_block_comments_span_lines(self):
        with_comments = "public int main() { // line comment\n /* block\n comment */ return 0; }; // eof"
        without_comments = "public int main() { return 0; };"

        self.assertEqual(token_signature(with_comments), token_signature(without_comments))

    def test_documentation_comments_are_retained_and_attach_without_a_blank_line(self):
        source = "/// Main entry point\npublic int main() { return 0; };"
        result = compile_source(source, "Docs.Arc")

        self.assertFalse(result.diagnostics.has_errors)
        self.assertEqual(result.tokens[0].kind, "DOC_COMMENT")
        self.assertEqual(result.tokens[0].value, "Main entry point")
        declaration = result.program.declarations[0]
        self.assertIsInstance(declaration, FunctionDecl)
        self.assertEqual(declaration.documentation, ("Main entry point",))

    def test_a_blank_line_breaks_documentation_attachment(self):
        source = "/// Not attached\n\npublic int main() { return 0; };"
        result = compile_source(source, "Docs.Arc")

        self.assertFalse(result.diagnostics.has_errors)
        declaration = result.program.declarations[0]
        self.assertIsInstance(declaration, FunctionDecl)
        self.assertEqual(declaration.documentation, ())

    def test_documentation_can_attach_to_a_variable_declaration(self):
        source = "/// Answer\nint answer = 42;\npublic int main() { return answer; };"
        result = compile_source(source, "Docs.Arc")

        self.assertFalse(result.diagnostics.has_errors)
        declaration = result.program.declarations[0]
        self.assertIsInstance(declaration, VarDecl)
        self.assertEqual(declaration.documentation, ("Answer",))

    def test_unterminated_block_comments_are_diagnosed_and_nested_markers_are_not_nested(self):
        unterminated = compile_source("public int main() { /* never closes", "Bad.Arc")
        self.assertTrue(unterminated.diagnostics.has_errors)
        self.assertEqual(unterminated.diagnostics.items[0].code, "ARC101")

        nested_marker = token_signature("public int main() { /* outer /* inner */ return 0; };")
        self.assertIn(("KEYWORD", "return"), nested_marker)


if __name__ == "__main__":
    unittest.main()
