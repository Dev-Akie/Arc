# SPDX-License-Identifier: Apache-2.0
"""Focused verification for Global Task 55's function policy."""

from __future__ import annotations

import unittest
from pathlib import Path

from compiler.stage0.arc0.formatter import format_source
from compiler.stage0.arc0.ir import IRVerifier
from compiler.stage0.arc0.lowering import lower_program
from compiler.stage0.arc0.pipeline import compile_source, run_source

from tests.test_ir import _IRTestMachine


ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / "docs" / "task-055-function-policy.md"
SPEC = ROOT / "spec" / "function-policy.md"


FUNCTION_PROGRAM = """
public int add(int left, int right) {
    return left + right;
};

public string label(string name) {
    return "Arc: {name}";
};

public void announce(string text) {
    print(text);
    return;
};

public int main() {
    announce(label("language"));
    return add(20, 22);
};
"""


class Task55FunctionTests(unittest.TestCase):
    def test_authoritative_record_and_spec_cover_the_exact_requirement(self):
        self.assertTrue(RECORD.is_file())
        self.assertTrue(SPEC.is_file())
        required_definition = (
            "freeze function declaration syntax, parameter order, return types, "
            "calls, and `return` behavior."
        )
        for path in (RECORD, SPEC):
            text = " ".join(path.read_text(encoding="utf-8").lower().split())
            self.assertIn(required_definition, text)
            for topic in (
                "type-first",
                "visibility",
                "parameter order",
                "return types are explicit",
                "positional",
                "named function",
                "void",
                "return",
                "semicolon",
            ):
                self.assertIn(topic, text)
        record = " ".join(RECORD.read_text(encoding="utf-8").lower().split())
        self.assertIn("reference evaluator remains separate", record)
        self.assertIn("not native compilation", record)

    def test_type_first_declarations_parameter_order_calls_and_returns_execute(self):
        result, execution, failure = run_source(FUNCTION_PROGRAM, "Task055Valid.Arc")
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.output, "Arc: language\n")
        self.assertEqual(execution.exit_code, 42)

        add = result.program.declarations[0]
        self.assertEqual(add.name, "add")
        self.assertEqual([parameter.name for parameter in add.parameters], ["left", "right"])
        self.assertEqual([parameter.type_ref.display() for parameter in add.parameters], ["int", "int"])
        self.assertEqual(add.return_type.display(), "int")

    def test_forward_calls_and_complete_return_paths_are_checked(self):
        source = """
public int main() {
    return doubleValue(21);
};

public int doubleValue(int value) {
    if (value > 0) {
        return value * 2;
    } else {
        return 0;
    };
};
"""
        result, execution, failure = run_source(source, "Task055Forward.Arc")
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.exit_code, 42)

        missing_path = compile_source(
            "public int maybe(bool ready) { if (ready) { return 1; }; }; public int main() { return 0; };",
            "Task055MissingPath.Arc",
        )
        self.assertFalse(missing_path.ok)
        self.assertIn("ARC308", {item.code for item in missing_path.diagnostics.items})

    def test_return_type_arity_and_duplicate_diagnostics_are_stable(self):
        cases = (
            ("public int f() { return; }; public int main() { return 0; };", "ARC310"),
            ("public void f() { return 1; }; public int main() { return 0; };", "ARC311"),
            ("public int f() { return \"wrong\"; }; public int main() { return 0; };", "ARC312"),
            ("public int f(int value) { return value; }; public int main() { return f(); };", "ARC341"),
            ("public int f(int value) { return value; }; public int main() { return f(\"wrong\"); };", "ARC342"),
            ("public int f(int value, int value) { return value; }; public int main() { return 0; };", "ARC307"),
            ("public int f() { return 1; }; public int f() { return 2; }; public int main() { return 0; };", "ARC302"),
            ("public int f() { return 1; }; public int main() { return f; };", "ARC323"),
            ("public int main() { return missing(); };", "ARC340"),
        )
        for source, code in cases:
            with self.subTest(code=code):
                result = compile_source(source, f"Task055{code}.Arc")
                self.assertFalse(result.ok)
                self.assertIn(code, {item.code for item in result.diagnostics.items})

    def test_type_first_and_complete_function_semicolon_are_the_only_frozen_form(self):
        obsolete = compile_source(
            "function main() -> int { return 0; };",
            "Task055ObsoleteKeyword.Arc",
        )
        self.assertFalse(obsolete.ok)
        self.assertIn("ARC200", {item.code for item in obsolete.diagnostics.items})

        missing_semicolon = compile_source(
            "public int helper() { return 1; } public int main() { return helper(); };",
            "Task055MissingFunctionSemicolon.Arc",
        )
        self.assertFalse(missing_semicolon.ok)
        self.assertIn("ARC208", {item.code for item in missing_semicolon.diagnostics.items})

        wrong_parameter_order = compile_source(
            "public int helper(value int) { return value; }; public int main() { return helper(1); };",
            "Task055ParameterOrder.Arc",
        )
        self.assertFalse(wrong_parameter_order.ok)
        self.assertIn("ARC300", {item.code for item in wrong_parameter_order.diagnostics.items})

    def test_formatter_and_typed_ir_preserve_function_signatures_and_calls(self):
        formatted, diagnostics = format_source(FUNCTION_PROGRAM, "Task055Format.Arc")
        self.assertIsNotNone(formatted, [item.message for item in diagnostics.items])
        self.assertIn("public int add(int left, int right)", formatted)
        self.assertIn("public void announce(string text)", formatted)
        reparsed, reparsed_diagnostics = format_source(formatted, "Task055Format.Arc")
        self.assertFalse(reparsed_diagnostics.has_errors)
        self.assertEqual(formatted, reparsed)

        compiled = compile_source(FUNCTION_PROGRAM, "Task055IR.Arc")
        self.assertTrue(compiled.ok, [item.message for item in compiled.diagnostics.items])
        module = lower_program(compiled.program)
        IRVerifier.assert_valid(module)
        self.assertEqual([function.name for function in module.functions], ["add", "label", "announce", "main"])
        main = module.functions[-1]
        calls = [instruction for block in main.blocks for instruction in block.instructions if instruction.opcode == "call"]
        self.assertEqual([instruction.attributes["name"] for instruction in calls], ["label", "announce", "add"])

    def test_reference_evaluator_and_typed_ir_agree_for_function_calls(self):
        source = """
public int add(int left, int right) {
    return left + right;
};
public int main() {
    return add(20, 22);
};
"""
        result, execution, failure = run_source(source, "Task055Differential.Arc")
        self.assertTrue(result.ok)
        self.assertIsNone(failure)
        module = lower_program(result.program)
        IRVerifier.assert_valid(module)
        self.assertEqual(_IRTestMachine(module).run(), (execution.output, execution.exit_code))


if __name__ == "__main__":
    unittest.main()
