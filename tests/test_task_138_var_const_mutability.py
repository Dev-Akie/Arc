# SPDX-License-Identifier: Apache-2.0

"""Acceptance tests for Global Task138 var/const mutability."""

from __future__ import annotations

import json
import unittest
from pathlib import Path

from compiler.stage0.arc0.pipeline import compile_source, run_source


ROOT = Path(__file__).resolve().parents[1]
TASK_DEFINITION = "Enforce `var` mutability and `const` reassignment restrictions."
RECORD = ROOT / "docs" / "task-138-var-const-mutability.md"
MANIFEST = ROOT / "docs" / "task-138-var-const-mutability.json"
POLICY = ROOT / "spec" / "binding-policy.md"


def diagnostic_codes(result) -> set[str]:
    return {item.code for item in result.diagnostics.items}


class Task138VarConstMutabilityTests(unittest.TestCase):
    def test_authoritative_definition_and_task49_policy_are_recorded(self):
        roadmap = (ROOT / "Arc.md").read_text(encoding="utf-8")
        self.assertIn(f"138. {TASK_DEFINITION}", roadmap)
        self.assertTrue(RECORD.is_file(), f"missing Task138 record: {RECORD}")
        self.assertTrue(MANIFEST.is_file(), f"missing Task138 manifest: {MANIFEST}")

        record = " ".join(RECORD.read_text(encoding="utf-8").split()).lower()
        policy = " ".join(POLICY.read_text(encoding="utf-8").split()).lower()
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        self.assertIn(TASK_DEFINITION.lower(), record)
        self.assertIn("`var` bindings and function parameters are mutable", policy)
        self.assertIn("`const` bindings", policy)
        self.assertIn("immutable targets use `arc345`", policy)
        self.assertIn("task49", record)
        self.assertEqual(manifest["task"], 138)
        self.assertEqual(manifest["definition"], TASK_DEFINITION)
        self.assertIn(manifest["status"], {"implemented_not_verified", "verified"})
        self.assertTrue(all(manifest["requirements"].values()))

    def test_var_accepts_simple_and_all_frozen_compound_reassignments(self):
        source = """
var shared = 3;
const seed: int = 2;
public int main() {
    var value = seed;
    value = 4;
    value += 2;
    value -= 1;
    value *= 2;
    value /= 2;
    value %= 3;
    shared += value;
    return shared;
};
"""
        result, execution, failure = run_source(source, "Task138MutableBindings.Arc")
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.exit_code, 5)

    def test_const_simple_reassignment_is_rejected_for_local_and_global_bindings(self):
        cases = (
            "public int main() { const fixed = 10; fixed = 11; return fixed; };",
            "const fixed: int = 10; public int main() { fixed = 11; return fixed; };",
        )
        for source in cases:
            with self.subTest(source=source):
                result = compile_source(source, "Task138ConstSimpleAssignment.Arc")
                self.assertFalse(result.ok)
                self.assertIn("ARC345", diagnostic_codes(result))

    def test_const_rejects_each_compound_reassignment_with_arc345(self):
        for operator in ("+=", "-=", "*=", "/=", "%="):
            with self.subTest(operator=operator):
                source = f"public int main() {{ const fixed = 10; fixed {operator} 1; return fixed; }};"
                result = compile_source(source, "Task138ConstCompoundAssignment.Arc")
                self.assertFalse(result.ok)
                self.assertIn("ARC345", diagnostic_codes(result))


if __name__ == "__main__":
    unittest.main()
