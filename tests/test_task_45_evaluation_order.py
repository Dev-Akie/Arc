# SPDX-License-Identifier: Apache-2.0
"""Focused verification for Global Task 45's evaluation-order contract."""

from __future__ import annotations

import unittest
from pathlib import Path

from compiler.stage0.arc0.ir import IRVerifier
from compiler.stage0.arc0.lowering import lower_program
from compiler.stage0.arc0.pipeline import compile_source, run_source
from tests.test_ir import _IRTestMachine


ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / "docs" / "task-045-evaluation-order-policy.md"
SPEC = ROOT / "spec" / "evaluation-order.md"

ORDER_PROGRAM = """
public int mark(int value) {
    print(value);
    return value;
};
public int combine(int left, int right) {
    print(3);
    return left + right;
};
public int[] makeValues() {
    print(4);
    return [7, 8];
};
public int main() {
    var operand_order = mark(1) + mark(2);
    var argument_order = combine(mark(5), mark(6));
    var member_order = makeValues().length;
    return operand_order + argument_order + member_order;
};
"""


class Task45EvaluationOrderTests(unittest.TestCase):
    def test_authoritative_record_and_spec_cover_every_task45_surface(self):
        self.assertTrue(RECORD.is_file())
        self.assertTrue(SPEC.is_file())
        required_definition = (
            "freeze left-to-right or other exact evaluation order for operands, "
            "arguments, field access, and calls"
        )
        for path in (RECORD, SPEC):
            text = " ".join(path.read_text(encoding="utf-8").lower().split())
            self.assertIn(required_definition, text)
            for topic in ("operands", "arguments", "field access", "calls"):
                self.assertIn(topic, text)
            self.assertIn("left-to-right", text)
        record = RECORD.read_text(encoding="utf-8").lower()
        self.assertIn("not native compilation", record)
        self.assertIn("reference evaluator remains separate", record)

    def test_reference_evaluator_observes_left_to_right_operands_arguments_and_member_object(self):
        result, execution, failure = run_source(ORDER_PROGRAM, "Task045Order.Arc")
        self.assertTrue(result.ok, [item.to_dict() for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.output, "1\n2\n5\n6\n3\n4\n")
        self.assertEqual(execution.exit_code, 16)

    def test_typed_ir_preserves_the_same_order_for_an_equivalent_program(self):
        compiled = compile_source(ORDER_PROGRAM, "Task045IROrder.Arc")
        self.assertTrue(compiled.ok, [item.to_dict() for item in compiled.diagnostics.items])
        module = lower_program(compiled.program)
        IRVerifier.assert_valid(module)
        output, exit_code = _IRTestMachine(module).run()
        self.assertEqual(output, "1\n2\n5\n6\n3\n4\n")
        self.assertEqual(exit_code, 16)

    def test_nested_call_and_member_access_lower_in_source_order(self):
        compiled = compile_source(ORDER_PROGRAM, "Task045InstructionOrder.Arc")
        self.assertTrue(compiled.ok, [item.to_dict() for item in compiled.diagnostics.items])
        module = lower_program(compiled.program)
        main = next(function for function in module.functions if function.name == "main")
        calls = [
            instruction.attributes["name"]
            for block in main.blocks
            for instruction in block.instructions
            if instruction.opcode == "call"
        ]
        self.assertEqual(calls, ["mark", "mark", "mark", "mark", "combine", "makeValues"])
        member_index = next(
            index
            for index, instruction in enumerate(main.blocks[0].instructions)
            if instruction.opcode == "member_length"
        )
        make_index = next(
            index
            for index, instruction in enumerate(main.blocks[0].instructions)
            if instruction.opcode == "call" and instruction.attributes["name"] == "makeValues"
        )
        self.assertLess(make_index, member_index)


if __name__ == "__main__":
    unittest.main()
