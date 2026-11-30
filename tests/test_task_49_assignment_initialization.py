# SPDX-License-Identifier: Apache-2.0
"""Focused verification for Global Task 49's assignment contract."""

from __future__ import annotations

import unittest
from pathlib import Path

from compiler.stage0.arc0.pipeline import compile_source, run_source


ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / "docs" / "task-049-assignment-initialization-policy.md"
SPEC = ROOT / "spec" / "binding-policy.md"


class Task49AssignmentInitializationTests(unittest.TestCase):
    def test_authoritative_record_and_spec_cover_each_task_requirement(self):
        self.assertTrue(RECORD.is_file())
        self.assertTrue(SPEC.is_file())
        required_definition = (
            "freeze assignment rules, lvalue rules, mutability, definite "
            "initialization, and reading-before-initialization diagnostics"
        )
        for path in (RECORD, SPEC):
            text = " ".join(path.read_text(encoding="utf-8").lower().split())
            self.assertIn(required_definition, text)
            for topic in (
                "assignment",
                "lvalue",
                "mutability",
                "definite initialization",
                "reading-before-initialization",
                "arc353",
            ):
                self.assertIn(topic, text)
        record = RECORD.read_text(encoding="utf-8").lower()
        self.assertIn("reference evaluator remains separate", record)
        self.assertIn("not native compilation", record)

    def test_initialized_mutable_and_index_lvalues_execute_without_uninitialized_state(self):
        source = """
public int main() {
    var value = 1;
    value += 2;
    var values = [4, 9];
    values[0] = value;
    values[1] += 1;
    return values[0] + values[1];
};
"""
        result, execution, failure = run_source(source, "Task049Assignment.Arc")
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.exit_code, 13)

    def test_assignment_lvalue_and_mutability_boundaries_are_diagnostic(self):
        cases = (
            (
                "public int main() { var value = 1; 1 = value; return 0; };",
                "ARC254",
            ),
            (
                "public int main() { const answer = 1; answer = 2; return 0; };",
                "ARC345",
            ),
            (
                "public int main() { var value = 1; value.missing = 2; return 0; };",
                "ARC346",
            ),
            (
                'public int main() { var text = "ok"; text[0] = "z"; return 0; };',
                "ARC346",
            ),
        )
        for source, code in cases:
            with self.subTest(code=code):
                result = compile_source(source, f"Task049{code}.Arc")
                self.assertFalse(result.ok)
                self.assertIn(code, {item.code for item in result.diagnostics.items})

    def test_read_before_initialization_and_missing_initializer_are_rejected(self):
        self_reference = compile_source(
            "public int main() { var value = value + 1; return value; };",
            "Task049SelfReference.Arc",
        )
        self.assertFalse(self_reference.ok)
        self.assertIn("ARC353", {item.code for item in self_reference.diagnostics.items})

        for source in (
            "public int main() { var missing; return 0; };",
            "public int main() { int missing; return 0; };",
        ):
            result = compile_source(source, "Task049MissingInitializer.Arc")
            self.assertFalse(result.ok)
            self.assertTrue(
                {item.code for item in result.diagnostics.items}.intersection({"ARC210", "ARC214"})
            )


if __name__ == "__main__":
    unittest.main()
