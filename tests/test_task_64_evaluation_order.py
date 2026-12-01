# SPDX-License-Identifier: Apache-2.0
"""Focused verification for Global Task 64's evaluation-order specification."""

from __future__ import annotations

import unittest
from pathlib import Path

from compiler.stage0.arc0 import operator_policy
from compiler.stage0.arc0.ir import IRVerifier
from compiler.stage0.arc0.lowering import lower_program
from compiler.stage0.arc0.parser import PRECEDENCE
from compiler.stage0.arc0.pipeline import compile_source, run_source
from tests.test_ir import _IRTestMachine


ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / "docs" / "task-064-evaluation-order.md"
SPEC = ROOT / "spec" / "evaluation-order.md"


SEQUENCING_PROGRAM = """
public int mark(int value) {
    print(value);
    return value;
};
public int combine(int left, int right) {
    print(30);
    return left + right;
};
public int main() {
    int arithmetic = 2 + 3 * 4;
    int operands = mark(1) + mark(2);
    int arguments = combine(mark(3), mark(4));
    int[] values = [mark(5), mark(6)];
    int indexed = values[mark(0)];
    bool short_and = false && (1 / 0 == 0);
    bool short_or = true || (1 / 0 == 0);
    return arithmetic + operands + arguments + indexed;
};
"""


class Task64EvaluationOrderTests(unittest.TestCase):
    def test_authoritative_record_and_spec_cover_task64(self):
        self.assertTrue(RECORD.is_file())
        self.assertTrue(SPEC.is_file())
        required_definition = (
            "write `spec/evaluation-order.md` with operator precedence and expression sequencing"
        )
        for path in (RECORD, SPEC):
            text = " ".join(path.read_text(encoding="utf-8").lower().split())
            self.assertIn(required_definition, text)
            for topic in (
                "precedence",
                "associativity",
                "expression sequencing",
                "left-to-right",
                "declaration initializer",
                "short-circuit",
                "reference evaluator",
            ):
                self.assertIn(topic, text)
            self.assertIn("not native compilation", text)
        spec = SPEC.read_text(encoding="utf-8")
        self.assertIn("`**` is excluded", spec)
        self.assertIn("Task 64", spec)

    def test_precedence_source_policy_and_parser_remain_aligned(self):
        self.assertEqual(PRECEDENCE, operator_policy.STAGE0_BINARY_PRECEDENCE)
        self.assertEqual(
            operator_policy.ARC_01_OPERATOR_ASSOCIATIVITY["="],
            "right",
        )
        self.assertEqual(
            operator_policy.ARC_01_OPERATOR_ASSOCIATIVITY["+"],
            "left",
        )
        self.assertLess(PRECEDENCE["+"], PRECEDENCE["*"])
        self.assertLess(PRECEDENCE["||"], PRECEDENCE["&&"])
        compiled = compile_source(
            "public int main() { return 2 + 3 * 4; };",
            "Task064Precedence.Arc",
        )
        self.assertTrue(compiled.ok, [item.to_dict() for item in compiled.diagnostics.items])
        self.assertFalse(
            compile_source(
                "public int main() { return 2 ** 3; };",
                "Task064PowerExcluded.Arc",
            ).ok
        )

    def test_reference_evaluator_observes_the_frozen_expression_sequence(self):
        compiled, execution, failure = run_source(SEQUENCING_PROGRAM, "Task064Order.Arc")
        self.assertTrue(compiled.ok, [item.to_dict() for item in compiled.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.output, "1\n2\n3\n4\n30\n5\n6\n0\n")
        self.assertEqual(execution.exit_code, 29)

    def test_equivalent_typed_ir_preserves_the_same_sequence(self):
        compiled = compile_source(SEQUENCING_PROGRAM, "Task064IROrder.Arc")
        self.assertTrue(compiled.ok, [item.to_dict() for item in compiled.diagnostics.items])
        module = lower_program(compiled.program)
        IRVerifier.assert_valid(module)
        output, exit_code = _IRTestMachine(module).run()
        self.assertEqual((output, exit_code), ("1\n2\n3\n4\n30\n5\n6\n0\n", 29))
        main = next(function for function in module.functions if function.name == "main")
        self.assertTrue(any(block.terminator.kind == "branch" for block in main.blocks))
        calls = [
            instruction.attributes["name"]
            for block in main.blocks
            for instruction in block.instructions
            if instruction.opcode == "call"
        ]
        self.assertEqual(
            calls,
            ["mark", "mark", "mark", "mark", "combine", "mark", "mark", "mark"],
        )


if __name__ == "__main__":
    unittest.main()
