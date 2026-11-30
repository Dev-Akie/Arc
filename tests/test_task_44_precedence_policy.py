# SPDX-License-Identifier: Apache-2.0
"""Focused verification for Global Task 44's precedence policy."""

from __future__ import annotations

import unittest
from pathlib import Path

from compiler.stage0.arc0 import operator_policy
from compiler.stage0.arc0.parser import ASSIGNMENT_OPERATORS, PRECEDENCE
from compiler.stage0.arc0.pipeline import compile_source, run_source


ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / "docs" / "task-044-precedence-policy.md"
SPEC = ROOT / "spec" / "evaluation-order.md"


class Task44PrecedencePolicyTests(unittest.TestCase):
    def test_authoritative_record_and_spec_publish_the_complete_selected_table(self):
        self.assertTrue(RECORD.is_file())
        self.assertTrue(SPEC.is_file())
        required_definition = (
            "publish a complete operator-precedence and associativity table. "
            "include `**` only if its exact precedence and associativity are defined"
        )
        for path in (RECORD, SPEC):
            text = " ".join(path.read_text(encoding="utf-8").lower().split())
            self.assertIn(required_definition, text)
            self.assertIn("associativity", text)
            for operator in operator_policy.ARC_01_SELECTED_OPERATORS:
                self.assertIn(operator, text)
        record = RECORD.read_text(encoding="utf-8").lower()
        self.assertIn("** is excluded", record)
        self.assertIn("not native compilation", record)

    def test_source_policy_and_stage0_parser_share_relative_precedence(self):
        self.assertNotIn("**", operator_policy.ARC_01_OPERATOR_PRECEDENCE)
        self.assertEqual(operator_policy.ARC_01_OPERATOR_ASSOCIATIVITY["="] , "right")
        self.assertEqual(operator_policy.ARC_01_OPERATOR_ASSOCIATIVITY["+="] , "right")
        self.assertEqual(operator_policy.ARC_01_OPERATOR_ASSOCIATIVITY["+"] , "left")
        self.assertEqual(operator_policy.ARC_01_OPERATOR_ASSOCIATIVITY["!"] , "right")
        for operator, level in PRECEDENCE.items():
            self.assertEqual(level, operator_policy.ARC_01_OPERATOR_PRECEDENCE[operator])
        self.assertEqual(ASSIGNMENT_OPERATORS, operator_policy.STAGE0_ASSIGNMENT_OPERATORS)
        self.assertLess(
            operator_policy.ARC_01_OPERATOR_PRECEDENCE["||"],
            operator_policy.ARC_01_OPERATOR_PRECEDENCE["&&"],
        )
        self.assertLess(
            operator_policy.ARC_01_OPERATOR_PRECEDENCE["+"],
            operator_policy.ARC_01_OPERATOR_PRECEDENCE["*"],
        )

    def test_public_reference_path_observes_the_frozen_left_and_right_associativity(self):
        source = """
public int main() {
    var arithmetic = 2 + 3 * 4;
    var subtraction = 10 - 3 - 2;
    var division = 100 / 10 / 2;
    var logical = true || false && false;
    var first = 0;
    var second = 0;
    first = second = 3;
    if (arithmetic == 14 && subtraction == 5 && division == 5 && logical && first == 3 && second == 3) {
        return 0;
    };
    return 1;
};
"""
        result, execution, failure = run_source(source, "Task044Associativity.Arc")
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.exit_code, 0)

    def test_power_is_not_silently_invented_without_a_frozen_contract(self):
        result = compile_source(
            "public int main() { var value = 2 ** 3; return value; };",
            "Task044PowerExcluded.Arc",
        )
        self.assertFalse(result.ok)
        self.assertNotIn("**", operator_policy.ARC_01_SELECTED_OPERATORS)


if __name__ == "__main__":
    unittest.main()
