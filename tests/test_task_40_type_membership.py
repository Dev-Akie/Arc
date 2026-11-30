# SPDX-License-Identifier: Apache-2.0
"""Focused verification for Global Task 40's type-membership decisions."""

from __future__ import annotations

import unittest
from pathlib import Path

from compiler.stage0.arc0.pipeline import compile_source
from compiler.stage0.arc0.semantics import TYPE_REGISTRY


ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / "docs" / "task-040-type-membership-decisions.md"
TYPE_SPEC = ROOT / "spec" / "type-system.md"
GRAMMAR = ROOT / "spec" / "Arc.ebnf"


class Task40TypeMembershipTests(unittest.TestCase):
    def test_authoritative_record_covers_every_membership_decision(self):
        self.assertTrue(RECORD.is_file())
        text = RECORD.read_text(encoding="utf-8").lower()
        for required in (
            "decide whether `char`, byte, void/unit, and null are part of 0.1",
            "`char`",
            "included",
            "`byte`",
            "deferred",
            "`void`",
            "`unit`",
            "`null`",
            "not native compilation",
        ):
            self.assertIn(required, text)

        spec = TYPE_SPEC.read_text(encoding="utf-8").lower()
        self.assertIn("task 40", spec)
        self.assertIn("char", spec)
        self.assertIn("byte", spec)
        self.assertIn("void", spec)
        self.assertIn("unit", spec)
        self.assertIn("null", spec)

    def test_char_and_void_are_included_in_the_existing_arc_0_1_subset(self):
        source = """
public char first(string text) { return text[0]; };
public void log() { print("ok"); };
public int main() { log(); return 0; };
"""
        result = compile_source(source, "IncludedTypes.Arc")
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertIn("char", TYPE_REGISTRY)
        self.assertIn("void", TYPE_REGISTRY)

    def test_byte_unit_and_null_are_deferred_and_not_silently_accepted(self):
        self.assertNotIn("byte", TYPE_REGISTRY)
        self.assertNotIn("unit", TYPE_REGISTRY)
        self.assertNotIn("null", TYPE_REGISTRY)

        cases = {
            "byte": "public int main() { byte value = 1; return 0; };",
            "unit": "public int main() { unit value = 1; return 0; };",
            "null": "public int main() { return null; };",
        }
        for name, source in cases.items():
            with self.subTest(name=name):
                result = compile_source(source, f"Deferred{name.title()}.Arc")
                self.assertFalse(result.ok)
                self.assertTrue(result.diagnostics.items)

    def test_grammar_keeps_deferred_type_spellings_out_of_the_type_name_set(self):
        grammar = GRAMMAR.read_text(encoding="utf-8")
        self.assertIn('"char"', grammar)
        self.assertIn('"void"', grammar)
        for deferred in ('"byte"', '"unit"', '"null"'):
            self.assertNotIn(deferred, grammar.split("TypeName", 1)[1].split(";", 1)[0])


if __name__ == "__main__":
    unittest.main()
