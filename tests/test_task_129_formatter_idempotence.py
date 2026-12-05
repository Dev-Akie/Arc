# SPDX-License-Identifier: Apache-2.0

"""Acceptance tests for Global Task 129 formatter idempotence."""

from __future__ import annotations

import json
import unittest
from pathlib import Path

from compiler.stage0.arc0.formatter import format_source
from compiler.stage0.arc0.source import load_source_file


ROOT = Path(__file__).resolve().parents[1]
TASK_DEFINITION = (
    "Add formatter idempotence tests: formatting an already formatted file "
    "changes nothing."
)
RECORD = ROOT / "docs" / "task-129-formatter-idempotence.md"
SPEC = ROOT / "spec" / "formatter-idempotence.md"
MANIFEST = ROOT / "docs" / "task-129-formatter-idempotence.json"


class Task129FormatterIdempotenceTests(unittest.TestCase):
    def test_authoritative_definition_and_evidence_manifest(self):
        roadmap = (ROOT / "Arc.md").read_text(encoding="utf-8")
        self.assertIn(f"129. {TASK_DEFINITION}", roadmap)
        for path in (RECORD, SPEC, MANIFEST):
            self.assertTrue(path.is_file(), f"missing Task 129 evidence: {path}")

        record = " ".join(RECORD.read_text(encoding="utf-8").split())
        specification = SPEC.read_text(encoding="utf-8").lower()
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        self.assertIn(TASK_DEFINITION, record)
        for term in ("idempotence", "examples", "bytes", "second time"):
            self.assertIn(term, specification)
        self.assertEqual(manifest["task"], 129)
        self.assertEqual(manifest["definition"], TASK_DEFINITION)
        self.assertIn(manifest["status"], {"implemented_not_verified", "verified"})
        self.assertTrue(all(manifest["requirements"].values()))

    def assert_idempotent(self, source: str, source_name: str) -> str:
        first, first_diagnostics = format_source(source, source_name)
        self.assertIsNotNone(
            first,
            [item.to_dict() for item in first_diagnostics.items],
        )
        self.assertFalse(first_diagnostics.has_errors)

        second, second_diagnostics = format_source(first, source_name)
        self.assertIsNotNone(
            second,
            [item.to_dict() for item in second_diagnostics.items],
        )
        self.assertFalse(second_diagnostics.has_errors)
        self.assertEqual(second.encode("utf-8"), first.encode("utf-8"))
        return first

    def test_every_current_reference_example_is_byte_idempotent(self):
        examples = sorted((ROOT / "examples").rglob("*.Arc"))
        self.assertTrue(examples, "the beginner reference example corpus is empty")

        for path in examples:
            with self.subTest(example=path.relative_to(ROOT).as_posix()):
                source = load_source_file(path).text
                self.assert_idempotent(source, path.as_posix())

    def test_control_flow_and_nested_blocks_are_byte_idempotent(self):
        source = (
            "public int main(){var total=0;"
            "repeat index from 0 to 1{total+=index;};"
            "if(total==1){total=2;}else{total=3;};"
            "switch(total){option 2{total=4;}default{total=5;}};"
            "while(false){break;};do{total+=1;}while(false);"
            "{var inner=0;total+=inner;};return total;};"
        )
        self.assert_idempotent(source, "Task129ControlFlow.Arc")

    def test_strings_unicode_interpolation_and_character_escapes_are_byte_idempotent(self):
        source = r'''public int main(){print("line\nquote: \" slash: \\");print(r"C:\Arc\{name}\n");print("{{literal}} \u{1F600}");print('\n');print('\r');print('\t');print('\\');print('\'');return 0;};'''
        self.assert_idempotent(source, "Task129Literals.Arc")


if __name__ == "__main__":
    unittest.main()
