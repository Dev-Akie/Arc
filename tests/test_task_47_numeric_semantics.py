# SPDX-License-Identifier: Apache-2.0
"""Focused verification for Global Task 47's integer arithmetic contract."""

from __future__ import annotations

import unittest
from pathlib import Path

from compiler.stage0.arc0.pipeline import run_source


ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / "docs" / "task-047-numeric-semantics-policy.md"
SPEC = ROOT / "spec" / "numeric-semantics.md"


class Task47NumericSemanticsTests(unittest.TestCase):
    def test_authoritative_record_and_spec_cover_the_frozen_integer_policy(self):
        self.assertTrue(RECORD.is_file())
        self.assertTrue(SPEC.is_file())
        required_definition = (
            "freeze integer overflow behavior, division/remainder behavior, "
            "divide-by-zero behavior, and checked versus wrapping arithmetic policy"
        )
        for path in (RECORD, SPEC):
            text = " ".join(path.read_text(encoding="utf-8").lower().split())
            self.assertIn(required_definition, text)
            for topic in (
                "overflow",
                "division",
                "remainder",
                "divide-by-zero",
                "checked arithmetic",
                "wrapping arithmetic",
            ):
                self.assertIn(topic, text)
        record = RECORD.read_text(encoding="utf-8").lower()
        self.assertIn("reference evaluator remains separate", record)
        self.assertIn("not native compilation", record)

    @staticmethod
    def run_expression(expression: str):
        source = f"public int main() {{ return {expression}; }};"
        return run_source(source, "Task047NumericSemantics.Arc")

    def test_signed_integer_division_truncates_toward_zero_and_remainder_follows_dividend(self):
        for expression, expected in (
            ("-7 / 3", -2),
            ("7 / -3", -2),
            ("-7 % 3", -1),
            ("7 % -3", 1),
        ):
            result, execution, failure = self.run_expression(expression)
            self.assertTrue(result.ok, [item.to_dict() for item in result.diagnostics.items])
            self.assertIsNone(failure)
            self.assertEqual(execution.exit_code, expected, expression)

    def test_checked_overflow_and_minimum_division_edge_case_are_runtime_failures(self):
        for expression in (
            "9223372036854775807 + 1",
            "(-9223372036854775807) - 2",
            "(-9223372036854775807 - 1) / -1",
        ):
            result, execution, failure = self.run_expression(expression)
            self.assertTrue(result.ok, [item.to_dict() for item in result.diagnostics.items])
            self.assertIsNone(execution)
            self.assertIsNotNone(failure)
            self.assertEqual(failure.code, "ARC439", expression)

    def test_minimum_integer_remainder_by_negative_one_is_zero(self):
        result, execution, failure = self.run_expression(
            "(-9223372036854775807 - 1) % -1"
        )
        self.assertTrue(result.ok, [item.to_dict() for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.exit_code, 0)

    def test_division_and_remainder_by_zero_are_distinct_runtime_failures(self):
        for expression, code in (("1 / 0", "ARC423"), ("1 % 0", "ARC424")):
            result, execution, failure = self.run_expression(expression)
            self.assertTrue(result.ok, [item.to_dict() for item in result.diagnostics.items])
            self.assertIsNone(execution)
            self.assertIsNotNone(failure)
            self.assertEqual(failure.code, code, expression)


if __name__ == "__main__":
    unittest.main()
