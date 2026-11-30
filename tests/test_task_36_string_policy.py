# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import unittest
from pathlib import Path

from compiler.stage0.arc0.diagnostics import DiagnosticBag
from compiler.stage0.arc0.formatter import format_source
from compiler.stage0.arc0.ir import IR_CHAR, IRVerifier
from compiler.stage0.arc0.lexer import Lexer
from compiler.stage0.arc0.lowering import lower_program
from compiler.stage0.arc0.pipeline import compile_source, run_source
from compiler.stage0.arc0.source import SourceFile


ROOT = Path(__file__).resolve().parents[1]
POLICY = ROOT / "docs" / "task-036-string-and-unicode-policy.md"
SPEC_POLICY = ROOT / "spec" / "string-policy.md"
TASK_DEFINITION = "Freeze string literal quoting, escape sequences, raw strings if supported, interpolation rules, and Unicode indexing semantics."


def lex_one(source: str):
    diagnostics = DiagnosticBag()
    tokens = Lexer(SourceFile("<string-policy>", source), diagnostics).tokenize()
    return tokens[0], diagnostics


class Task36StringPolicyTests(unittest.TestCase):
    def test_authoritative_definition_and_policy_cover_every_required_topic(self):
        self.assertIn(f"36. {TASK_DEFINITION}", (ROOT / "Arc.md").read_text(encoding="utf-8"))
        for path in (POLICY, SPEC_POLICY):
            text = path.read_text(encoding="utf-8").lower()
            self.assertIn(TASK_DEFINITION.lower(), text)
            for term in (
                "double-quoted",
                "escape",
                "raw string",
                "interpolation",
                "balanced braces",
                "unicode scalar",
                "grapheme",
                "byte",
                "index",
            ):
                with self.subTest(path=path.name, term=term):
                    self.assertIn(term, text)

    def test_double_quoted_strings_decode_the_frozen_escape_set(self):
        token, diagnostics = lex_one('"A\\n\\t\\\\\\u{1F600}"')

        self.assertFalse(diagnostics.has_errors, [item.to_dict() for item in diagnostics.items])
        self.assertEqual(token.kind, "STRING")
        self.assertEqual(token.value, "A\n\t\\😀")
        self.assertTrue(token.interpolated)

    def test_raw_strings_preserve_backslashes_braces_and_do_not_interpolate(self):
        token, diagnostics = lex_one(r'r"C:\Arc\{name}\n"')

        self.assertFalse(diagnostics.has_errors, [item.to_dict() for item in diagnostics.items])
        self.assertEqual(token.kind, "STRING")
        self.assertEqual(token.value, r"C:\Arc\{name}\n")
        self.assertFalse(token.interpolated)

        source = r'''public int main() { print(r"C:\Arc\{name}\n"); return 0; };'''
        result, execution, failure = run_source(source, "Raw.Arc")
        self.assertTrue(result.ok, [item.to_dict() for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.output, r"C:\Arc\{name}\n" + "\n")

    def test_interpolation_and_doubled_literal_braces_follow_the_canonical_form(self):
        source = '''
public int main() {
    var name = "Arc";
    print("Hello {name} {{literal}}!");
    return 0;
};
'''
        result, execution, failure = run_source(source, "Interpolation.Arc")
        self.assertTrue(result.ok, [item.to_dict() for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.output, "Hello Arc {literal}!\n")

    def test_unbalanced_interpolation_braces_are_lexical_errors_but_raw_braces_are_literal(self):
        for source in (
            'public int main() { print("missing {name"); return 0; };',
            'public int main() { print("stray }"); return 0; };',
        ):
            with self.subTest(source=source):
                result = compile_source(source, "BadInterpolation.Arc")
                self.assertFalse(result.ok)
                self.assertEqual(result.diagnostics.items[0].code, "ARC108")

        raw = compile_source(r'public int main() { print(r"{name}"); return 0; };', "RawBraces.Arc")
        self.assertTrue(raw.ok, [item.to_dict() for item in raw.diagnostics.items])

    def test_malformed_escapes_and_non_scalar_unicode_escapes_are_rejected(self):
        for source, code in (
            ('"bad\\q"', "ARC104"),
            ('"bad\\u{}"', "ARC103"),
            ('"bad\\u{D800}"', "ARC103"),
            ('"bad\\u{110000}"', "ARC103"),
        ):
            with self.subTest(source=source):
                _, diagnostics = lex_one(source)
                self.assertTrue(diagnostics.has_errors)
                self.assertEqual(diagnostics.items[0].code, code)

    def test_character_literals_are_single_unicode_scalars(self):
        token, diagnostics = lex_one("'\\u{1F600}'")
        self.assertFalse(diagnostics.has_errors, [item.to_dict() for item in diagnostics.items])
        self.assertEqual(token.kind, "CHAR")
        self.assertEqual(token.value, "😀")

        _, invalid = lex_one("'\\u{D800}'")
        self.assertTrue(invalid.has_errors)
        self.assertEqual(invalid.items[0].code, "ARC103")

    def test_string_indexing_returns_unicode_scalars_and_never_utf8_fragments(self):
        source = '''
public int main() {
    string text = "A😀B";
    char middle = text[1];
    if (middle == '😀' && text.length == 3) {
        print(text[0]);
        print(middle);
        print(text[2]);
        return text.length;
    } else {
        return 0;
    };
};
'''
        result, execution, failure = run_source(source, "UnicodeIndex.Arc")
        self.assertTrue(result.ok, [item.to_dict() for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.output, "A\n😀\nB\n")
        self.assertEqual(execution.exit_code, 3)

    def test_indexing_out_of_bounds_remains_a_runtime_error(self):
        source = 'public int main() { string text = "😀"; print(text[1]); return 0; };'
        result, execution, failure = run_source(source, "UnicodeBounds.Arc")
        self.assertTrue(result.ok, [item.to_dict() for item in result.diagnostics.items])
        self.assertIsNotNone(failure)
        self.assertEqual(failure.code, "ARC412")
        self.assertIsNone(execution)

    def test_typed_ir_accepts_string_indexing_as_char(self):
        source = 'public int main() { string text = "A😀"; char value = text[1]; print(value); return 0; };'
        result = compile_source(source, "UnicodeIndexIR.Arc")
        self.assertTrue(result.ok, [item.to_dict() for item in result.diagnostics.items])
        module = lower_program(result.program)
        IRVerifier.assert_valid(module)
        index_loads = [
            instruction
            for block in module.functions[0].blocks
            for instruction in block.instructions
            if instruction.opcode == "index_load"
        ]
        self.assertEqual(len(index_loads), 1)
        self.assertEqual(index_loads[0].result.type, IR_CHAR)

    def test_formatter_preserves_raw_string_mode_and_is_idempotent(self):
        source = r'public int main(){print(r"C:\Arc\{name}\n");return 0;};'
        formatted, diagnostics = format_source(source, "RawFormat.Arc")
        self.assertFalse(diagnostics.has_errors, [item.to_dict() for item in diagnostics.items])
        self.assertIn('r"C:\\Arc\\{name}\\n"', formatted)
        formatted_again, diagnostics_again = format_source(formatted, "RawFormat.Arc")
        self.assertFalse(diagnostics_again.has_errors, [item.to_dict() for item in diagnostics_again.items])
        self.assertEqual(formatted, formatted_again)


if __name__ == "__main__":
    unittest.main()
