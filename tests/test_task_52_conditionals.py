# SPDX-License-Identifier: Apache-2.0
"""Focused verification for Global Task 52's conditional policy."""

from __future__ import annotations

import unittest
from pathlib import Path

from compiler.stage0.arc0.formatter import format_source
from compiler.stage0.arc0.ir import IRVerifier
from compiler.stage0.arc0.lowering import lower_program
from compiler.stage0.arc0.pipeline import compile_source, run_source


ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / "docs" / "task-052-conditional-policy.md"
SPEC = ROOT / "spec" / "control-flow-policy.md"


CONDITIONAL_PROGRAM = """
public int main() {
    var result = 0;
    if (false) {
        result = 1;
    } else if (true) {
        if (false) {
            result = 2;
        } else {
            result = 3;
        };
    } else {
        result = 4;
    };
    return result;
};
"""


class Task52ConditionalTests(unittest.TestCase):
    def test_authoritative_record_and_spec_cover_the_exact_requirement(self):
        self.assertTrue(RECORD.is_file())
        self.assertTrue(SPEC.is_file())
        required_definition = (
            "freeze `if`, `else if`, `else`, nested conditionals, and the required "
            "semicolon after the complete conditional."
        )
        for path in (RECORD, SPEC):
            text = " ".join(path.read_text(encoding="utf-8").lower().split())
            self.assertIn(required_definition, text)
            for topic in (
                "if",
                "else if",
                "else",
                "nested conditionals",
                "complete conditional",
                "semicolon",
                "arc223",
                "arc348",
            ):
                self.assertIn(topic, text)
        record = RECORD.read_text(encoding="utf-8").lower()
        self.assertIn("reference evaluator remains separate", record)
        self.assertIn("not native compilation", record)

    def test_if_else_if_else_and_nested_conditionals_choose_the_first_match(self):
        result, execution, failure = run_source(CONDITIONAL_PROGRAM, "Task052Branches.Arc")
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.exit_code, 3)

    def test_nested_conditional_bindings_follow_block_scope_rules(self):
        source = """
public int main() {
    var result = 0;
    if (true) {
        var branch = 7;
        if (branch == 7) {
            result = branch;
        };
    };
    return result;
};
"""
        result, execution, failure = run_source(source, "Task052NestedScope.Arc")
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.exit_code, 7)

        rejected = compile_source(
            "public int main() { if (true) { var hidden = 1; }; return hidden; };",
            "Task052ConditionalScope.Arc",
        )
        self.assertFalse(rejected.ok)
        self.assertIn("ARC324", {item.code for item in rejected.diagnostics.items})

    def test_conditional_formatting_and_lowering_preserve_verified_branch_shape(self):
        formatted, diagnostics = format_source(CONDITIONAL_PROGRAM, "Task052Format.Arc")
        self.assertIsNotNone(formatted, [item.message for item in diagnostics.items])
        self.assertIn("else if", formatted)
        self.assertTrue(formatted.rstrip().endswith("};"))
        reparsed, reparsed_diagnostics = format_source(formatted, "Task052Format.Arc")
        self.assertFalse(reparsed_diagnostics.has_errors)
        self.assertEqual(formatted, reparsed)

        compiled = compile_source(CONDITIONAL_PROGRAM, "Task052IR.Arc")
        self.assertTrue(compiled.ok, [item.message for item in compiled.diagnostics.items])
        module = lower_program(compiled.program)
        IRVerifier.assert_valid(module)
        main = module.functions[0]
        self.assertGreaterEqual(sum(block.terminator.kind == "branch" for block in main.blocks), 2)
        self.assertTrue(all(block.terminator is not None for block in main.blocks))

    def test_complete_conditional_requires_a_single_trailing_semicolon(self):
        missing = compile_source(
            "public int main() { if (true) { return 1; } return 0; };",
            "Task052MissingSemicolon.Arc",
        )
        self.assertFalse(missing.ok)
        self.assertIn("ARC223", {item.code for item in missing.diagnostics.items})

        non_boolean = compile_source(
            "public int main() { if (1) { return 1; } else { return 0; }; };",
            "Task052NonBoolean.Arc",
        )
        self.assertFalse(non_boolean.ok)
        self.assertIn("ARC348", {item.code for item in non_boolean.diagnostics.items})

    def test_else_cannot_follow_a_completed_conditional_as_a_new_statement(self):
        dangling = compile_source(
            "public int main() { if (true) { return 1; }; else { return 0; }; };",
            "Task052DanglingElse.Arc",
        )
        self.assertFalse(dangling.ok)
        self.assertTrue(dangling.diagnostics.items)


if __name__ == "__main__":
    unittest.main()
