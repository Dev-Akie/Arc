# SPDX-License-Identifier: Apache-2.0
"""Focused verification for Global Task 50's scope and name-resolution policy."""

from __future__ import annotations

import unittest
from pathlib import Path

from compiler.stage0.arc0.pipeline import compile_source, run_source


ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / "docs" / "task-050-scope-visibility-policy.md"
SPEC = ROOT / "spec" / "binding-policy.md"


class Task50ScopeVisibilityTests(unittest.TestCase):
    def test_authoritative_record_and_spec_cover_each_task_requirement(self):
        self.assertTrue(RECORD.is_file())
        self.assertTrue(SPEC.is_file())
        required_definition = (
            "freeze scope nesting, visibility, declaration-before-use rules, "
            "and name-resolution precedence"
        )
        for path in (RECORD, SPEC):
            text = " ".join(path.read_text(encoding="utf-8").lower().split())
            self.assertIn(required_definition, text)
            for topic in (
                "scope nesting",
                "visibility",
                "declaration-before-use",
                "name-resolution precedence",
                "nearest",
                "forward",
                "arc323",
                "arc324",
            ):
                self.assertIn(topic, text)
        record = RECORD.read_text(encoding="utf-8").lower()
        self.assertIn("reference evaluator remains separate", record)
        self.assertIn("not native compilation", record)

    def test_nested_scopes_use_nearest_binding_and_do_not_leak(self):
        source = """
public int main() {
    var value = 1;
    if (true) {
        var value = 2;
        if (true) {
            return value;
        };
    };
    return value;
};
"""
        result, execution, failure = run_source(source, "Task050Scopes.Arc")
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.exit_code, 2)

        rejected = compile_source(
            "public int main() { return value; var value = 1; };",
            "Task050LocalDeclarationOrder.Arc",
        )
        self.assertFalse(rejected.ok)
        self.assertIn("ARC324", {item.code for item in rejected.diagnostics.items})

    def test_functions_are_module_visible_for_forward_calls_and_recursion(self):
        source = """
public int main() {
    return privateHelper() + protectedHelper();
};
private int privateHelper() {
    return 2;
};
protected int protectedHelper() {
    return 3;
};
"""
        result, execution, failure = run_source(source, "Task050Visibility.Arc")
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.exit_code, 5)

    def test_function_and_value_namespaces_have_explicit_precedence(self):
        source = """
int helper() {
    return 7;
};
public int main() {
    var helper = 3;
    return helper();
};
"""
        result, execution, failure = run_source(source, "Task050Namespaces.Arc")
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.exit_code, 7)

        bare_name = compile_source(
            "int helper() { return 7; }; public int main() { return helper; };",
            "Task050BareFunction.Arc",
        )
        self.assertFalse(bare_name.ok)
        self.assertIn("ARC323", {item.code for item in bare_name.diagnostics.items})

    def test_builtins_and_global_values_follow_the_documented_lookup_boundary(self):
        source = """
var total = 4;
public int main() {
    var print = 99;
    print(total);
    return total;
};
"""
        result, execution, failure = run_source(source, "Task050Builtins.Arc")
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.output, "4\n")
        self.assertEqual(execution.exit_code, 4)

        global_after_use = compile_source(
            "public int main() { return total; }; var total = 4;",
            "Task050GlobalDeclarationOrder.Arc",
        )
        self.assertFalse(global_after_use.ok)
        self.assertIn("ARC324", {item.code for item in global_after_use.diagnostics.items})


if __name__ == "__main__":
    unittest.main()
