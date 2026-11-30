# SPDX-License-Identifier: Apache-2.0
"""Focused verification for Global Task 51's block syntax policy."""

from __future__ import annotations

import unittest
from pathlib import Path

from compiler.stage0.arc0.formatter import format_source
from compiler.stage0.arc0.ir import IRVerifier
from compiler.stage0.arc0.lowering import lower_program
from compiler.stage0.arc0.pipeline import compile_source, run_source


ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / "docs" / "task-051-block-syntax-policy.md"
SPEC = ROOT / "spec" / "block-policy.md"


NESTED_BLOCK_PROGRAM = """
public int main() {
    var total = 1;
    {
        var inner = 2;
        {
            total += inner;
        };
    };
    return total;
};
"""


class Task51BlockSyntaxTests(unittest.TestCase):
    def test_authoritative_record_and_spec_cover_the_exact_requirement(self):
        self.assertTrue(RECORD.is_file())
        self.assertTrue(SPEC.is_file())
        required_definition = "freeze block syntax using `{` and `}`, including nested blocks."
        for path in (RECORD, SPEC):
            text = " ".join(path.read_text(encoding="utf-8").lower().split())
            self.assertIn(required_definition, text)
            for topic in (
                "nested blocks",
                "opening brace",
                "closing brace",
                "semicolon",
                "arc221",
                "arc222",
            ):
                self.assertIn(topic, text)
        record = RECORD.read_text(encoding="utf-8").lower()
        self.assertIn("reference evaluator remains separate", record)
        self.assertIn("not native compilation", record)

    def test_nested_blocks_execute_and_inner_bindings_do_not_leak(self):
        result, execution, failure = run_source(NESTED_BLOCK_PROGRAM, "Task051Nested.Arc")
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.exit_code, 3)

        rejected = compile_source(
            "public int main() { { var hidden = 1; }; return hidden; };",
            "Task051BlockScope.Arc",
        )
        self.assertFalse(rejected.ok)
        self.assertIn("ARC324", {item.code for item in rejected.diagnostics.items})

    def test_nested_blocks_round_trip_through_formatter_and_verified_ir(self):
        formatted, diagnostics = format_source(NESTED_BLOCK_PROGRAM, "Task051Format.Arc")
        self.assertIsNotNone(formatted, [item.message for item in diagnostics.items])
        self.assertIn("    {", formatted)
        self.assertIn("        {", formatted)
        reparsed, reparsed_diagnostics = format_source(formatted, "Task051Format.Arc")
        self.assertFalse(reparsed_diagnostics.has_errors)
        self.assertEqual(formatted, reparsed)

        compiled = compile_source(NESTED_BLOCK_PROGRAM, "Task051IR.Arc")
        self.assertTrue(compiled.ok, [item.message for item in compiled.diagnostics.items])
        module = lower_program(compiled.program)
        IRVerifier.assert_valid(module)
        main = module.functions[0]
        self.assertTrue(any(block.terminator.kind == "return" for block in main.blocks))
        self.assertTrue(all(block.terminator is not None for block in main.blocks))

    def test_unbalanced_braces_report_stable_block_diagnostics(self):
        missing_closing = compile_source(
            "public int main() { { return 0; };",
            "Task051MissingClosing.Arc",
        )
        self.assertFalse(missing_closing.ok)
        self.assertIn("ARC222", {item.code for item in missing_closing.diagnostics.items})

        missing_opening = compile_source(
            "public int main() }",
            "Task051MissingOpening.Arc",
        )
        self.assertFalse(missing_opening.ok)
        self.assertIn("ARC221", {item.code for item in missing_opening.diagnostics.items})

    def test_nested_block_requires_the_frozen_completed_block_semicolon(self):
        result = compile_source(
            "public int main() { { return 0; } return 1; };",
            "Task051MissingBlockSemicolon.Arc",
        )
        self.assertFalse(result.ok)
        self.assertIn("ARC261", {item.code for item in result.diagnostics.items})


if __name__ == "__main__":
    unittest.main()
