# SPDX-License-Identifier: Apache-2.0

"""Acceptance tests for Global Task 140 return-path analysis."""

from __future__ import annotations

import json
import unittest
from pathlib import Path

from compiler.stage0.arc0.pipeline import compile_source, run_source


ROOT = Path(__file__).resolve().parents[1]
TASK_DEFINITION = "Implement return-path analysis for non-unit functions."
RECORD = ROOT / "docs" / "task-140-return-path-analysis.md"
MANIFEST = ROOT / "docs" / "task-140-return-path-analysis.json"


def codes(result) -> set[str]:
    return {item.code for item in result.diagnostics.items}


class Task140ReturnPathTests(unittest.TestCase):
    def test_authoritative_definition_and_evidence_are_recorded(self):
        roadmap = (ROOT / "Arc.md").read_text(encoding="utf-8")
        self.assertIn(f"140. {TASK_DEFINITION}", roadmap)
        self.assertTrue(RECORD.is_file(), f"missing Task140 record: {RECORD}")
        self.assertTrue(MANIFEST.is_file(), f"missing Task140 manifest: {MANIFEST}")
        record = RECORD.read_text(encoding="utf-8")
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        self.assertIn(TASK_DEFINITION, record)
        self.assertEqual(manifest["schema"], "arc-task-140-return-path-analysis-v1")
        self.assertEqual(manifest["task"], 140)
        self.assertEqual(manifest["definition"], TASK_DEFINITION)
        self.assertIn(manifest["status"], {"implemented_not_verified", "verified"})
        self.assertTrue(all(manifest["requirements"].values()))
        self.assertEqual(manifest["tests"]["focused_count"], 12)
        self.assertTrue({
            "direct non-unit returns and void fallthrough",
            "conditional branch completeness",
            "switch default and option completeness",
            "pre-test and collection-loop may-skip behavior",
            "do-while guaranteed first execution",
            "break and continue exit paths",
            "inclusive repeat-range first execution",
            "literal-true loop end reachability",
        } <= set(manifest["tests"]["coverage"]))

    def test_direct_non_unit_return_and_void_fallthrough(self):
        source = (
            "int direct() { return 3; };"
            "void may_fall_through() {};"
            "public int main() { return direct() - 3; };"
        )
        result, execution, failure = run_source(source, "Task140DirectReturn.Arc")
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.exit_code, 0)

    def test_every_if_else_if_and_else_branch_must_return(self):
        valid = (
            "int choose(int value) { if (value < 0) { return 1; } "
            "else if (value == 0) { return 2; } else { return 3; }; };"
            "public int main() { return choose(0) - 2; };"
        )
        result = compile_source(valid, "Task140ConditionalComplete.Arc")
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])

        incomplete = (
            "int maybe(bool ready) { if (ready) { return 1; }; };"
            "public int main() { return 0; };"
        )
        result = compile_source(incomplete, "Task140ConditionalMissingElse.Arc")
        self.assertFalse(result.ok)
        self.assertIn("ARC308", codes(result))

    def test_nested_partial_branch_followed_by_return_is_complete(self):
        source = (
            "int nested(bool outer, bool inner) { "
            "if (outer) { if (inner) { return 1; }; }; return 2; };"
            "public int main() { return nested(true, false) - 2; };"
        )
        result, execution, failure = run_source(source, "Task140NestedReturn.Arc")
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.exit_code, 0)

    def test_switch_needs_default_and_every_option_path_to_return(self):
        complete = (
            "int select(int value) { switch (value) { "
            "option 0 { return 10; } option 1, 2 { return 20; } "
            "default { return 30; } }; };"
            "public int main() { return select(2) - 20; };"
        )
        accepted = compile_source(complete, "Task140SwitchComplete.Arc")
        self.assertTrue(accepted.ok, [item.message for item in accepted.diagnostics.items])

        no_default = (
            "int select(int value) { switch (value) { "
            "option 0 { return 10; } option 1 { return 20; } }; };"
            "public int main() { return 0; };"
        )
        rejected = compile_source(no_default, "Task140SwitchMissingDefault.Arc")
        self.assertFalse(rejected.ok)
        self.assertIn("ARC308", codes(rejected))

        incomplete_default = (
            "int select(int value) { switch (value) { "
            "option 0 { return 10; } default { value += 1; } }; };"
            "public int main() { return 0; };"
        )
        rejected = compile_source(incomplete_default, "Task140SwitchPartialDefault.Arc")
        self.assertFalse(rejected.ok)
        self.assertIn("ARC308", codes(rejected))

    def test_guarded_switch_fallback_is_covered_by_returning_default(self):
        source = (
            "int select(int value, bool enabled) { switch (value) { "
            "option 1 if (enabled) { return 10; } default { return 20; } }; };"
            "public int main() { return select(1, false) - 20; };"
        )
        result = compile_source(source, "Task140GuardedSwitch.Arc")
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])

    def test_pre_test_and_repeat_each_loops_may_complete_without_return(self):
        while_source = (
            "int maybe(bool ready) { while (ready) { return 1; }; };"
            "public int main() { return 0; };"
        )
        while_result = compile_source(while_source, "Task140WhileMaySkip.Arc")
        self.assertFalse(while_result.ok)
        self.assertIn("ARC308", codes(while_result))

        each_source = (
            "int first(int[] values) { repeat each value in values { return value; }; };"
            "public int main() { return 0; };"
        )
        each_result = compile_source(each_source, "Task140RepeatEachMaySkip.Arc")
        self.assertFalse(each_result.ok)
        self.assertIn("ARC308", codes(each_result))

    def test_literal_true_while_with_returning_body_cannot_fall_through(self):
        source = (
            "int once() { while (true) { return 4; }; };"
            "public int main() { return once() - 4; };"
        )
        result, execution, failure = run_source(source, "Task140InfiniteConditionReturn.Arc")
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.exit_code, 0)

    def test_do_while_guarantees_its_first_returning_body_execution(self):
        source = (
            "int once(bool again) { do { return 4; } while (again); };"
            "public int main() { return once(false) - 4; };"
        )
        result, execution, failure = run_source(source, "Task140DoWhileReturn.Arc")
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.exit_code, 0)

    def test_do_while_break_and_continue_paths_do_not_count_as_returns(self):
        break_source = (
            "int maybe(bool ready) { do { if (ready) { return 1; } else { break; }; } while (true); };"
            "public int main() { return 0; };"
        )
        break_result = compile_source(break_source, "Task140DoWhileBreak.Arc")
        self.assertFalse(break_result.ok)
        self.assertIn("ARC308", codes(break_result))

        continue_source = (
            "int maybe(bool ready) { do { if (ready) { continue; }; return 2; } while (false); };"
            "public int main() { return 0; };"
        )
        continue_result = compile_source(continue_source, "Task140DoWhileContinue.Arc")
        self.assertFalse(continue_result.ok)
        self.assertIn("ARC308", codes(continue_result))

    def test_inclusive_repeat_range_executes_a_returning_body_at_least_once(self):
        source = (
            "int first() { repeat index from 1 to 3 { return index; }; };"
            "public int main() { return first() - 1; };"
        )
        result, execution, failure = run_source(source, "Task140RepeatRangeReturn.Arc")
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.exit_code, 0)

    def test_repeat_range_continue_can_reach_the_loop_end_without_return(self):
        source = (
            "int maybe(bool skip) { repeat index from 1 to 3 { "
            "if (skip) { continue; }; return index; }; };"
            "public int main() { return 0; };"
        )
        result = compile_source(source, "Task140RepeatRangeContinue.Arc")
        self.assertFalse(result.ok)
        self.assertIn("ARC308", codes(result))


if __name__ == "__main__":
    unittest.main()
