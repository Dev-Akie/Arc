# SPDX-License-Identifier: Apache-2.0

"""Acceptance tests for Global Task 150's limited initializer inference."""

from __future__ import annotations

import json
import os
import unittest
from pathlib import Path

from compiler.stage0.arc0.pipeline import compile_source, run_source


ROOT = Path(__file__).resolve().parents[1]
TASK_DEFINITION = "Implement type inference for local initializers only where specified."
RECORD = ROOT / "docs" / "task-150-local-initializer-inference.md"
MANIFEST = ROOT / "docs" / "task-150-local-initializer-inference.json"


class Task150LocalInitializerInferenceTests(unittest.TestCase):
    def test_authoritative_definition_and_type_policy_are_preserved(self):
        roadmap = (ROOT / "Arc.md").read_text(encoding="utf-8")
        policy = (ROOT / "spec" / "type-annotation-policy.md").read_text(encoding="utf-8").lower()
        type_spec = " ".join(
            (ROOT / "spec" / "type-system.md").read_text(encoding="utf-8").lower().split()
        )
        self.assertIn(f"150. {TASK_DEFINITION}", roadmap)
        normalized_policy = " ".join(policy.split())
        for phrase in (
            "unannotated `var` or `const` binding takes the exact type",
            "non-empty array literal infers a homogeneous array type",
            "empty array literal has no element evidence",
            "function parameters and return types remain explicit",
            "later assignments, control-flow joins, call sites, parameter positions, return statements",
        ):
            self.assertIn(phrase, normalized_policy)
        self.assertIn("inference is initializer-driven and local, not whole-program inference", type_spec)
        self.assertTrue(RECORD.is_file(), f"missing Task150 record: {RECORD}")
        self.assertTrue(MANIFEST.is_file(), f"missing Task150 manifest: {MANIFEST}")

    def test_scalar_local_initializers_infer_their_default_types(self):
        source = '''
int take_int(int value) { return value; };
float take_float(float value) { return value; };
public int main() {
    var integer = 7;
    const ratio = 1.5;
    var truth = true;
    var label = "arc";
    var letter = 'A';
    if (truth) { print(label); print(letter); };
    print(take_float(ratio));
    return take_int(integer);
};
'''
        result, execution, failure = run_source(source, "Task150ScalarInference.Arc")
        self.assertTrue(result.ok, [item.to_dict() for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.output, "arc\nA\n1.5\n")
        self.assertEqual(execution.exit_code, 7)

    def test_nonempty_arrays_infer_homogeneous_element_types(self):
        source = '''
public int main() {
    var values = [1, 2, 3];
    var empty: int[] = [];
    return values[0] + values[2] + empty.length;
};
'''
        result, execution, failure = run_source(source, "Task150ArrayInference.Arc")
        self.assertTrue(result.ok, [item.to_dict() for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.exit_code, 4)

    def test_empty_arrays_need_explicit_context_and_heterogeneous_arrays_fail(self):
        cases = {
            "untyped-empty": ("public int main() { var values = []; return 0; };", "ARC325"),
            "heterogeneous": ("public int main() { var values = [1, 2.0]; return 0; };", "ARC326"),
        }
        for name, (source, code) in cases.items():
            with self.subTest(case=name):
                result = compile_source(source, f"Task150ArrayError{name.title()}.Arc")
                self.assertFalse(result.ok)
                self.assertIn(code, {item.code for item in result.diagnostics.items})

    def test_later_assignments_calls_returns_and_joins_do_not_change_inferred_type(self):
        cases = {
            "assignment": (
                "public int main() { var value = 1; value = 2.0; return 0; };",
                "ARC332",
            ),
            "call-site": (
                "float needs_float(float value) { return value; }; public int main() { var value = 1; needs_float(value); return 0; };",
                "ARC342",
            ),
            "return-site": (
                "float wrong_return() { var value = 1; return value; }; public int main() { return 0; };",
                "ARC312",
            ),
            "control-flow-join": (
                "public int main() { var value = 1; if (true) { value = 2.0; }; return 0; };",
                "ARC332",
            ),
        }
        for name, (source, code) in cases.items():
            with self.subTest(context=name):
                result = compile_source(source, f"Task150FixedInference{name.title()}.Arc")
                self.assertFalse(result.ok)
                self.assertIn(code, {item.code for item in result.diagnostics.items})

    def test_annotations_check_the_initializer_without_changing_its_type(self):
        cases = {
            "keyword-binding": ("public int main() { var value: float = 1; return 0; };", "ARC318"),
            "type-first-binding": ("public int main() { float value = 1; return 0; };", "ARC318"),
        }
        for name, (source, code) in cases.items():
            with self.subTest(declaration=name):
                result = compile_source(source, f"Task150Annotation{name.title()}.Arc")
                self.assertFalse(result.ok)
                self.assertIn(code, {item.code for item in result.diagnostics.items})

    def test_parameters_and_function_returns_are_not_inferred(self):
        cases = {
            "parameter": ("public int main(value) { return 0; };", "ARC252"),
            "return": ("public main() { return 0; };", "ARC252"),
        }
        for name, (source, code) in cases.items():
            with self.subTest(signature=name):
                result = compile_source(source, f"Task150ExplicitSignature{name.title()}.Arc")
                self.assertFalse(result.ok)
                self.assertIn(code, {item.code for item in result.diagnostics.items})

    def test_existing_top_level_initializer_rule_from_task_42_is_preserved(self):
        source = "var module_value = 9; public int main() { return module_value; };"
        result = compile_source(source, "Task150TopLevelCompatibility.Arc")
        self.assertTrue(result.ok, [item.to_dict() for item in result.diagnostics.items])

    def test_generated_audit_and_board_match_task_manifest(self):
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        audit = json.loads((ROOT / "docs" / "task-audit-1-770.json").read_text(encoding="utf-8"))
        board = json.loads((ROOT / "docs" / "project-board.json").read_text(encoding="utf-8"))
        audit_task = next(item for item in audit["records"] if item["task"] == 150)
        board_task = next(task for phase in board["phases"] for task in phase["tasks"] if task["id"] == 150)
        self.assertEqual(manifest["task"], 150)
        self.assertEqual(manifest["definition"], TASK_DEFINITION)
        self.assertIn(manifest["status"], {"implemented_not_verified", "verified"})
        self.assertTrue(all(manifest["requirements"].values()))
        self.assertEqual(audit_task["definition"], TASK_DEFINITION)
        self.assertEqual(board_task["definition"], TASK_DEFINITION)
        self.assertEqual(audit_task["status"], board_task["status"])
        if os.environ.get("ARC_AUDIT_GENERATION") != "1":
            self.assertEqual(audit_task["status"], manifest["status"])


if __name__ == "__main__":
    unittest.main()
