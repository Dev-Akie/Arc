# SPDX-License-Identifier: Apache-2.0

"""Acceptance tests for Global Task 128 formatter preservation."""

from __future__ import annotations

import json
import unittest
from pathlib import Path

from compiler.stage0.arc0.formatter import format_source
from compiler.stage0.arc0.pipeline import run_source


ROOT = Path(__file__).resolve().parents[1]
TASK_DEFINITION = (
    "Ensure formatting preserves program semantics and does not silently "
    "alter string contents."
)
RECORD = ROOT / "docs" / "task-128-formatter-preservation.md"
SPEC = ROOT / "spec" / "formatter-preservation.md"
MANIFEST = ROOT / "docs" / "task-128-formatter-preservation.json"


class Task128FormatterPreservationTests(unittest.TestCase):
    def test_authoritative_definition_and_evidence_manifest(self):
        roadmap = (ROOT / "Arc.md").read_text(encoding="utf-8")
        self.assertIn(f"128. {TASK_DEFINITION}", roadmap)
        for path in (RECORD, SPEC, MANIFEST):
            self.assertTrue(path.is_file(), f"missing Task 128 evidence: {path}")

        record = " ".join(RECORD.read_text(encoding="utf-8").split())
        specification = SPEC.read_text(encoding="utf-8").lower()
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        self.assertIn(TASK_DEFINITION, record)
        for term in ("reference evaluator", "raw string", "interpolation", "character"):
            self.assertIn(term, specification)
        self.assertEqual(manifest["task"], 128)
        self.assertEqual(manifest["definition"], TASK_DEFINITION)
        self.assertIn(manifest["status"], {"implemented_not_verified", "verified"})
        self.assertTrue(all(manifest["requirements"].values()))

    def assert_format_preserves_reference_output(
        self, source: str, expected: str, expected_exit_code: int = 0
    ) -> None:
        original_result, original_execution, original_failure = run_source(
            source, "Task128Original.Arc"
        )
        self.assertTrue(original_result.ok, [item.to_dict() for item in original_result.diagnostics.items])
        self.assertIsNone(original_failure)
        self.assertEqual(original_execution.output, expected)
        self.assertEqual(original_execution.exit_code, expected_exit_code)

        formatted, diagnostics = format_source(source, "Task128Format.Arc")
        self.assertIsNotNone(formatted, [item.to_dict() for item in diagnostics.items])
        formatted_result, formatted_execution, formatted_failure = run_source(
            formatted, "Task128Formatted.Arc"
        )
        self.assertTrue(
            formatted_result.ok,
            [item.to_dict() for item in formatted_result.diagnostics.items],
        )
        self.assertIsNone(formatted_failure)
        self.assertEqual(formatted_execution.output, original_execution.output)
        self.assertEqual(formatted_execution.output, expected)
        self.assertEqual(formatted_execution.exit_code, original_execution.exit_code)
        self.assertEqual(formatted_execution.exit_code, expected_exit_code)

    def test_control_flow_and_computation_keep_the_same_reference_result(self):
        source = (
            "public int main(){var total=0;"
            "if(true && (1+2==3)){total+=4;}else{total=99;};"
            "repeat index from 1 to 2{total+=index;};"
            "print(total);return total;};"
        )
        self.assert_format_preserves_reference_output(
            source,
            "7\n",
            expected_exit_code=7,
        )

    def test_normal_and_raw_strings_keep_their_exact_runtime_contents(self):
        source = r'''public int main(){print("line\nquote: \" slash: \\");print(r"C:\Arc\{name}\n");return 0;};'''
        expected = "line\nquote: \" slash: " + "\\" + "\n"
        expected += r"C:\Arc\{name}\n" + "\n"
        self.assert_format_preserves_reference_output(source, expected)

    def test_interpolation_unicode_and_literal_braces_keep_their_values(self):
        source = r'''public int main(){var name="Arc";print("Hello {name} {{literal}} \u{1F600} \u{7B}braced\u{7D}");return 0;};'''
        self.assert_format_preserves_reference_output(
            source,
            "Hello Arc {literal} 😀 {braced}\n",
        )

    def test_character_escape_values_remain_valid_and_semantically_equal(self):
        source = r'''public int main(){print('\n');print('\r');print('\t');print('\\');print('\'');return 0;};'''
        expected = "\n\n\r\n\t\n" + "\\" + "\n" + "'\n"
        self.assert_format_preserves_reference_output(source, expected)


if __name__ == "__main__":
    unittest.main()
