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
from compiler.stage0.arc0.lowering import LoweringError, lower_program
from compiler.stage0.arc0.pipeline import compile_source


ROOT = Path(__file__).resolve().parents[1]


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

    def test_control_flow_lowering_is_explicitly_not_claimed_yet(self):
        source = '''
public int main() {
    if (true) {
        return 1;
    } else {
        return 0;
    };
};
'''
        compiled = compile_source(source, "ControlIR.Arc")
        self.assertTrue(compiled.ok, [item.message for item in compiled.diagnostics.items])
        with self.assertRaises(LoweringError) as context:
            lower_program(compiled.program)
        self.assertEqual(context.exception.code, "ARC500")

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


if __name__ == "__main__":
    unittest.main()
