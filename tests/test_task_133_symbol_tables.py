# SPDX-License-Identifier: Apache-2.0

"""Acceptance tests for Global Task133 lexical scope stacks and symbols."""

from __future__ import annotations

import json
import unittest
from pathlib import Path

from compiler.stage0.arc0.pipeline import compile_source, run_source


ROOT = Path(__file__).resolve().parents[1]
TASK_DEFINITION = "Implement symbol tables and lexical scope stacks."
RECORD = ROOT / "docs" / "task-133-symbol-tables.md"
MANIFEST = ROOT / "docs" / "task-133-symbol-tables.json"
SCOPE_POLICY = ROOT / "spec" / "binding-policy.md"


class Task133SymbolTableTests(unittest.TestCase):
    def test_authoritative_definition_and_scope_evidence_exist(self):
        roadmap = (ROOT / "Arc.md").read_text(encoding="utf-8")
        self.assertIn(f"133. {TASK_DEFINITION}", roadmap)
        for path in (RECORD, MANIFEST, SCOPE_POLICY):
            self.assertTrue(path.is_file(), f"missing Task133 evidence: {path}")

        record = " ".join(RECORD.read_text(encoding="utf-8").split()).lower()
        policy = " ".join(SCOPE_POLICY.read_text(encoding="utf-8").split()).lower()
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        self.assertIn(TASK_DEFINITION.lower(), record)
        for phrase in ("lexical scopes", "nearest binding", "loop-scoped", "symbol table"):
            self.assertIn(phrase, record)
        self.assertIn("each block creates a child scope", policy)
        self.assertIn("nearest binding", policy)
        self.assertEqual(manifest["task"], 133)
        self.assertEqual(manifest["definition"], TASK_DEFINITION)
        self.assertIn(manifest["status"], {"implemented_not_verified", "verified"})
        self.assertTrue(all(manifest["requirements"].values()))

    def test_nested_and_sibling_scopes_resolve_nearest_binding_without_leaking(self):
        source = """
public int main() {
    var value = 10;
    if (true) {
        var value = value + 1;
        if (true) {
            var value = value + 1;
            print(value);
        };
        print(value);
    };
    if (true) {
        var value = value + 2;
        print(value);
    };
    return value;
};
"""
        checked = compile_source(source, "Task133NestedScopes.Arc")
        self.assertTrue(checked.ok, [item.message for item in checked.diagnostics.items])

        result, execution, failure = run_source(source, "Task133NestedScopes.Arc")

        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.output, "12\n11\n12\n")
        self.assertEqual(execution.exit_code, 10)

    def test_function_parameter_is_visible_to_body_scope_shadow_initializer(self):
        source = """
private int bump(int value) {
    var value = value + 1;
    return value;
};
public int main() {
    return bump(4);
};
"""
        result, execution, failure = run_source(source, "Task133ParameterScope.Arc")

        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.exit_code, 5)

    def test_repeat_each_symbols_are_visible_in_body_and_not_after_loop(self):
        source = """
public int main() {
    var total = 0;
    repeat each (index, item) in [1, 2] {
        total += item + index;
    };
    return total;
};
"""
        result, execution, failure = run_source(source, "Task133LoopScope.Arc")

        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.exit_code, 4)

        for name in ("index", "item"):
            with self.subTest(name=name):
                rejected = compile_source(
                    "public int main() { repeat each (index, item) in [1] {}; return "
                    + name
                    + "; };",
                    f"Task133LoopLeak{name.title()}.Arc",
                )
                self.assertFalse(rejected.ok)
                self.assertIn("ARC324", {item.code for item in rejected.diagnostics.items})


if __name__ == "__main__":
    unittest.main()
