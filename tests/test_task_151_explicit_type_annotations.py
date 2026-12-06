# SPDX-License-Identifier: Apache-2.0
"""Acceptance tests for Global Task 151's explicit type annotations."""

from __future__ import annotations

import json
import os
import unittest
from pathlib import Path

from compiler.stage0.arc0.pipeline import compile_source, run_source


ROOT = Path(__file__).resolve().parents[1]
TASK_DEFINITION = "Implement explicit type annotation checking."
RECORD = ROOT / "docs" / "task-151-explicit-type-annotations.md"
MANIFEST = ROOT / "docs" / "task-151-explicit-type-annotations.json"


class Task151ExplicitTypeAnnotationTests(unittest.TestCase):
    def test_authoritative_definition_and_frozen_annotation_policy_are_preserved(self):
        roadmap = (ROOT / "Arc.md").read_text(encoding="utf-8")
        policy = (ROOT / "spec" / "type-annotation-policy.md").read_text(encoding="utf-8").lower()
        type_system = (ROOT / "spec" / "type-system.md").read_text(encoding="utf-8").lower()
        normalized_policy = " ".join(policy.split())

        self.assertIn(f"151. {TASK_DEFINITION}", roadmap)
        for phrase in (
            "every annotation names a type in the frozen arc 0.1 registry",
            "the match is exact under the existing canonical aliases",
            "there is no numeric widening",
            "an explicit array annotation supplies the only contextual type",
            "function return types and parameter types are never inferred",
        ):
            self.assertIn(phrase, normalized_policy)
        self.assertIn("annotations check exact compatibility", type_system)
        self.assertTrue(RECORD.is_file(), f"missing Task151 record: {RECORD}")
        self.assertTrue(MANIFEST.is_file(), f"missing Task151 manifest: {MANIFEST}")

    def test_annotated_bindings_signatures_aliases_and_empty_arrays_are_accepted(self):
        source = """
int echo(i64 value) { return value; };
public int main() {
    var first: i64 = 4;
    const second: int = echo(first);
    float ratio = 1.5;
    var values: int[] = [first, second];
    var empty: i64[] = [];
    print(ratio);
    return second + values[1] + empty.length;
};
"""
        result, execution, failure = run_source(source, "Task151AcceptedAnnotations.Arc")
        self.assertTrue(result.ok, [item.to_dict() for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.output, "1.5\n")
        self.assertEqual(execution.exit_code, 8)

    def test_annotations_reject_unknown_or_invalid_type_names(self):
        cases = {
            "unknown-keyword-binding": (
                "public int main() { var value: Missing = 1; return 0; };",
                "ARC300",
            ),
            "unknown-function-return": (
                "Missing identity(int value) { return value; }; public int main() { return 0; };",
                "ARC300",
            ),
            "invalid-void-array": (
                "public int main() { var values: void[] = []; return 0; };",
                "ARC301",
            ),
            "void-binding": (
                "public int main() { var value: void = print(1); return 0; };",
                "ARC319",
            ),
        }
        for name, (source, diagnostic) in cases.items():
            with self.subTest(annotation=name):
                result = compile_source(source, f"Task151InvalidType{name.title()}.Arc")
                self.assertFalse(result.ok)
                self.assertIn(diagnostic, {item.code for item in result.diagnostics.items})

    def test_annotations_require_exact_types_and_do_not_convert_initializers(self):
        cases = {
            "var-no-numeric-widening": (
                "public int main() { var value: float = 1; return 0; };",
                "ARC318",
            ),
            "const-no-numeric-narrowing": (
                "public int main() { const value: u8 = 1; return 0; };",
                "ARC318",
            ),
            "type-first-no-conversion": (
                "public int main() { float value = 1; return 0; };",
                "ARC318",
            ),
            "array-element-type-is-exact": (
                "public int main() { var values: float[] = [1]; return 0; };",
                "ARC318",
            ),
            "heterogeneous-annotated-array": (
                "public int main() { var values: int[] = [1, 2.0]; return 0; };",
                "ARC326",
            ),
        }
        for name, (source, diagnostic) in cases.items():
            with self.subTest(annotation=name):
                result = compile_source(source, f"Task151Mismatch{name.title()}.Arc")
                self.assertFalse(result.ok)
                self.assertIn(diagnostic, {item.code for item in result.diagnostics.items})

    def test_only_array_annotations_contextualize_empty_array_literals(self):
        accepted = "public int main() { var values: int[] = []; return values.length; };"
        result = compile_source(accepted, "Task151EmptyArrayContext.Arc")
        self.assertTrue(result.ok, [item.to_dict() for item in result.diagnostics.items])

        rejected = {
            "scalar-annotation": "public int main() { var value: int = []; return 0; };",
            "unannotated": "public int main() { var value = []; return 0; };",
        }
        for name, source in rejected.items():
            with self.subTest(context=name):
                result = compile_source(source, f"Task151NoArrayContext{name.title()}.Arc")
                self.assertFalse(result.ok)
                self.assertIn("ARC325", {item.code for item in result.diagnostics.items})

    def test_required_function_annotations_remain_explicit(self):
        cases = {
            "parameter": "public int main(value) { return 0; };",
            "return": "public main() { return 0; };",
        }
        for name, source in cases.items():
            with self.subTest(signature=name):
                result = compile_source(source, f"Task151MissingSignatureAnnotation{name.title()}.Arc")
                self.assertFalse(result.ok)
                self.assertIn("ARC252", {item.code for item in result.diagnostics.items})

    def test_generated_audit_and_project_board_match_the_task_manifest(self):
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        audit = json.loads((ROOT / "docs" / "task-audit-1-770.json").read_text(encoding="utf-8"))
        board = json.loads((ROOT / "docs" / "project-board.json").read_text(encoding="utf-8"))
        audit_task = next(item for item in audit["records"] if item["task"] == 151)
        board_task = next(task for phase in board["phases"] for task in phase["tasks"] if task["id"] == 151)

        self.assertEqual(manifest["task"], 151)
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
