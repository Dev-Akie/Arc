# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import unittest
from pathlib import Path

from compiler.stage0.arc0.diagnostics import DiagnosticBag
from compiler.stage0.arc0.formatter import format_source
from compiler.stage0.arc0.lexer import Lexer
from compiler.stage0.arc0.pipeline import compile_source, run_source
from compiler.stage0.arc0.source import SourceFile


ROOT = Path(__file__).resolve().parents[1]
POLICY = ROOT / "docs" / "task-037-numeric-literal-policy.md"
SPEC_POLICY = ROOT / "spec" / "numeric-literal-policy.md"
TASK_DEFINITION = "Freeze numeric literal syntax, bases, separators, suffixes, exponents, and invalid literal diagnostics."


def lex(source: str):
    diagnostics = DiagnosticBag()
    tokens = Lexer(SourceFile("<numeric-policy>", source), diagnostics).tokenize()
    return tokens, diagnostics


class Task37NumericPolicyTests(unittest.TestCase):
    def test_authoritative_definition_and_policy_cover_every_required_topic(self):
        self.assertIn(f"37. {TASK_DEFINITION}", (ROOT / "Arc.md").read_text(encoding="utf-8"))
        for path in (POLICY, SPEC_POLICY):
            text = path.read_text(encoding="utf-8").lower()
            self.assertIn(TASK_DEFINITION.lower(), text)
            for term in (
                "decimal",
                "binary",
                "hexadecimal",
                "octal",
                "separator",
                "suffix",
                "exponent",
                "unary sign",
                "invalid literal",
                "range",
            ):
                with self.subTest(path=path.name, term=term):
                    self.assertIn(term, text)

    def test_approved_bases_and_separators_have_typed_values(self):
        tokens, diagnostics = lex("12 0b1010 0o755 0xFF 1_000_000")
        self.assertFalse(diagnostics.has_errors, [item.to_dict() for item in diagnostics.items])
        values = [(token.kind, token.value, token.numeric_base, token.numeric_suffix) for token in tokens[:-1]]
        self.assertEqual(
            values,
            [
                ("INT", 12, 10, None),
                ("INT", 10, 2, None),
                ("INT", 493, 8, None),
                ("INT", 255, 16, None),
                ("INT", 1_000_000, 10, None),
            ],
        )

    def test_floating_forms_exponents_and_suffixes_are_preserved(self):
        tokens, diagnostics = lex("12.5 .5 1.e3 1.25e-4 42i32 0xFFu8 1.5f32 1e3f64")
        self.assertFalse(diagnostics.has_errors, [item.to_dict() for item in diagnostics.items])
        numeric = tokens[:-1]
        self.assertEqual([token.kind for token in numeric], ["FLOAT", "FLOAT", "FLOAT", "FLOAT", "INT", "INT", "FLOAT", "FLOAT"])
        self.assertEqual([token.numeric_suffix for token in numeric], [None, None, None, None, "i32", "u8", "f32", "f64"])
        self.assertAlmostEqual(numeric[0].value, 12.5)
        self.assertAlmostEqual(numeric[1].value, 0.5)
        self.assertAlmostEqual(numeric[2].value, 1000.0)
        self.assertAlmostEqual(numeric[3].value, 0.000125)
        self.assertEqual(numeric[4].value, 42)
        self.assertEqual(numeric[5].value, 255)
        self.assertAlmostEqual(numeric[6].value, 1.5)
        self.assertAlmostEqual(numeric[7].value, 1000.0)

    def test_leading_sign_is_a_unary_operator_not_part_of_the_literal(self):
        tokens, diagnostics = lex("-0x2A + 1")
        self.assertFalse(diagnostics.has_errors, [item.to_dict() for item in diagnostics.items])
        self.assertEqual([token.kind for token in tokens[:-1]], ["-", "INT", "+", "INT"])
        self.assertEqual(tokens[1].lexeme, "0x2A")
        self.assertEqual(tokens[1].value, 42)

    def test_invalid_literals_use_stable_lexical_diagnostics(self):
        malformed = ("0x", "0b102", "0o8", "1__0", "1_", "1._0", "1e_3", "0x_FF")
        for source in malformed:
            with self.subTest(source=source):
                _, diagnostics = lex(source)
                self.assertTrue(diagnostics.has_errors)
                self.assertEqual(diagnostics.items[0].code, "ARC109")
        _, suffix_diagnostics = lex("1i7")
        self.assertTrue(suffix_diagnostics.has_errors)
        self.assertEqual(suffix_diagnostics.items[0].code, "ARC110")

    def test_range_and_stage0_suffix_boundaries_are_explicit(self):
        too_large = compile_source("public int main() { return 9223372036854775808; };", "TooLarge.Arc")
        self.assertFalse(too_large.ok)
        self.assertIn("ARC321", {item.code for item in too_large.diagnostics.items})

        non_finite = compile_source("public int main() { return 1e9999; };", "NonFinite.Arc")
        self.assertFalse(non_finite.ok)
        self.assertIn("ARC352", {item.code for item in non_finite.diagnostics.items})

        unsupported = compile_source("public int main() { return 1u8; };", "UnsupportedSuffix.Arc")
        self.assertFalse(unsupported.ok)
        self.assertIn("ARC350", {item.code for item in unsupported.diagnostics.items})

        i64 = compile_source("public int main() { return 1i64; };", "I64Alias.Arc")
        self.assertTrue(i64.ok, [item.to_dict() for item in i64.diagnostics.items])

    def test_evaluator_uses_the_same_values_as_the_frozen_literal_lexer(self):
        source = """
public int main() {
    int value = 0x2A + 0b10 + 1_000;
    if (value == 1044) {
        return 0;
    } else {
        return 1;
    };
};
"""
        result, execution, failure = run_source(source, "NumericValues.Arc")
        self.assertTrue(result.ok, [item.to_dict() for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.exit_code, 0)

    def test_formatter_preserves_numeric_spelling_and_remains_idempotent(self):
        source = "public int main(){return 0x2A + 1_000;};"
        formatted, diagnostics = format_source(source, "NumericFormat.Arc")
        self.assertFalse(diagnostics.has_errors, [item.to_dict() for item in diagnostics.items])
        self.assertIn("0x2A", formatted)
        self.assertIn("1_000", formatted)
        formatted_again, diagnostics_again = format_source(formatted, "NumericFormat.Arc")
        self.assertFalse(diagnostics_again.has_errors, [item.to_dict() for item in diagnostics_again.items])
        self.assertEqual(formatted, formatted_again)


if __name__ == "__main__":
    unittest.main()
