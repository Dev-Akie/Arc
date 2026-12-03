# SPDX-License-Identifier: Apache-2.0
"""Focused verification for Global Task 43's Arc 0.1 operator freeze."""

from __future__ import annotations

import unittest
from pathlib import Path

from compiler.stage0.arc0 import operator_policy
from compiler.stage0.arc0.parser import ASSIGNMENT_OPERATORS
from compiler.stage0.arc0.pipeline import compile_source, run_source


ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / "docs" / "task-043-operator-policy.md"
SPEC = ROOT / "spec" / "operator-policy.md"


class Task43OperatorPolicyTests(unittest.TestCase):
    def test_authoritative_record_and_spec_cover_the_exact_operator_categories(self):
        self.assertTrue(RECORD.is_file())
        self.assertTrue(SPEC.is_file())
        required_definition = (
            "freeze arithmetic, comparison, equality, logical, bitwise, shift, "
            "assignment, and compound-assignment operators supported in 0.1"
        )
        for path in (RECORD, SPEC):
            text = " ".join(path.read_text(encoding="utf-8").lower().split())
            self.assertIn(required_definition, text)
            for category in (
                "arithmetic",
                "comparison",
                "equality",
                "logical",
                "bitwise",
                "shift",
                "assignment",
                "compound assignment",
            ):
                self.assertIn(category, text)
        record = RECORD.read_text(encoding="utf-8").lower()
        self.assertIn("stage 0", record)
        self.assertIn("not native compilation", record)
        self.assertIn("bitwise and shift forms are selected", record)
        self.assertIn("is not selected for arc 0.1", record)

    def test_source_policy_matches_the_stage0_execution_inventory_and_freezes_future_forms(self):
        self.assertEqual(ASSIGNMENT_OPERATORS, operator_policy.STAGE0_ASSIGNMENT_OPERATORS)
        self.assertEqual(
            operator_policy.STAGE0_IMPLEMENTED_OPERATORS,
            frozenset({
                "+", "-", "*", "/", "%", "==", "!=", "<", "<=", ">", ">=",
                "&&", "||", "and", "or", "!", "=", "+=", "-=", "*=", "/=", "%=",
            }),
        )
        self.assertTrue(operator_policy.ARC_01_BITWISE_OPERATORS >= {"&", "|", "^", "~"})
        self.assertTrue(operator_policy.ARC_01_SHIFT_OPERATORS == {"<<", ">>"})
        self.assertFalse(operator_policy.ARC_01_SELECTED_OPERATORS & {"**", "??", "?.", "?", "..", "..="})
        self.assertNotIn("not", operator_policy.ARC_01_LOGICAL_ALIASES)
        self.assertIn("not", operator_policy.DEFERRED_WORD_ALIASES)

    def test_existing_supported_operators_execute_through_the_public_reference_path(self):
        source = """
public int main() {
    var value = 7;
    value += 5;
    value *= 2;
    value -= 4;
    value /= 2;
    value %= 3;
    if (value == 1 && value < 2 || value != 99) {
        return value;
    };
    return 0;
};
"""
        result, execution, failure = run_source(source, "Task043Supported.Arc")
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.exit_code, 1)

    def test_selected_bitwise_and_shift_forms_are_not_silently_claimed_as_stage0_support(self):
        for operator in ("&", "|", "^", "~", "<<", ">>"):
            with self.subTest(operator=operator):
                source = f"public int main() {{ var value = 1 {operator} 1; return 0; }};"
                result = compile_source(source, f"Task043Deferred{operator}.Arc")
                self.assertFalse(result.ok)
                self.assertTrue(result.diagnostics.items)


if __name__ == "__main__":
    unittest.main()
