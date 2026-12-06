# SPDX-License-Identifier: Apache-2.0

"""Acceptance tests for canonical internal Arc 0.1 primitive representations."""

from __future__ import annotations

import json
import os
import unittest
from pathlib import Path

from compiler.stage0.arc0 import semantics


ROOT = Path(__file__).resolve().parents[1]
TASK_DEFINITION = "Define canonical internal representations for every primitive type."
RECORD = ROOT / "docs" / "task-148-canonical-type-representations.md"
MANIFEST = ROOT / "docs" / "task-148-canonical-type-representations.json"

CANONICAL_PRIMITIVE_NAMES = {
    "bool",
    "i8",
    "i16",
    "i32",
    "i64",
    "i128",
    "u8",
    "u16",
    "u32",
    "u64",
    "u128",
    "f32",
    "f64",
    "string",
    "char",
    "void",
}
SOURCE_TYPE_NAMES = CANONICAL_PRIMITIVE_NAMES | {"int", "float"}


class Task148CanonicalTypeRepresentationTests(unittest.TestCase):
    def test_authoritative_definition_and_complete_type_inventory_are_recorded(self):
        roadmap = (ROOT / "Arc.md").read_text(encoding="utf-8")
        spec = (ROOT / "spec" / "type-system.md").read_text(encoding="utf-8")
        normalized_spec = " ".join(spec.split())
        self.assertIn(f"148. {TASK_DEFINITION}", roadmap)
        self.assertIn("Primitive type inventory", spec)
        for name in CANONICAL_PRIMITIVE_NAMES:
            with self.subTest(name=name):
                self.assertIn(f"`{name}`", spec)
        self.assertIn("int` is the stable signed 64-bit (`i64`) spelling", normalized_spec)
        self.assertIn("float` is the stable binary64 (`f64`) spelling", normalized_spec)
        for deferred in ("byte", "unit", "null"):
            with self.subTest(deferred=deferred):
                self.assertIn(f"`{deferred}` is deferred", normalized_spec)
        self.assertTrue(RECORD.is_file(), f"missing Task148 record: {RECORD}")
        self.assertTrue(MANIFEST.is_file(), f"missing Task148 manifest: {MANIFEST}")

        record = " ".join(RECORD.read_text(encoding="utf-8").split()).lower()
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        self.assertIn(TASK_DEFINITION.lower(), record)
        self.assertEqual(manifest["task"], 148)
        self.assertEqual(manifest["definition"], TASK_DEFINITION)
        self.assertIn(manifest["status"], {"implemented_not_verified", "verified"})
        self.assertEqual(set(manifest["canonical_primitive_names"]), CANONICAL_PRIMITIVE_NAMES)
        self.assertEqual(set(manifest["source_type_names"]), SOURCE_TYPE_NAMES)
        self.assertTrue(all(manifest["requirements"].values()))

    def test_every_arc_01_primitive_has_its_canonical_representation_tag(self):
        self.assertTrue(hasattr(semantics, "PrimitiveKind"))
        self.assertTrue(hasattr(semantics, "CANONICAL_PRIMITIVE_NAMES"))
        self.assertTrue(hasattr(semantics, "CANONICAL_PRIMITIVE_TYPES"))
        self.assertEqual(set(semantics.CANONICAL_PRIMITIVE_NAMES), CANONICAL_PRIMITIVE_NAMES)
        self.assertEqual(
            {kind.value for kind in semantics.PrimitiveKind},
            CANONICAL_PRIMITIVE_NAMES,
        )
        for name in CANONICAL_PRIMITIVE_NAMES:
            with self.subTest(name=name):
                representation = semantics.TYPE_REGISTRY[name].primitive
                self.assertIs(representation, semantics.PrimitiveKind(name))
                self.assertIs(
                    semantics.CANONICAL_PRIMITIVE_TYPES[representation],
                    semantics.TYPE_REGISTRY[name],
                )
                self.assertEqual(semantics.canonical_type_name(semantics.TYPE_REGISTRY[name]), name)
        with self.assertRaises(TypeError):
            semantics.CANONICAL_PRIMITIVE_TYPES[semantics.PrimitiveKind.BOOL] = semantics.UNKNOWN

    def test_aliases_share_canonical_tags_and_keep_their_source_spelling(self):
        int_type = semantics.TYPE_REGISTRY["int"]
        i64_type = semantics.TYPE_REGISTRY["i64"]
        float_type = semantics.TYPE_REGISTRY["float"]
        f64_type = semantics.TYPE_REGISTRY["f64"]

        self.assertIs(int_type.primitive, i64_type.primitive)
        self.assertIs(float_type.primitive, f64_type.primitive)
        self.assertEqual(int_type.primitive.value, "i64")
        self.assertEqual(float_type.primitive.value, "f64")
        self.assertEqual(int_type.name, "int")
        self.assertEqual(float_type.name, "float")
        self.assertEqual(i64_type.name, "i64")
        self.assertEqual(f64_type.name, "f64")
        self.assertEqual(semantics.canonical_type_name(int_type), "i64")
        self.assertEqual(semantics.canonical_type_name(float_type), "f64")

    def test_source_registry_is_exact_and_internal_composite_types_are_not_primitives(self):
        self.assertEqual(set(semantics.TYPE_REGISTRY), SOURCE_TYPE_NAMES)
        for deferred in ("byte", "unit", "null"):
            with self.subTest(deferred=deferred):
                self.assertNotIn(deferred, semantics.TYPE_REGISTRY)

        unknown = semantics.TYPE_REGISTRY.get("unknown", semantics.UNKNOWN)
        self.assertIsNone(unknown.primitive)
        array_type = semantics.array_of(semantics.TYPE_REGISTRY["char"])
        self.assertIsNone(array_type.primitive)
        self.assertIs(array_type.element, semantics.TYPE_REGISTRY["char"])
        self.assertIsNone(semantics.array_of(semantics.UNKNOWN).primitive)

    def test_generated_audit_and_board_match_task_manifest(self):
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        audit = json.loads((ROOT / "docs" / "task-audit-1-770.json").read_text(encoding="utf-8"))
        board = json.loads((ROOT / "docs" / "project-board.json").read_text(encoding="utf-8"))
        audit_task = next(item for item in audit["records"] if item["task"] == 148)
        board_task = next(task for phase in board["phases"] for task in phase["tasks"] if task["id"] == 148)
        self.assertEqual(audit_task["definition"], TASK_DEFINITION)
        self.assertEqual(board_task["definition"], TASK_DEFINITION)
        self.assertEqual(audit_task["status"], board_task["status"])
        if os.environ.get("ARC_AUDIT_GENERATION") != "1":
            self.assertEqual(audit_task["status"], manifest["status"])


if __name__ == "__main__":
    unittest.main()
