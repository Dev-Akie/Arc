# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import subprocess
import sys
import unittest
from pathlib import Path

from compiler.stage0.arc0.ir import (
    IRBlock,
    IRFunction,
    IRInstruction,
    IRModule,
    IRTerminator,
    IRType,
    IRValue,
    IRVerifier,
    IRVerificationError,
)
from compiler.stage0.arc0.lowering import lower_program
from compiler.stage0.arc0.pipeline import compile_source, run_source


ROOT = Path(__file__).resolve().parents[1]


class _IRTestMachine:
    """Test-only IR execution harness; this is not the compiler or runtime."""

    def __init__(self, module: IRModule) -> None:
        self.functions = {function.name: function for function in module.functions}
        self.output: list[str] = []

    def run(self) -> tuple[str, int]:
        result = self.call("main", [])
        return "".join(self.output), result

    def call(self, name: str, arguments: list[object]):
        function = self.functions[name]
        values = {parameter.id: argument for parameter, argument in zip(function.parameters, arguments)}
        slots: dict[str, object] = {}
        blocks = {block.label: block for block in function.blocks}
        label = "entry"
        while True:
            block = blocks[label]
            for instruction in block.instructions:
                operands = [values[operand.id] for operand in instruction.operands]
                result = self.execute_instruction(instruction.opcode, instruction, operands, slots)
                if instruction.result is not None:
                    values[instruction.result.id] = result
            terminator = block.terminator
            if terminator.kind == "return":
                return values[terminator.values[0].id] if terminator.values else 0
            if terminator.kind == "jump":
                label = terminator.targets[0]
                continue
            condition = values[terminator.values[0].id]
            label = terminator.targets[0] if condition else terminator.targets[1]

    def execute_instruction(self, opcode, instruction, operands, slots):
        if opcode == "const":
            return instruction.attributes["value"]
        if opcode == "load":
            return slots[instruction.attributes["slot"]]
        if opcode == "store":
            slots[instruction.attributes["slot"]] = operands[0]
            return None
        if opcode == "unary":
            operator = instruction.attributes["operator"]
            return not operands[0] if operator == "!" else operands[0] if operator == "+" else -operands[0]
        if opcode in {"binary", "short_circuit"}:
            operator = instruction.attributes.get("operator")
            left, right = operands
            if operator in {"&&", "and"}:
                return bool(left and right)
            if operator in {"||", "or"}:
                return bool(left or right)
            if operator == "+":
                return left + right
            if operator == "-":
                return left - right
            if operator == "*":
                return left * right
            if operator == "/":
                return left // right
            if operator == "%":
                return left % right
            if operator == "==":
                return left == right
            if operator == "!=":
                return left != right
            if operator == "<":
                return left < right
            if operator == "<=":
                return left <= right
            if operator == ">":
                return left > right
            if operator == ">=":
                return left >= right
        if opcode == "call":
            name = instruction.attributes["name"]
            if name == "print":
                value = operands[0]
                if isinstance(value, bool):
                    value = "true" if value else "false"
                self.output.append(f"{value}\n")
                return None
            if name == "input":
                return ""
            return self.call(name, operands)
        if opcode == "convert":
            target = instruction.attributes["target_type"]
            if target == "int":
                return int(operands[0])
            if target == "float":
                return float(operands[0])
            if target == "string":
                return str(operands[0])
            return operands[0]
        if opcode == "array_make":
            return list(operands)
        if opcode == "index_load":
            return operands[0][operands[1]]
        if opcode == "member_length":
            return len(operands[0])
        if opcode == "repeat_step":
            return 1 if operands[0] <= operands[1] else -1
        if opcode == "repeat_condition":
            current, endpoint, step = operands
            if step == 0:
                raise RuntimeError("zero repeat step")
            return current <= endpoint if step > 0 else current >= endpoint
        raise AssertionError(f"unhandled test IR opcode: {opcode}")


