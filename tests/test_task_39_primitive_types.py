# SPDX-License-Identifier: Apache-2.0
"""Focused verification for Global Task 39's Arc 0.1 primitive inventory."""

from __future__ import annotations

import unittest
from pathlib import Path

from compiler.stage0.arc0.pipeline import compile_source
from compiler.stage0.arc0.ir import IRVerifier
from compiler.stage0.arc0.lowering import lower_program
from compiler.stage0.arc0.semantics import (
    PRIMITIVE_TYPE_NAMES,
    TYPE_REGISTRY,
    is_float_type,
    is_integer_type,
    same_type,
)


ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / "docs" / "task-039-primitive-type-policy.md"
TYPE_SPEC = ROOT / "spec" / "type-system.md"
GRAMMAR = ROOT / "spec" / "Arc.ebnf"


REQUIRED_PRIMITIVES = {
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
}


class Task39PrimitiveTypeTests(unittest.TestCase):
    def test_authoritative_record_and_type_spec_cover_the_frozen_inventory(self):
        self.assertTrue(RECORD.is_file())
        text = RECORD.read_text(encoding="utf-8").lower()
        for required in (
            "freeze primitive types for arc 0.1",
            "fixed-width signed integers",
            "fixed-width unsigned integers",
            "f32",
            "f64",
            "string",
            "temporary python stage 0",
            "not native compilation",
        ):
            self.assertIn(required, text)

        spec = TYPE_SPEC.read_text(encoding="utf-8").lower()
        for name in REQUIRED_PRIMITIVES:
            self.assertIn(f"`{name}`", spec)
        self.assertIn("int` is the stable spelling for the signed 64-bit alias", spec)
        self.assertIn("float` is the stable spelling for the `f64` alias", spec)

        grammar = GRAMMAR.read_text(encoding="utf-8")
        for name in REQUIRED_PRIMITIVES:
            self.assertIn(f'"{name}"', grammar)

    def test_registry_contains_exact_required_primitives_and_preserved_aliases(self):
        self.assertEqual(set(PRIMITIVE_TYPE_NAMES), REQUIRED_PRIMITIVES)
        for name in REQUIRED_PRIMITIVES | {"int", "float", "char", "void"}:
            self.assertIn(name, TYPE_REGISTRY)
        self.assertTrue(same_type(TYPE_REGISTRY["int"], TYPE_REGISTRY["i64"]))
        self.assertTrue(same_type(TYPE_REGISTRY["float"], TYPE_REGISTRY["f64"]))
        self.assertTrue(is_integer_type(TYPE_REGISTRY["i8"]))
        self.assertTrue(is_integer_type(TYPE_REGISTRY["u128"]))
        self.assertTrue(is_float_type(TYPE_REGISTRY["f32"]))
        self.assertTrue(is_float_type(TYPE_REGISTRY["float"]))

    def test_fixed_width_types_are_accepted_in_function_signatures(self):
        source = """
public i32 keep_signed(i32 value) { return value; };
public u64 keep_unsigned(u64 value) { return value; };
public f32 keep_f32(f32 value) { return value; };
public f64 keep_f64(f64 value) { return value; };
public string keep_text(string value) { return value; };
public int main() { return 0; };
"""
        result = compile_source(source, "PrimitiveSignatures.Arc")
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        module = lower_program(result.program)
        IRVerifier.assert_valid(module)
        rendered = module.render()
        self.assertIn("fn keep_signed", rendered)
        self.assertIn("fn keep_f32", rendered)

    def test_main_keeps_its_exact_int_spelling_while_i64_remains_a_type(self):
        accepted = compile_source("public int main() { return 0; };", "ExactMain.Arc")
        self.assertTrue(accepted.ok, [item.message for item in accepted.diagnostics.items])

        rejected = compile_source("public i64 main() { return 0; };", "AliasMain.Arc")
        self.assertFalse(rejected.ok)
        self.assertIn("ARC306", {item.code for item in rejected.diagnostics.items})


if __name__ == "__main__":
    unittest.main()
