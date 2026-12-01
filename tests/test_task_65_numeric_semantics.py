# SPDX-License-Identifier: Apache-2.0
"""Focused verification for Global Task 65's numeric-semantics contract."""

from __future__ import annotations

import unittest
from pathlib import Path

from compiler.stage0.arc0.pipeline import run_source
from compiler.stage0.arc0.semantics import (
    FLOAT_NAMES,
    SIGNED_INTEGER_NAMES,
    TYPE_REGISTRY,
    UNSIGNED_INTEGER_NAMES,
    canonical_type_name,
)


ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / "docs" / "task-065-numeric-semantics.md"
SPEC = ROOT / "spec" / "numeric-semantics.md"


class Task65NumericSemanticsTests(unittest.TestCase):
    def test_authoritative_record_and_spec_cover_task65(self):
        self.assertTrue(RECORD.is_file())
        self.assertTrue(SPEC.is_file())
        required_definition = (
            "write `spec/numeric-semantics.md` with fixed-width arithmetic and floating-point policy"
        )
        for path in (RECORD, SPEC):
            text = " ".join(path.read_text(encoding="utf-8").lower().split())
            self.assertIn(required_definition, text)
            for topic in (
                "fixed-width",
                "signed integer",
                "unsigned integer",
                "overflow",
                "wrapping",
                "division",
                "remainder",
                "binary64",
                "f32",
                "f64",
                "round-to-nearest, ties-to-even",
                "signed zero",
                "nan",
                "infinities",
                "conversions",
            ):
                self.assertIn(topic, text)
            self.assertIn("reference evaluator remains separate", text)
            self.assertIn("not native compilation", text)

    def test_type_registry_and_aliases_match_the_frozen_width_inventory(self):
        for name in (*SIGNED_INTEGER_NAMES, *UNSIGNED_INTEGER_NAMES, *FLOAT_NAMES):
            self.assertIn(name, TYPE_REGISTRY)
        self.assertEqual(canonical_type_name(TYPE_REGISTRY["int"]), "i64")
        self.assertEqual(canonical_type_name(TYPE_REGISTRY["float"]), "f64")
        spec = SPEC.read_text(encoding="utf-8")
        for name in (*SIGNED_INTEGER_NAMES, *UNSIGNED_INTEGER_NAMES, *FLOAT_NAMES):
            self.assertIn(f"`{name}`", spec)

    @staticmethod
    def run_expression(expression: str):
        return run_source(f"public int main() {{ return {expression}; }};", "Task065Numeric.Arc")

    def test_checked_integer_edges_match_the_normative_policy(self):
        for expression, expected in (
            ("-7 / 3", -2),
            ("-7 % 3", -1),
            ("7 % -3", 1),
            ("(-9223372036854775807 - 1) % -1", 0),
        ):
            result, execution, failure = self.run_expression(expression)
            self.assertTrue(result.ok, [item.to_dict() for item in result.diagnostics.items])
            self.assertIsNone(failure)
            self.assertEqual(execution.exit_code, expected, expression)
        for expression, code in (
            ("9223372036854775807 + 1", "ARC439"),
            ("1 / 0", "ARC423"),
            ("1 % 0", "ARC424"),
        ):
            result, execution, failure = self.run_expression(expression)
            self.assertTrue(result.ok, [item.to_dict() for item in result.diagnostics.items])
            self.assertIsNone(execution)
            self.assertIsNotNone(failure)
            self.assertEqual(failure.code, code, expression)

    def test_ieee_float_edges_and_explicit_conversions_match_the_policy(self):
        source = """
public int main() {
    var nan = ("nan" -> f64);
    var positive_infinity = ("infinity" -> f64);
    var negative_zero = ("-0.0" -> f64);
    if (nan == nan) { return 1; };
    if (!(nan != nan)) { return 2; };
    if (!(positive_infinity > 1.0)) { return 3; };
    if (positive_infinity != positive_infinity) { return 4; };
    if (negative_zero != 0.0) { return 5; };
    return (("1.5" -> f64) + 0.5) -> int;
};
"""
        result, execution, failure = run_source(source, "Task065Float.Arc")
        self.assertTrue(result.ok, [item.to_dict() for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.exit_code, 2)
        for expression, code in (
            ('("nan" -> f64) -> int', "ARC427"),
            ('("infinity" -> f64) -> int', "ARC427"),
            ('("not-a-float" -> f64)', "ARC430"),
            ("1.0 / 0.0", "ARC423"),
            ("1.0 % 0.0", "ARC424"),
        ):
            source = (
                f"public int main() {{ var value = {expression}; return 0; }};"
                if expression in {'("not-a-float" -> f64)', "1.0 / 0.0", "1.0 % 0.0"}
                else f"public int main() {{ return {expression}; }};"
            )
            result, execution, failure = run_source(source, "Task065Numeric.Arc")
            self.assertTrue(result.ok, [item.to_dict() for item in result.diagnostics.items])
            self.assertIsNone(execution)
            self.assertIsNotNone(failure)
            self.assertEqual(failure.code, code, expression)


if __name__ == "__main__":
    unittest.main()
