# SPDX-License-Identifier: Apache-2.0

"""Focused verification for Global Task 63's Arc 0.1 type system."""

from __future__ import annotations

import unittest
from pathlib import Path

from compiler.stage0.arc0.pipeline import compile_source, run_source
from compiler.stage0.arc0.semantics import (
    BOOL,
    CHAR,
    FLOAT,
    INT,
    STRING,
    TYPE_REGISTRY,
    VOID,
    array_of,
    is_float_type,
    is_integer_type,
    same_type,
    Checker,
)


ROOT = Path(__file__).resolve().parents[1]
SPEC = ROOT / "spec" / "type-system.md"
TASK_RECORD = ROOT / "docs" / "task-063-type-system.md"
TASK_DEFINITION = "Write `spec/type-system.md` with every 0.1 type and conversion rule."


class Task63TypeSystemTests(unittest.TestCase):
    def test_authoritative_definition_and_complete_type_conversion_sections_exist(self):
        roadmap = (ROOT / "Arc.md").read_text(encoding="utf-8")
        spec = SPEC.read_text(encoding="utf-8")
        task_record = TASK_RECORD.read_text(encoding="utf-8")
        self.assertIn(f"63. {TASK_DEFINITION}", roadmap)
        self.assertIn(TASK_DEFINITION, spec)
        self.assertIn(TASK_DEFINITION, task_record)
        for heading in (
            "Primitive type inventory",
            "Type identity and canonical aliases",
            "Arrays",
            "Bindings, annotations, and inference",
            "Expression typing",
            "Explicit conversion rules",
            "Conversion diagnostics",
            "Examples",
            "Verification boundary",
        ):
            with self.subTest(heading=heading):
                self.assertIn(heading.lower(), spec.lower())
        for spelling in (
            "bool", "i8", "i16", "i32", "i64", "i128",
            "u8", "u16", "u32", "u64", "u128", "f32", "f64",
            "string", "char", "void", "int", "float",
        ):
            with self.subTest(spelling=spelling):
                self.assertIn(f"`{spelling}`", spec)
        for term in (
            "byte", "unit", "null", "no implicit numeric widening",
            "numeric-to-numeric", "string-to-numeric", "string-to-bool",
            "string-to-char", "char-to-string", "ARC335", "ARC350",
            "temporary Python Stage 0", "reference evaluator remains separate",
            "not native compilation", "self-hosting",
        ):
            with self.subTest(term=term):
                self.assertIn(term.lower(), spec.lower())

    def test_type_identity_inventory_and_conversion_matrix_match_checker(self):
        self.assertEqual(
            set(TYPE_REGISTRY),
            {
                "bool", "string", "char", "void", "int", "float",
                "i8", "i16", "i32", "i64", "i128",
                "u8", "u16", "u32", "u64", "u128", "f32", "f64",
            },
        )
        self.assertTrue(same_type(TYPE_REGISTRY["int"], TYPE_REGISTRY["i64"]))
        self.assertTrue(same_type(TYPE_REGISTRY["float"], TYPE_REGISTRY["f64"]))
        self.assertTrue(same_type(array_of(INT), array_of(TYPE_REGISTRY["i64"])))
        self.assertFalse(same_type(array_of(INT), array_of(FLOAT)))
        self.assertTrue(is_integer_type(TYPE_REGISTRY["u128"]))
        self.assertTrue(is_float_type(TYPE_REGISTRY["f32"]))

        allowed = (
            (INT, TYPE_REGISTRY["u8"]),
            (TYPE_REGISTRY["i32"], FLOAT),
            (FLOAT, TYPE_REGISTRY["i16"]),
            (STRING, BOOL),
            (STRING, CHAR),
            (CHAR, STRING),
            (INT, STRING),
        )
        for source, target in allowed:
            with self.subTest(source=source.display(), target=target.display()):
                self.assertTrue(Checker.valid_conversion(source, target))
        for source, target in ((BOOL, STRING), (VOID, INT), (STRING, VOID)):
            with self.subTest(source=source.display(), target=target.display()):
                self.assertFalse(Checker.valid_conversion(source, target))

    def test_explicit_conversions_and_type_errors_follow_the_public_pipeline(self):
        source = """
public string to_text(int value) { return value -> string; };
public bool to_bool(string value) { return value -> bool; };
public char first(string value) { return value -> char; };
public f64 to_float(string value) { return value -> f64; };
public int main() {
    var from_text = ("41" -> int);
    var from_float = (41.9 -> int);
    return from_text + from_float;
};
"""
        result, execution, failure = run_source(source, "Task063Conversions.Arc")
        self.assertTrue(result.ok, [item.to_dict() for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.exit_code, 82)

        rejected = compile_source(
            "public int main() { var value = (true -> string); return 0; };",
            "Task063InvalidConversion.Arc",
        )
        self.assertFalse(rejected.ok)
        self.assertIn("ARC335", {item.code for item in rejected.diagnostics.items})

        mismatch = compile_source(
            "public int main() { var value: float = 1; return 0; };",
            "Task063NoImplicitWidening.Arc",
        )
        self.assertFalse(mismatch.ok)
        self.assertIn("ARC318", {item.code for item in mismatch.diagnostics.items})

    def test_fixed_width_bootstrap_boundary_is_explicit_and_not_misreported_as_native(self):
        spec = SPEC.read_text(encoding="utf-8").lower()
        task_record = TASK_RECORD.read_text(encoding="utf-8").lower()
        for text in (spec, task_record):
            self.assertIn("width-erased", text)
            self.assertIn("arc350", text)
            self.assertIn("python", text)
            self.assertIn("separate reference evaluator", text)
            self.assertIn("native compilation", text)
        result = compile_source(
            "public int main() { var value = 1u8; return 0; };",
            "Task063FixedWidthBoundary.Arc",
        )
        self.assertFalse(result.ok)
        self.assertIn("ARC350", {item.code for item in result.diagnostics.items})


if __name__ == "__main__":
    unittest.main()
