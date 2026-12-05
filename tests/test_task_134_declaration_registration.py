# SPDX-License-Identifier: Apache-2.0

"""Acceptance tests for Global Task134 declaration registration."""

from __future__ import annotations

import json
import unittest
from pathlib import Path

from compiler.stage0.arc0.pipeline import compile_source, run_source


ROOT = Path(__file__).resolve().parents[1]
TASK_DEFINITION = "Implement module-level and function-level declaration registration."
RECORD = ROOT / "docs" / "task-134-declaration-registration.md"
MANIFEST = ROOT / "docs" / "task-134-declaration-registration.json"
MODULE_POLICY = ROOT / "spec" / "source-module-policy.md"
SCOPE_POLICY = ROOT / "spec" / "binding-policy.md"


class Task134DeclarationRegistrationTests(unittest.TestCase):
    def test_authoritative_definition_and_arc_01_registration_boundaries(self):
        roadmap = (ROOT / "Arc.md").read_text(encoding="utf-8")
        self.assertIn(f"134. {TASK_DEFINITION}", roadmap)
        for path in (RECORD, MANIFEST, MODULE_POLICY, SCOPE_POLICY):
            self.assertTrue(path.is_file(), f"missing Task134 evidence: {path}")

        record = " ".join(RECORD.read_text(encoding="utf-8").split()).lower()
        module_policy = " ".join(MODULE_POLICY.read_text(encoding="utf-8").split()).lower()
        scope_policy = " ".join(SCOPE_POLICY.read_text(encoding="utf-8").split()).lower()
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        self.assertIn(TASK_DEFINITION.lower(), record)
        self.assertIn("single compilation unit", record)
        self.assertIn("accepts one source file per command invocation", module_policy)
        self.assertIn("multiple source paths", module_policy)
        self.assertIn("function signatures are collected before function bodies", scope_policy)
        self.assertIn("value binding and a function may share a spelling", scope_policy)
        self.assertEqual(manifest["task"], 134)
        self.assertEqual(manifest["definition"], TASK_DEFINITION)
        self.assertIn(manifest["status"], {"implemented_not_verified", "verified"})
        self.assertTrue(all(manifest["requirements"].values()))

    def test_module_value_and_function_local_are_registered_and_resolvable(self):
        source = """
var moduleBase = 40;
private int addModuleBase(int amount) {
    var localResult = amount + moduleBase;
    return localResult;
};
public int main() {
    return addModuleBase(2);
};
"""
        checked = compile_source(source, "Task134ModuleValue.Arc")
        self.assertTrue(checked.ok, [item.message for item in checked.diagnostics.items])

        result, execution, failure = run_source(source, "Task134ModuleValue.Arc")
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.exit_code, 42)

    def test_function_signatures_are_registered_before_bodies_for_forward_calls(self):
        source = """
public int main() {
    return combine(20, 22);
};
private int combine(int left, int right) {
    return left + right;
};
"""
        checked = compile_source(source, "Task134ForwardFunction.Arc")
        self.assertTrue(checked.ok, [item.message for item in checked.diagnostics.items])

        result, execution, failure = run_source(source, "Task134ForwardFunction.Arc")
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.exit_code, 42)

    def test_parameters_and_locals_are_registered_in_separate_function_scopes(self):
        source = """
private int left(int value) {
    var local = value + 1;
    return local;
};
private int right(int value) {
    var local = value + 2;
    return local;
};
public int main() {
    var value = 20;
    return left(value) + right(value);
};
"""
        checked = compile_source(source, "Task134FunctionScopes.Arc")
        self.assertTrue(checked.ok, [item.message for item in checked.diagnostics.items])

        result, execution, failure = run_source(source, "Task134FunctionScopes.Arc")
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.exit_code, 43)

    def test_module_value_and_function_namespaces_remain_distinct(self):
        source = """
var compute = 40;
private int compute() {
    return 2;
};
public int main() {
    return compute + compute();
};
"""
        checked = compile_source(source, "Task134SeparateNamespaces.Arc")
        self.assertTrue(checked.ok, [item.message for item in checked.diagnostics.items])

        result, execution, failure = run_source(source, "Task134SeparateNamespaces.Arc")
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.exit_code, 42)


if __name__ == "__main__":
    unittest.main()
