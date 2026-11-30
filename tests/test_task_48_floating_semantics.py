# SPDX-License-Identifier: Apache-2.0
"""Focused verification for Global Task 48's floating-point contract."""

from __future__ import annotations

import unittest
from pathlib import Path

from compiler.stage0.arc0.pipeline import run_source


ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / "docs" / "task-048-floating-point-policy.md"
SPEC = ROOT / "spec" / "numeric-semantics.md"


class Task48FloatingSemanticsTests(unittest.TestCase):
    def test_authoritative_record_and_spec_cover_the_frozen_float_policy(self):
        self.assertTrue(RECORD.is_file())
        self.assertTrue(SPEC.is_file())
        required_definition = (
            "freeze floating-point behavior, conversions, comparisons, and the "
            "handling of nan and infinities"
        )
        for path in (RECORD, SPEC):
            text = " ".join(path.read_text(encoding="utf-8").lower().split())
            self.assertIn(required_definition, text)
            for topic in (
                "binary64",
                "round-to-nearest, ties-to-even",
                "signed zero",
                "nan",
                "infinities",
                "unordered",
                "conversion",
                "arc427",
                "arc430",
            ):
                self.assertIn(topic, text)
        record = RECORD.read_text(encoding="utf-8").lower()
        self.assertIn("reference evaluator remains separate", record)
        self.assertIn("not native compilation", record)

    @staticmethod
    def run_program(source: str):
        return run_source(source, "Task048FloatingSemantics.Arc")

    def test_finite_float_arithmetic_and_f64_alias_conversion_are_checked(self):
        source = """
public int main() {
    var value = ("1.5" -> f64);
    return ((value + 0.5) -> int);
};
"""
        result, execution, failure = self.run_program(source)
        self.assertTrue(result.ok, [item.to_dict() for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.exit_code, 2)

    def test_float_remainder_uses_dividend_sign_and_float_zero_is_checked(self):
        source = """
public int main() {
    return ((-7.0 % 3.0) -> int);
};
"""
        result, execution, failure = self.run_program(source)
        self.assertTrue(result.ok, [item.to_dict() for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.exit_code, -1)

        for expression, code in (("1.0 / 0.0", "ARC423"), ("1.0 % 0.0", "ARC424")):
            result, execution, failure = self.run_program(
                f"public int main() {{ var value = {expression}; return 0; }};"
            )
            self.assertTrue(result.ok, [item.to_dict() for item in result.diagnostics.items])
            self.assertIsNone(execution)
            self.assertIsNotNone(failure)
            self.assertEqual(failure.code, code, expression)

    def test_nan_is_unordered_and_infinity_has_ieee_style_ordering(self):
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
    return 0;
};
"""
        result, execution, failure = self.run_program(source)
        self.assertTrue(result.ok, [item.to_dict() for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.exit_code, 0)

    def test_nonfinite_float_to_int_and_invalid_text_to_float_are_checked(self):
        for expression, code in (
            ('(("nan" -> f64) -> int)', "ARC427"),
            ('(("infinity" -> f64) -> int)', "ARC427"),
        ):
            result, execution, failure = self.run_program(
                f"public int main() {{ return {expression}; }};"
            )
            self.assertTrue(result.ok, [item.to_dict() for item in result.diagnostics.items])
            self.assertIsNone(execution)
            self.assertIsNotNone(failure)
            self.assertEqual(failure.code, code, expression)
        result, execution, failure = self.run_program(
            'public int main() { var value = ("not-a-float" -> f64); return 0; };'
        )
        self.assertTrue(result.ok, [item.to_dict() for item in result.diagnostics.items])
        self.assertIsNone(execution)
        self.assertIsNotNone(failure)
        self.assertEqual(failure.code, "ARC430")


if __name__ == "__main__":
    unittest.main()
