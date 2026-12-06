# SPDX-License-Identifier: Apache-2.0

"""Acceptance tests for Global Task 149 type equality and compatibility."""

from __future__ import annotations

import json
import os
import unittest
from pathlib import Path

from compiler.stage0.arc0.pipeline import compile_source
from compiler.stage0.arc0.semantics import (
    TYPE_REGISTRY,
    UNKNOWN,
    Checker,
    array_of,
    same_type,
)


ROOT = Path(__file__).resolve().parents[1]
TASK_DEFINITION = "Implement type equality and compatibility rules."
RECORD = ROOT / "docs" / "task-149-type-equality-compatibility.md"
MANIFEST = ROOT / "docs" / "task-149-type-equality-compatibility.json"


class Task149TypeEqualityCompatibilityTests(unittest.TestCase):
    def test_authoritative_definition_and_normative_identity_rules_are_recorded(self):
        roadmap = (ROOT / "Arc.md").read_text(encoding="utf-8")
        spec = (ROOT / "spec" / "type-system.md").read_text(encoding="utf-8")
        normalized = " ".join(spec.split()).lower()
        self.assertIn(f"149. {TASK_DEFINITION}", roadmap)
        self.assertIn("int == i64 true", normalized)
        self.assertIn("float == f64", normalized)
        self.assertIn("arrays compare structurally by recursively comparing element types", normalized)
        self.assertIn("there is no implicit numeric promotion", normalized)
        self.assertIn("there is no implicit numeric widening", normalized)
        self.assertIn("annotations check exact compatibility", normalized)
        self.assertTrue(RECORD.is_file(), f"missing Task149 evidence record: {RECORD}")
        self.assertTrue(MANIFEST.is_file(), f"missing Task149 manifest: {MANIFEST}")

        record = " ".join(RECORD.read_text(encoding="utf-8").split()).lower()
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        self.assertIn(TASK_DEFINITION.lower(), record)
        self.assertEqual(manifest["task"], 149)
        self.assertEqual(manifest["definition"], TASK_DEFINITION)
        self.assertIn(manifest["status"], {"implemented_not_verified", "verified"})
        self.assertTrue(all(manifest["requirements"].values()))
        self.assertEqual(manifest["tests"]["test_count"], 7)
        self.assertEqual(len(manifest["tests"]["method_names"]), 7)

    def test_primitive_equality_uses_canonical_tags_and_is_exact(self):
        names = tuple(TYPE_REGISTRY)
        for left_name in names:
            for right_name in names:
                with self.subTest(left=left_name, right=right_name):
                    left = TYPE_REGISTRY[left_name]
                    right = TYPE_REGISTRY[right_name]
                    expected = left.primitive is right.primitive
                    self.assertEqual(same_type(left, right), expected)

        self.assertTrue(same_type(TYPE_REGISTRY["int"], TYPE_REGISTRY["i64"]))
        self.assertTrue(same_type(TYPE_REGISTRY["float"], TYPE_REGISTRY["f64"]))
        for left_name, right_name in (
            ("i8", "i16"),
            ("i32", "u32"),
            ("f32", "f64"),
            ("bool", "i64"),
            ("char", "string"),
            ("void", "bool"),
        ):
            with self.subTest(left=left_name, right=right_name):
                self.assertFalse(same_type(TYPE_REGISTRY[left_name], TYPE_REGISTRY[right_name]))

    def test_array_identity_is_recursive_and_has_no_covariance(self):
        i64 = TYPE_REGISTRY["i64"]
        integer = TYPE_REGISTRY["int"]
        f64 = TYPE_REGISTRY["f64"]
        floating = TYPE_REGISTRY["float"]

        self.assertTrue(same_type(array_of(integer), array_of(i64)))
        self.assertTrue(same_type(array_of(array_of(floating)), array_of(array_of(f64))))
        self.assertFalse(same_type(array_of(TYPE_REGISTRY["i32"]), array_of(TYPE_REGISTRY["u32"])))
        self.assertFalse(same_type(array_of(i64), array_of(TYPE_REGISTRY["i32"])))
        self.assertFalse(same_type(array_of(i64), i64))
        self.assertTrue(same_type(array_of(UNKNOWN), array_of(UNKNOWN)))

    def test_alias_compatibility_is_accepted_at_source_type_check_sites(self):
        source = """
public i64 echo(i64 value) { return value; };
public i64 from_default_int() { return 3; };
public int main() {
    var value: i64 = 1;
    value = echo(value);
    var canonical: i64[] = [1, 2];
    var alias: int[] = canonical;
    switch (value) { option 1 { print("alias matched"); } };
    return value + from_default_int();
};
"""
        result = compile_source(source, "Task149AliasCompatibility.Arc")
        self.assertTrue(result.ok, [item.to_dict() for item in result.diagnostics.items])

    def test_mismatched_types_are_rejected_at_each_implicit_compatibility_site(self):
        cases = {
            "annotation": (
                "public int main() { var value: i32 = 1; return 0; };",
                "ARC318",
            ),
            "assignment": (
                "public int main() { var value = 1; value = 2.0; return 0; };",
                "ARC332",
            ),
            "call": (
                "public i64 take(i64 value) { return value; }; public int main() { return take(1.0); };",
                "ARC342",
            ),
            "return": (
                "public i64 wrong() { return 1.0; }; public int main() { return 0; };",
                "ARC312",
            ),
            "switch-pattern": (
                'public int main() { var value = 1; switch (value) { option 1.0 { print("bad"); } default { print("ok"); } }; return 0; };',
                "ARC313",
            ),
            "array-invariance": (
                "public int main() { var source: i64[] = [1]; var target: i32[] = source; return 0; };",
                "ARC318",
            ),
            "array-literal-elements": (
                "public int main() { var values = [1, 2.0]; return 0; };",
                "ARC326",
            ),
            "arithmetic-operands": (
                "public int main() { var value = 1 + 1.0; return 0; };",
                "ARC328",
            ),
            "comparison-operands": (
                "public int main() { var value = 1 == 1.0; return 0; };",
                "ARC329",
            ),
        }
        for name, (source, expected_code) in cases.items():
            with self.subTest(context=name):
                result = compile_source(source, f"Task149Incompatible{name.title()}.Arc")
                self.assertFalse(result.ok)
                self.assertIn(expected_code, {item.code for item in result.diagnostics.items})

    def test_explicit_conversions_are_separate_from_implicit_compatibility(self):
        accepted = compile_source(
            "public i64 convert() { return (1.0 -> i64); }; public int main() { return convert(); };",
            "Task149ExplicitConversion.Arc",
        )
        self.assertTrue(accepted.ok, [item.to_dict() for item in accepted.diagnostics.items])

        rejected = compile_source(
            "public int main() { var value: i64 = 1.0; return 0; };",
            "Task149ImplicitConversion.Arc",
        )
        self.assertFalse(rejected.ok)
        self.assertIn("ARC318", {item.code for item in rejected.diagnostics.items})
        self.assertTrue(Checker.valid_conversion(TYPE_REGISTRY["f64"], TYPE_REGISTRY["i64"]))
        self.assertTrue(Checker.valid_conversion(array_of(TYPE_REGISTRY["int"]), array_of(TYPE_REGISTRY["i64"])))
        self.assertFalse(Checker.valid_conversion(array_of(TYPE_REGISTRY["i32"]), array_of(TYPE_REGISTRY["u32"])))

    def test_generated_audit_and_board_match_task_manifest(self):
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        audit = json.loads((ROOT / "docs" / "task-audit-1-770.json").read_text(encoding="utf-8"))
        board = json.loads((ROOT / "docs" / "project-board.json").read_text(encoding="utf-8"))
        audit_task = next(item for item in audit["records"] if item["task"] == 149)
        board_task = next(task for phase in board["phases"] for task in phase["tasks"] if task["id"] == 149)
        self.assertEqual(audit_task["definition"], TASK_DEFINITION)
        self.assertEqual(board_task["definition"], TASK_DEFINITION)
        self.assertEqual(audit_task["status"], board_task["status"])
        if os.environ.get("ARC_AUDIT_GENERATION") != "1":
            self.assertEqual(audit_task["status"], manifest["status"])


if __name__ == "__main__":
    unittest.main()
