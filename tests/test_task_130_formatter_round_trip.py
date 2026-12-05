# SPDX-License-Identifier: Apache-2.0

"""Acceptance tests for Global Task 130 formatter AST round-trips."""

from __future__ import annotations

import json
import unittest
from pathlib import Path

from compiler.stage0.arc0.ast import ast_to_data
from compiler.stage0.arc0.formatter import format_source
from compiler.stage0.arc0.pipeline import compile_source
from compiler.stage0.arc0.source import load_source_file


ROOT = Path(__file__).resolve().parents[1]
TASK_DEFINITION = "Add formatter round-trip tests: formatting and reparsing preserves the AST."
RECORD = ROOT / "docs" / "task-130-formatter-round-trip.md"
SPEC = ROOT / "spec" / "formatter-round-trip.md"
MANIFEST = ROOT / "docs" / "task-130-formatter-round-trip.json"


class Task130FormatterRoundTripTests(unittest.TestCase):
    def test_authoritative_definition_and_evidence_manifest(self):
        roadmap = (ROOT / "Arc.md").read_text(encoding="utf-8")
        self.assertIn(f"130. {TASK_DEFINITION}", roadmap)
        for path in (RECORD, SPEC, MANIFEST):
            self.assertTrue(path.is_file(), f"missing Task 130 evidence: {path}")

        record = " ".join(RECORD.read_text(encoding="utf-8").split())
        specification = SPEC.read_text(encoding="utf-8").lower()
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        self.assertIn(TASK_DEFINITION, record)
        for term in ("ast_to_data", "reparse", "documentation", "examples"):
            self.assertIn(term, specification)
        self.assertEqual(manifest["task"], 130)
        self.assertEqual(manifest["definition"], TASK_DEFINITION)
        self.assertIn(manifest["status"], {"implemented_not_verified", "verified"})
        self.assertTrue(all(manifest["requirements"].values()))

    def assert_ast_round_trip(self, source: str, source_name: str) -> str:
        original = compile_source(source, source_name)
        self.assertTrue(
            original.ok,
            [item.to_dict() for item in original.diagnostics.items],
        )

        formatted, format_diagnostics = format_source(source, source_name)
        self.assertIsNotNone(
            formatted,
            [item.to_dict() for item in format_diagnostics.items],
        )
        self.assertFalse(format_diagnostics.has_errors)

        reparsed = compile_source(formatted, source_name)
        self.assertTrue(
            reparsed.ok,
            [item.to_dict() for item in reparsed.diagnostics.items],
        )
        self.assertEqual(ast_to_data(reparsed.program), ast_to_data(original.program))
        return formatted

    def test_every_current_reference_example_preserves_its_ast(self):
        examples = sorted((ROOT / "examples").rglob("*.Arc"))
        self.assertTrue(examples, "the beginner reference example corpus is empty")
        for path in examples:
            with self.subTest(example=path.relative_to(ROOT).as_posix()):
                source = load_source_file(path).text
                self.assert_ast_round_trip(source, path.as_posix())

    def test_control_flow_expressions_literals_and_documentation_preserve_ast(self):
        source = r'''/// Shared seed documentation
const seed: int = 1;
/// Main entry documentation
public int main() {
    /// Local accumulator documentation
    var total = seed;
    repeat index from 0 to 2 step 1 { total += index; };
    const values: int[] = [2, 3];
    var first = values[0];
    repeat each (index, value) in values { total += value; };
    if (!false && (first > 0)) { total = total; }
    else if (total == 0) { total = 1; }
    else { total = 2; };
    switch (total) {
        option 4, 5 if true { total += 1; }
        default { total = 0; }
    };
    while (false) { break; };
    do { total += 0; } while (false);
    { var nested = total; total = nested; };
    print("value={total} {{literal}} \u{1F600}");
    print(r"C:\Arc\{raw}\n");
    print('\\');
    print(values.length -> string);
    return total;
};
'''
        self.assert_ast_round_trip(source, "Task130FullSubset.Arc")

    def test_numeric_spelling_and_explicit_conversion_preserve_ast(self):
        source = (
            "public int main(){var value=42;print(value -> string);"
            "print(0x2A);print(0b101010);return value;};"
        )
        self.assert_ast_round_trip(source, "Task130Literals.Arc")


if __name__ == "__main__":
    unittest.main()
