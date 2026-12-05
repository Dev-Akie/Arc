# SPDX-License-Identifier: Apache-2.0

"""Acceptance tests for Global Task 141 definite local initialization."""

from __future__ import annotations

import json
import unittest
from pathlib import Path

from compiler.stage0.arc0.pipeline import compile_source, run_source


ROOT = Path(__file__).resolve().parents[1]
TASK_DEFINITION = "Implement definite initialization analysis for local variables."
RECORD = ROOT / "docs" / "task-141-definite-initialization.md"
MANIFEST = ROOT / "docs" / "task-141-definite-initialization.json"


def codes(result) -> set[str]:
    return {item.code for item in result.diagnostics.items}


class Task141DefiniteInitializationTests(unittest.TestCase):
    def test_authoritative_definition_and_evidence_are_recorded(self):
        roadmap = (ROOT / "Arc.md").read_text(encoding="utf-8")
        self.assertIn(f"141. {TASK_DEFINITION}", roadmap)
        self.assertTrue(RECORD.is_file(), f"missing Task141 record: {RECORD}")
        self.assertTrue(MANIFEST.is_file(), f"missing Task141 manifest: {MANIFEST}")
        record = RECORD.read_text(encoding="utf-8")
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        self.assertIn(TASK_DEFINITION, record)
        self.assertEqual(manifest["schema"], "arc-task-141-definite-initialization-v1")
        self.assertEqual(manifest["task"], 141)
        self.assertEqual(manifest["definition"], TASK_DEFINITION)
        self.assertIn(manifest["status"], {"implemented_not_verified", "verified"})
        self.assertTrue(all(manifest["requirements"].values()))
        self.assertEqual(manifest["tests"]["focused_count"], 7)
        self.assertTrue({
            "required initializer across var const and type-first declarations",
            "initialized declaration order and mutable var updates",
            "ARC353 self-read detection across declaration forms and nested expressions",
            "initialized outer binding used during nested shadow initialization",
            "ARC324 for a later declaration rather than ARC353",
            "function parameter initializes a local before its first read",
        } <= set(manifest["tests"]["coverage"]))

    def test_all_local_declaration_forms_require_an_initializer(self):
        cases = (
            ("public int main() { var missing; return 0; };", "ARC210"),
            ("public int main() { const missing; return 0; };", "ARC210"),
            ("public int main() { int missing; return 0; };", "ARC214"),
        )
        for source, expected in cases:
            with self.subTest(code=expected, source=source):
                result = compile_source(source, "Task141MissingInitializer.Arc")
                self.assertFalse(result.ok)
                self.assertIn(expected, codes(result))

    def test_initialized_local_values_are_available_to_later_declarations_and_updates(self):
        source = (
            "public int main() { var first = 1; const second = first + 2; "
            "int third = second + 3; first += 1; return first + second + third; };"
        )
        result, execution, failure = run_source(source, "Task141InitializedSequence.Arc")
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.exit_code, 11)

    def test_self_reads_in_var_const_type_first_and_nested_call_initializers_report_arc353(self):
        prefix = "int identity(int value) { return value; };"
        cases = (
            "public int main() { var value = value + 1; return 0; };",
            "public int main() { const value = value; return 0; };",
            "public int main() { int value = value; return 0; };",
            "public int main() { var value = identity(value); return 0; };",
        )
        for source in cases:
            with self.subTest(source=source):
                result = compile_source(prefix + source, "Task141SelfRead.Arc")
                self.assertFalse(result.ok)
                self.assertIn("ARC353", codes(result))

    def test_nested_shadow_initializer_reads_the_initialized_outer_binding(self):
        source = (
            "public int main() { var value = 3; if (true) { "
            "var value = value + 1; return value; }; return 0; };"
        )
        result, execution, failure = run_source(source, "Task141InitializedShadow.Arc")
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.exit_code, 4)

    def test_read_before_declaration_remains_arc324_not_self_initialization(self):
        source = "public int main() { var first = later; var later = 2; return 0; };"
        result = compile_source(source, "Task141DeclarationOrder.Arc")
        self.assertFalse(result.ok)
        self.assertIn("ARC324", codes(result))
        self.assertNotIn("ARC353", codes(result))

    def test_function_parameter_can_initialize_a_local_before_its_first_read(self):
        source = (
            "int copy(int input) { var local = input; return local; };"
            "public int main() { return copy(9) - 9; };"
        )
        result, execution, failure = run_source(source, "Task141ParameterInitializedLocal.Arc")
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.exit_code, 0)


if __name__ == "__main__":
    unittest.main()