class ArcIRTests(unittest.TestCase):
    def test_hello_lowers_to_typed_ir_and_verifies(self):
        source = '''
public int main() {
    print("Hello, IR!");
    return 0;
};
'''
        compiled = compile_source(source, "HelloIR.Arc")
        self.assertTrue(compiled.ok, [item.message for item in compiled.diagnostics.items])
        module = lower_program(compiled.program)
        IRVerifier.assert_valid(module)
        rendered = module.render()
        self.assertIn("fn main() -> int", rendered)
        self.assertIn("const string", rendered)
        self.assertIn("call print", rendered)
        self.assertIn("return", rendered)

    def test_ir_preserves_function_parameters_and_local_storage(self):
        source = '''
public int add(int left, int right) {
    int total = left + right;
    return total;
};
public int main() {
    return add(20, 22);
};
'''
        compiled = compile_source(source, "AddIR.Arc")
        self.assertTrue(compiled.ok, [item.message for item in compiled.diagnostics.items])
        module = lower_program(compiled.program)
        IRVerifier.assert_valid(module)
        rendered = module.render()
        self.assertIn("fn add(left: int, right: int) -> int", rendered)
        self.assertIn("store left", rendered)
        self.assertIn("store right", rendered)
        self.assertIn("call add", rendered)

    def test_verifier_rejects_missing_terminator(self):
        function = IRFunction(
            name="main",
            parameters=(),
            return_type=IRType("int"),
            slots={},
            blocks=[IRBlock("entry", [], None)],
        )
        with self.assertRaises(IRVerificationError):
            IRVerifier.assert_valid(IRModule([function]))

    def test_verifier_rejects_wrong_return_type(self):
        value = IRValue("v0", IRType("string"))
        function = IRFunction(
            name="main",
            parameters=(),
            return_type=IRType("int"),
            slots={},
            blocks=[IRBlock("entry", [IRInstruction("const", value, (), {"value": "wrong"})], IRTerminator("return", (value,), ()))],
        )
        with self.assertRaises(IRVerificationError):
            IRVerifier.assert_valid(IRModule([function]))

    def test_if_else_lowers_to_verified_branching_cfg(self):
        source = '''
public int main() {
    if (true) {
            print("yes");
    } else {
            print("no");
    };
        return 1;
};
'''
        compiled = compile_source(source, "ControlIR.Arc")
        self.assertTrue(compiled.ok, [item.message for item in compiled.diagnostics.items])
        module = lower_program(compiled.program)
        IRVerifier.assert_valid(module)
        main = module.functions[0]
        self.assertTrue(any(block.terminator.kind == "branch" for block in main.blocks))
        self.assertTrue(any(block.terminator.kind == "jump" for block in main.blocks))
        self.assertTrue(all(block.terminator is not None for block in main.blocks))

    def test_switch_while_do_while_and_repeat_lower_to_verified_cfg(self):
        source = '''
public int main() {
    int total = 0;
    repeat i from 1 to 3 {
        total += i;
    };
    int[] values = [2, 4, 6];
    repeat each (index, value) in values {
        if (value == 4) {
            continue;
        } else {
            total += value;
        };
    };
    switch (total) {
        option 6 {
            total += 1;
        }
        option 7 if (total == 7) {
            total += 2;
        }
        default {
            total += 3;
        }
    };
    int count = 0;
    while (count < 2) {
        count += 1;
    };
    do {
        count -= 1;
    } while (count > 0);
    return total;
};
'''
        compiled = compile_source(source, "AllControlIR.Arc")
        self.assertTrue(compiled.ok, [item.message for item in compiled.diagnostics.items])
        module = lower_program(compiled.program)
        IRVerifier.assert_valid(module)
        main = module.functions[0]
        terminators = [block.terminator.kind for block in main.blocks]
        self.assertIn("branch", terminators)
        self.assertIn("jump", terminators)
        self.assertTrue(all(kind in {"branch", "jump", "return"} for kind in terminators))
        opcodes = [instruction.opcode for block in main.blocks for instruction in block.instructions]
        self.assertIn("repeat_condition", opcodes)
        self.assertIn("member_length", opcodes)

    def test_cfg_matches_reference_evaluator_for_equivalent_program(self):
        source = '''
public int main() {
    int total = 0;
    repeat i from 1 to 3 {
        total += i;
    };
    if (total == 6 && total > 0) {
        print("ok");
    } else {
        print("bad");
    };
    return total;
};
'''
        compiled, execution, failure = run_source(source, "DifferentialIR.Arc")
        self.assertTrue(compiled.ok, [item.message for item in compiled.diagnostics.items])
        self.assertIsNone(failure)
        module = lower_program(compiled.program)
        IRVerifier.assert_valid(module)
        self.assertEqual(execution.output, "ok\n")
        self.assertEqual(execution.exit_code, 6)
        self.assertTrue(any(block.terminator.kind == "branch" for block in module.functions[0].blocks))
        ir_output, ir_exit_code = _IRTestMachine(module).run()
        self.assertEqual((ir_output, ir_exit_code), (execution.output, execution.exit_code))

    def test_boolean_value_short_circuit_lowers_to_lazy_cfg(self):
        source = '''
public int main() {
    bool safe = false && (1 / 0 == 0);
    bool alsoSafe = true || (1 / 0 == 0);
    print(safe);
    print(alsoSafe);
    return 0;
};
'''
        compiled, execution, failure = run_source(source, "BooleanValueIR.Arc")
        self.assertTrue(compiled.ok, [item.message for item in compiled.diagnostics.items])
        self.assertIsNone(failure)
        module = lower_program(compiled.program)
        IRVerifier.assert_valid(module)
        opcodes = [instruction.opcode for block in module.functions[0].blocks for instruction in block.instructions]
        self.assertNotIn("short_circuit", opcodes)
        self.assertGreaterEqual(sum(block.terminator.kind == "branch" for block in module.functions[0].blocks), 2)
        self.assertEqual(execution.output, "false\ntrue\n")
        self.assertEqual(_IRTestMachine(module).run(), (execution.output, execution.exit_code))

    def test_verifier_rejects_missing_branch_target(self):
        condition = IRValue("v0", IRType("bool"))
        function = IRFunction(
            name="main",
            parameters=(),
            return_type=IRType("int"),
            slots={},
            blocks=[
                IRBlock(
                    "entry",
                    [IRInstruction("const", condition, (), {"value": True})],
                    IRTerminator("branch", (condition,), ("then", "missing")),
                ),
                IRBlock("then", [], IRTerminator("return", (IRValue("v1", IRType("int")),), ())),
            ],
        )
        with self.assertRaises(IRVerificationError):
            IRVerifier.assert_valid(IRModule([function]))

    def test_verifier_rejects_unreachable_basic_block(self):
        value = IRValue("v0", IRType("int"))
        function = IRFunction(
            name="main",
            parameters=(),
            return_type=IRType("int"),
            slots={},
            blocks=[
                IRBlock("entry", [IRInstruction("const", value, (), {"value": 0})], IRTerminator("return", (value,), ())),
                IRBlock("dead", [IRInstruction("const", IRValue("v1", IRType("int")), (), {"value": 1})], IRTerminator("return", (IRValue("v1", IRType("int")),), ())),
            ],
        )
        with self.assertRaises(IRVerificationError):
            IRVerifier.assert_valid(IRModule([function]))

    def test_verifier_rejects_non_boolean_branch_condition(self):
        value = IRValue("v0", IRType("int"))
        function = IRFunction(
            name="main",
            parameters=(),
            return_type=IRType("int"),
            slots={},
            blocks=[
                IRBlock(
                    "entry",
                    [IRInstruction("const", value, (), {"value": 0})],
                    IRTerminator("branch", (value,), ("left", "right")),
                ),
                IRBlock("left", [], IRTerminator("return", (value,), ())),
                IRBlock("right", [], IRTerminator("return", (value,), ())),
            ],
        )
        with self.assertRaises(IRVerificationError):
            IRVerifier.assert_valid(IRModule([function]))

    def test_ir_cli_prints_verified_ir(self):
        source = str(ROOT / "examples" / "hello" / "Main.Arc")
        result = subprocess.run(
            [sys.executable, "-m", "compiler.stage0.arc0", "ir", source],
            cwd=ROOT,
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("fn main() -> int", result.stdout)
        self.assertIn("verified", result.stdout)

    def test_ir_cli_verifies_control_flow_example(self):
        source = str(ROOT / "examples" / "control_flow" / "Main.Arc")
        result = subprocess.run(
            [sys.executable, "-m", "compiler.stage0.arc0", "ir", source],
            cwd=ROOT,
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("branch", result.stdout)
        self.assertIn("repeat_condition", result.stdout)
        self.assertIn("verified arc-ir-v1", result.stdout)


if __name__ == "__main__":
    unittest.main()
