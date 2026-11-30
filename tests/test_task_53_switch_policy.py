# SPDX-License-Identifier: Apache-2.0
"""Focused verification for Global Task 53's switch policy."""

from __future__ import annotations

import unittest
from pathlib import Path

from compiler.stage0.arc0.formatter import format_source
from compiler.stage0.arc0.ir import IRVerifier
from compiler.stage0.arc0.lowering import lower_program
from compiler.stage0.arc0.pipeline import compile_source, run_source


ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / "docs" / "task-053-switch-policy.md"
SPEC = ROOT / "spec" / "control-flow-policy.md"


SWITCH_PROGRAM = """
public int main() {
    var result = 0;
    switch (2) {
        option 1 {
            result = 1;
        }
        option 2 if (true) {
            result = 20;
        }
        option 3 {
            result = 3;
        }
        default {
            result = 4;
        }
    };
    return result;
};
"""


class Task53SwitchTests(unittest.TestCase):
    def test_authoritative_record_and_spec_cover_the_exact_requirement(self):
        self.assertTrue(RECORD.is_file())
        self.assertTrue(SPEC.is_file())
        required_definition = (
            "freeze `switch`, `option`, `default`, matching rules, duplicate-option "
            "errors, and no-implicit-fallthrough behavior."
        )
        for path in (RECORD, SPEC):
            text = " ".join(path.read_text(encoding="utf-8").lower().split())
            self.assertIn(required_definition, text)
            for topic in (
                "switch",
                "option",
                "default",
                "matching",
                "duplicate",
                "no implicit fall-through",
                "arc230",
                "arc233",
                "arc314",
            ):
                self.assertIn(topic, text)
        record = RECORD.read_text(encoding="utf-8").lower()
        self.assertIn("reference evaluator remains separate", record)
        self.assertIn("not native compilation", record)

    def test_options_match_in_source_order_and_matching_does_not_fall_through(self):
        result, execution, failure = run_source(SWITCH_PROGRAM, "Task053Matching.Arc")
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.exit_code, 20)

        no_fallthrough = """
public int main() {
    var result = 0;
    switch (2) {
        option 1, 2 {
            result = 10;
        }
        option 3 {
            result = 30;
        }
        default {
            result = 40;
        }
    };
    return result;
};
"""
        result, execution, failure = run_source(no_fallthrough, "Task053NoFallthrough.Arc")
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.exit_code, 10)

    def test_guards_and_default_are_used_only_when_no_prior_option_executes(self):
        source = """
public int main() {
    var result = 0;
    switch (9) {
        option 9 if (false) {
            result = 1;
        }
        option 8 {
            result = 2;
        }
        default {
            result = 7;
        }
    };
    return result;
};
"""
        result, execution, failure = run_source(source, "Task053Default.Arc")
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.exit_code, 7)

    def test_switch_formatting_and_lowering_preserve_verified_cfg_shape(self):
        formatted, diagnostics = format_source(SWITCH_PROGRAM, "Task053Format.Arc")
        self.assertIsNotNone(formatted, [item.message for item in diagnostics.items])
        self.assertIn("switch (2)", formatted)
        self.assertIn("option 2 if true", formatted)
        self.assertTrue(formatted.rstrip().endswith("};"))
        reparsed, reparsed_diagnostics = format_source(formatted, "Task053Format.Arc")
        self.assertFalse(reparsed_diagnostics.has_errors)
        self.assertEqual(formatted, reparsed)

        compiled = compile_source(SWITCH_PROGRAM, "Task053IR.Arc")
        self.assertTrue(compiled.ok, [item.message for item in compiled.diagnostics.items])
        module = lower_program(compiled.program)
        IRVerifier.assert_valid(module)
        main = module.functions[0]
        self.assertGreaterEqual(sum(block.terminator.kind == "branch" for block in main.blocks), 2)
        self.assertTrue(all(block.terminator is not None for block in main.blocks))

    def test_duplicate_and_incompatible_switch_clauses_are_rejected(self):
        duplicate = compile_source(
            "public int main() { switch (1) { option 1, 1 { } }; return 0; };",
            "Task053DuplicateOption.Arc",
        )
        self.assertFalse(duplicate.ok)
        self.assertIn("ARC314", {item.code for item in duplicate.diagnostics.items})

        type_mismatch = compile_source(
            'public int main() { switch (1) { option "1" { } }; return 0; };',
            "Task053OptionType.Arc",
        )
        self.assertFalse(type_mismatch.ok)
        self.assertIn("ARC313", {item.code for item in type_mismatch.diagnostics.items})

        guard_type = compile_source(
            "public int main() { switch (1) { option 1 if (1) { } }; return 0; };",
            "Task053GuardType.Arc",
        )
        self.assertFalse(guard_type.ok)
        self.assertIn("ARC348", {item.code for item in guard_type.diagnostics.items})

        duplicate_default = compile_source(
            "public int main() { switch (1) { default { } default { } }; return 0; };",
            "Task053DuplicateDefault.Arc",
        )
        self.assertFalse(duplicate_default.ok)
        self.assertIn("ARC230", {item.code for item in duplicate_default.diagnostics.items})

    def test_default_must_follow_options_and_switch_requires_completion_semicolon(self):
        wrong_order = compile_source(
            "public int main() { switch (1) { default { } option 1 { } }; return 0; };",
            "Task053DefaultOrder.Arc",
        )
        self.assertFalse(wrong_order.ok)
        self.assertIn("ARC262", {item.code for item in wrong_order.diagnostics.items})

        missing_semicolon = compile_source(
            "public int main() { switch (1) { option 1 { return 1; } } return 0; };",
            "Task053MissingSemicolon.Arc",
        )
        self.assertFalse(missing_semicolon.ok)
        self.assertIn("ARC233", {item.code for item in missing_semicolon.diagnostics.items})


if __name__ == "__main__":
    unittest.main()
