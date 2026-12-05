# SPDX-License-Identifier: Apache-2.0

"""Acceptance tests for Global Task137 declaration-before-use policy."""

from __future__ import annotations

import json
import unittest
from pathlib import Path

from compiler.stage0.arc0.pipeline import compile_source, run_source


ROOT = Path(__file__).resolve().parents[1]
TASK_DEFINITION = "Enforce declaration-before-use if that is the frozen language rule."
RECORD = ROOT / "docs" / "task-137-declaration-before-use.md"
MANIFEST = ROOT / "docs" / "task-137-declaration-before-use.json"
POLICY = ROOT / "spec" / "binding-policy.md"


def diagnostic_codes(result) -> set[str]:
    return {item.code for item in result.diagnostics.items}


class Task137DeclarationBeforeUseTests(unittest.TestCase):
    def test_authoritative_rule_and_evidence_are_recorded(self):
        roadmap = (ROOT / "Arc.md").read_text(encoding="utf-8")
        self.assertIn(f"137. {TASK_DEFINITION}", roadmap)
        self.assertTrue(RECORD.is_file(), f"missing Task137 record: {RECORD}")
        self.assertTrue(MANIFEST.is_file(), f"missing Task137 manifest: {MANIFEST}")

        record = " ".join(RECORD.read_text(encoding="utf-8").split()).lower()
        policy = " ".join(POLICY.read_text(encoding="utf-8").split()).lower()
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        self.assertIn(TASK_DEFINITION.lower(), record)
        self.assertIn("value declarations are sequential", policy)
        self.assertIn("produces `arc324`", policy)
        self.assertIn("self-read during its own initializer", policy)
        self.assertIn("arc353", policy)
        self.assertIn("function signatures are collected before function bodies", policy)
        self.assertEqual(manifest["task"], 137)
        self.assertEqual(manifest["definition"], TASK_DEFINITION)
        self.assertIn(manifest["status"], {"implemented_not_verified", "verified"})
        self.assertTrue(all(manifest["requirements"].values()))

    def test_local_value_is_unavailable_before_its_declaration(self):
        result = compile_source(
            "public int main() { return later; var later = 42; };",
            "Task137LocalBeforeDeclaration.Arc",
        )
        self.assertFalse(result.ok)
        self.assertIn("ARC324", diagnostic_codes(result))

    def test_global_value_is_unavailable_before_its_declaration(self):
        result = compile_source(
            "public int main() { return total; }; var total = 42;",
            "Task137GlobalBeforeDeclaration.Arc",
        )
        self.assertFalse(result.ok)
        self.assertIn("ARC324", diagnostic_codes(result))

    def test_self_read_in_initializer_keeps_its_distinct_diagnostic(self):
        result = compile_source(
            "public int main() { var value = value + 1; return value; };",
            "Task137SelfInitialization.Arc",
        )
        self.assertFalse(result.ok)
        self.assertIn("ARC353", diagnostic_codes(result))
        self.assertNotIn("ARC324", diagnostic_codes(result))

    def test_function_forward_reference_is_not_a_value_declaration_exception(self):
        source = """
public int main() {
    return laterFunction();
};
private int laterFunction() {
    return 42;
};
"""
        result, execution, failure = run_source(source, "Task137FunctionForwardReference.Arc")
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.exit_code, 42)


if __name__ == "__main__":
    unittest.main()
