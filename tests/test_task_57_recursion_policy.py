# SPDX-License-Identifier: Apache-2.0
"""Focused verification for Global Task 57 recursion behavior."""

from __future__ import annotations

import unittest
from pathlib import Path

from compiler.stage0.arc0.pipeline import run_source


ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / "docs" / "task-057-recursion-policy.md"
SPEC = ROOT / "spec" / "runtime-semantics.md"


class Task57RecursionPolicyTests(unittest.TestCase):
    def test_authoritative_record_and_spec_cover_the_exact_requirement(self):
        self.assertTrue(RECORD.is_file())
        self.assertTrue(SPEC.is_file())
        required_definition = "freeze recursion behavior and define a predictable stack-exhaustion outcome."
        for path in (RECORD, SPEC):
            text = " ".join(path.read_text(encoding="utf-8").lower().split())
            self.assertIn(required_definition, text)
        record = " ".join(RECORD.read_text(encoding="utf-8").lower().split())
        for topic in (
            "self-recursion",
            "mutual recursion",
            "fresh child environment",
            "recursion_limit=256",
            "arc417",
            "callee body is not entered",
            "not described as a native",
        ):
            self.assertIn(topic, record)

    def test_direct_recursion_terminates_and_returns_through_each_frame(self):
        source = """
public int factorial(int n) {
    if (n <= 1) {
        return 1;
    } else {
        return n * factorial(n - 1);
    };
};
public int main() {
    return factorial(5);
};
"""
        result, execution, failure = run_source(source, "Task057Factorial.Arc")
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.exit_code, 120)

    def test_mutual_recursion_and_frame_restoration_are_deterministic(self):
        source = """
public int even(int n) {
    if (n == 0) {
        return 1;
    } else {
        return odd(n - 1);
    };
};
public int odd(int n) {
    if (n == 0) {
        return 0;
    } else {
        return even(n - 1);
    };
};
public int countdown(int n) {
    if (n == 0) {
        return 0;
    } else {
        return countdown(n - 1) + 1;
    };
};
public int main() {
    return even(2) + countdown(3) + countdown(2);
};
"""
        result, execution, failure = run_source(
            source,
            "Task057MutualAndRestore.Arc",
            recursion_limit=5,
        )
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.exit_code, 6)

    def test_stack_exhaustion_is_a_bounded_arc417_failure_before_callee_entry(self):
        source = """
public int loop() {
    print(1);
    return loop();
};
public int main() {
    return loop();
};
"""
        result, execution, failure = run_source(
            source,
            "Task057StackLimit.Arc",
            recursion_limit=3,
        )
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertIsNone(execution)
        self.assertIsNotNone(failure)
        self.assertEqual(failure.code, "ARC417")
        self.assertEqual(failure.message, "recursion limit exceeded")


if __name__ == "__main__":
    unittest.main()
