# SPDX-License-Identifier: Apache-2.0

"""Acceptance tests for Global Task 139 parameter binding and call arity."""

from __future__ import annotations

import json
import unittest
from pathlib import Path

from compiler.stage0.arc0.pipeline import compile_source, run_source


ROOT = Path(__file__).resolve().parents[1]
TASK_DEFINITION = "Implement parameter binding and argument-count checking."
RECORD = ROOT / "docs" / "task-139-parameter-binding.md"
MANIFEST = ROOT / "docs" / "task-139-parameter-binding.json"


def codes(result) -> set[str]:
    return {item.code for item in result.diagnostics.items}


class Task139ParameterBindingTests(unittest.TestCase):
    def test_authoritative_definition_and_evidence_are_recorded(self):
        roadmap = (ROOT / "Arc.md").read_text(encoding="utf-8")
        self.assertIn(f"139. {TASK_DEFINITION}", roadmap)
        self.assertTrue(RECORD.is_file(), f"missing Task139 record: {RECORD}")
        self.assertTrue(MANIFEST.is_file(), f"missing Task139 manifest: {MANIFEST}")
        record = RECORD.read_text(encoding="utf-8")
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        self.assertIn(TASK_DEFINITION, record)
        self.assertEqual(manifest["schema"], "arc-task-139-parameter-binding-v1")
        self.assertEqual(manifest["task"], 139)
        self.assertEqual(manifest["definition"], TASK_DEFINITION)
        self.assertIn(manifest["status"], {"implemented_not_verified", "verified"})
        self.assertTrue(all(manifest["requirements"].values()))
        self.assertEqual(manifest["tests"]["focused_count"], 8)
        self.assertTrue({
            "ordered positional binding",
            "function-local parameter scope",
            "mutable parameter policy",
            "too-few and too-many arity diagnostics",
            "zero-argument function arity",
            "duplicate parameter rejection",
            "argument/parameter type checking",
        } <= set(manifest["tests"]["coverage"]))

    def test_arguments_bind_by_position_to_typed_parameters(self):
        source = (
            "int combine(int tens, int ones) { return tens * 10 + ones; };"
            "public int main() { return combine(4, 7); };"
        )
        result, execution, failure = run_source(source, "Task139ArgumentBinding.Arc")
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.exit_code, 47)

    def test_parameter_binding_is_function_local(self):
        source = (
            "int declares_parameter(int local_value) { return local_value; };"
            "int cannot_see_other_parameter() { return local_value; };"
            "public int main() { return declares_parameter(5); };"
        )
        result = compile_source(source, "Task139ParameterScope.Arc")
        self.assertFalse(result.ok)
        self.assertIn("ARC324", codes(result))

    def test_parameter_bindings_are_mutable_under_the_frozen_task49_policy(self):
        source = (
            "int increment(int value) { value += 2; return value; };"
            "public int main() { return increment(5); };"
        )
        result, execution, failure = run_source(source, "Task139MutableParameter.Arc")
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.exit_code, 7)

    def test_too_few_and_too_many_arguments_report_arc341(self):
        prefix = "int pair(int left, int right) { return left + right; };"
        cases = (
            ("pair(1)", "expects 2 argument(s), got 1"),
            ("pair(1, 2, 3)", "expects 2 argument(s), got 3"),
        )
        for call, message in cases:
            source = prefix + f"public int main() {{ return {call}; }};"
            with self.subTest(call=call):
                result = compile_source(source, "Task139Arity.Arc")
                self.assertFalse(result.ok)
                self.assertIn("ARC341", codes(result))
                self.assertTrue(any(message in item.message for item in result.diagnostics.items))

    def test_zero_parameter_function_accepts_zero_arguments_only(self):
        prefix = "int constant() { return 9; };"
        valid, execution, failure = run_source(
            prefix + "public int main() { return constant(); };",
            "Task139ZeroArity.Arc",
        )
        self.assertTrue(valid.ok, [item.message for item in valid.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.exit_code, 9)

        invalid = compile_source(
            prefix + "public int main() { return constant(1); };",
            "Task139ZeroArityMismatch.Arc",
        )
        self.assertFalse(invalid.ok)
        self.assertIn("ARC341", codes(invalid))

    def test_duplicate_parameter_names_are_rejected(self):
        source = (
            "int duplicate(int value, int value) { return value; };"
            "public int main() { return duplicate(1, 2); };"
        )
        result = compile_source(source, "Task139DuplicateParameter.Arc")
        self.assertFalse(result.ok)
        self.assertIn("ARC307", codes(result))

    def test_argument_types_are_checked_against_parameter_types(self):
        source = (
            "int identity(int value) { return value; };"
            'public int main() { return identity("wrong type"); };'
        )
        result = compile_source(source, "Task139ParameterType.Arc")
        self.assertFalse(result.ok)
        self.assertIn("ARC342", codes(result))


if __name__ == "__main__":
    unittest.main()
