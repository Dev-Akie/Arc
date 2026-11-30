# SPDX-License-Identifier: Apache-2.0
"""Focused verification for Global Task 54's loop policy."""

from __future__ import annotations

import unittest
from pathlib import Path

from compiler.stage0.arc0.formatter import format_source
from compiler.stage0.arc0.ir import IRVerifier
from compiler.stage0.arc0.lowering import lower_program
from compiler.stage0.arc0.pipeline import compile_source, run_source


ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / "docs" / "task-054-loop-policy.md"
SPEC = ROOT / "spec" / "control-flow-policy.md"


class Task54LoopTests(unittest.TestCase):
    def test_authoritative_record_and_spec_cover_the_exact_requirement(self):
        self.assertTrue(RECORD.is_file())
        self.assertTrue(SPEC.is_file())
        required_definition = (
            "freeze `repeat` counting, `repeat each`, `while`, `do while`, "
            "`break`, and `continue` syntax and exact boundary behavior."
        )
        for path in (RECORD, SPEC):
            text = " ".join(path.read_text(encoding="utf-8").lower().split())
            self.assertIn(required_definition, text)
            for topic in (
                "inclusive",
                "default step",
                "zero",
                "moves toward",
                "evaluated once",
                "zero times",
                "at least once",
                "nearest loop",
                "semicolon",
            ):
                self.assertIn(topic, text)
        record = " ".join(RECORD.read_text(encoding="utf-8").lower().split())
        self.assertIn("reference evaluator remains separate", record)
        self.assertIn("not native compilation", record)

    def test_repeat_ranges_are_inclusive_and_choose_the_frozen_default_direction(self):
        source = """
public int main() {
    repeat i from 0 to 3 {
        print(i);
    };
    repeat i from 3 to 0 {
        print(i);
    };
    repeat i from 5 to 5 {
        print(i);
    };
    return 0;
};
"""
        result, execution, failure = run_source(source, "Task054Inclusive.Arc")
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.output, "0\n1\n2\n3\n3\n2\n1\n0\n5\n")

    def test_repeat_custom_steps_and_endpoint_errors_are_exact(self):
        source = """
public int main() {
    repeat i from 0 to 6 step 2 {
        print(i);
    };
    repeat i from 5 to 0 step -2 {
        print(i);
    };
    return 0;
};
"""
        result, execution, failure = run_source(source, "Task054Step.Arc")
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.output, "0\n2\n4\n6\n5\n3\n1\n")

        zero_step = """
public int main() {
    repeat i from 0 to 1 step 0 {
        return 1;
    };
    return 0;
};
"""
        result, execution, failure = run_source(zero_step, "Task054ZeroStep.Arc")
        self.assertTrue(result.ok)
        self.assertIsNone(execution)
        self.assertIsNotNone(failure)
        self.assertEqual(failure.code, "ARC405")

        wrong_direction = """
public int main() {
    repeat i from 0 to 1 step -1 {
        print(i);
    };
    return 0;
};
"""
        result, execution, failure = run_source(wrong_direction, "Task054Direction.Arc")
        self.assertTrue(result.ok)
        self.assertIsNone(execution)
        self.assertIsNotNone(failure)
        self.assertEqual(failure.code, "ARC406")

    def test_repeat_does_not_overflow_after_the_inclusive_terminal_value(self):
        maximum = 2**63 - 1
        source = f"""
public int main() {{
    var seen = 0;
    repeat i from {maximum} to {maximum} {{
        seen += 1;
    }};
    return seen;
}};
"""
        result, execution, failure = run_source(source, "Task054MaxEndpoint.Arc")
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.exit_code, 1)

    def test_repeat_each_freezes_collection_snapshot_and_bindings(self):
        source = """
public int main() {
    int[] values = [1, 2, 3];
    repeat each (index, value) in values {
        print(value);
        values[0] = 9;
    };
    return values[0];
};
"""
        result, execution, failure = run_source(source, "Task054EachSnapshot.Arc")
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.output, "1\n2\n3\n")
        self.assertEqual(execution.exit_code, 9)

        for binding, source in (
            ("item", "repeat each item in values { item = 4; };"),
            ("index", "repeat each (index, item) in values { index = 4; };"),
        ):
            rejected = compile_source(
                f"public int main() {{ int[] values = [1]; {source} return 0; }};",
                f"Task054Immutable{binding}.Arc",
            )
            self.assertFalse(rejected.ok)
            self.assertIn("ARC345", {item.code for item in rejected.diagnostics.items})

    def test_while_is_pre_tested_and_do_while_is_post_tested(self):
        while_source = """
public int main() {
    var count = 0;
    while (false) {
        count += 1;
    };
    return count;
};
"""
        result, execution, failure = run_source(while_source, "Task054WhileZero.Arc")
        self.assertTrue(result.ok)
        self.assertIsNone(failure)
        self.assertEqual(execution.exit_code, 0)

        do_source = """
public int main() {
    var count = 0;
    do {
        count += 1;
    } while (false);
    return count;
};
"""
        result, execution, failure = run_source(do_source, "Task054DoOnce.Arc")
        self.assertTrue(result.ok)
        self.assertIsNone(failure)
        self.assertEqual(execution.exit_code, 1)

        for keyword, source in (
            ("while", "while (1) { };"),
            ("do-while", "do { } while (1);"),
        ):
            rejected = compile_source(
                f"public int main() {{ {source} return 0; }};",
                f"Task054{keyword}.Arc",
            )
            self.assertFalse(rejected.ok)
            self.assertIn("ARC348", {item.code for item in rejected.diagnostics.items})

    def test_break_is_nearest_loop_and_continue_reaches_the_next_iteration(self):
        source = """
public int main() {
    var result = 0;
    while (result < 2) {
        repeat i from 0 to 2 {
            if (i == 1) {
                break;
            };
            result += 1;
        };
        result += 10;
    };
    var total = 0;
    repeat i from 0 to 3 {
        if (i == 1) {
            continue;
        };
        if (i == 3) {
            break;
        };
        total += i;
    };
    return result + total;
};
"""
        result, execution, failure = run_source(source, "Task054Control.Arc")
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.exit_code, 13)

        for keyword in ("break", "continue"):
            rejected = compile_source(
                f"public int main() {{ {keyword}; return 0; }};",
                f"Task054Outside{keyword}.Arc",
            )
            self.assertFalse(rejected.ok)
            self.assertIn("ARC316", {item.code for item in rejected.diagnostics.items})

        switch_break = compile_source(
            "public int main() { switch (1) { option 1 { break; } }; return 0; };",
            "Task054SwitchBreak.Arc",
        )
        self.assertFalse(switch_break.ok)
        self.assertIn("ARC316", {item.code for item in switch_break.diagnostics.items})

    def test_loop_terminators_and_required_semicolons_are_stable(self):
        source = """
public int main() {
    var total = 0;
    repeat i from 0 to 1 {
        total += i;
    };
    int[] values = [2, 3];
    repeat each value in values {
        total += value;
    };
    while (total < 6) {
        total += 1;
    };
    do {
        total -= 1;
    } while (total > 5);
    return total;
};
"""
        formatted, diagnostics = format_source(source, "Task054Format.Arc")
        self.assertIsNotNone(formatted, [item.message for item in diagnostics.items])
        reparsed, reparsed_diagnostics = format_source(formatted, "Task054Format.Arc")
        self.assertFalse(reparsed_diagnostics.has_errors)
        self.assertEqual(formatted, reparsed)

        compiled = compile_source(source, "Task054IR.Arc")
        self.assertTrue(compiled.ok, [item.message for item in compiled.diagnostics.items])
        module = lower_program(compiled.program)
        IRVerifier.assert_valid(module)
        main = module.functions[0]
        self.assertTrue(any(block.terminator.kind == "branch" for block in main.blocks))
        self.assertTrue(any(block.terminator.kind == "jump" for block in main.blocks))
        self.assertTrue(all(block.terminator is not None for block in main.blocks))

        missing = (
            ("repeat i from 0 to 1 { return 0; } return 0;", "ARC244"),
            ("int[] values = [1]; repeat each value in values { return 0; } return 0;", "ARC240"),
            ("while (true) { return 0; } return 0;", "ARC247"),
            ("do { return 0; } while (true) return 0;", "ARC251"),
        )
        for body, code in missing:
            rejected = compile_source(f"public int main() {{ {body} }};", f"Task054Missing{code}.Arc")
            self.assertFalse(rejected.ok)
            self.assertIn(code, {item.code for item in rejected.diagnostics.items})

    def test_reference_evaluator_and_typed_ir_agree_for_equivalent_loops(self):
        source = """
public int main() {
    var total = 0;
    repeat i from 1 to 3 {
        if (i == 2) {
            continue;
        };
        total += i;
    };
    int[] values = [4, 5];
    repeat each (index, value) in values {
        total += value;
    };
    var count = 0;
    while (count < 2) {
        count += 1;
    };
    do {
        count -= 1;
    } while (count > 0);
    return total + count;
};
"""
        result, execution, failure = run_source(source, "Task054Differential.Arc")
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.exit_code, 13)

        module = lower_program(result.program)
        IRVerifier.assert_valid(module)
        opcodes = [instruction.opcode for block in module.functions[0].blocks for instruction in block.instructions]
        self.assertIn("repeat_condition", opcodes)
        self.assertIn("member_length", opcodes)


if __name__ == "__main__":
    unittest.main()
