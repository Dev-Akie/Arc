# SPDX-License-Identifier: Apache-2.0
"""Focused evidence for the explicit Global Task 56 deferral."""

from __future__ import annotations

import unittest
from pathlib import Path

from compiler.stage0.arc0.pipeline import compile_source


ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / "docs" / "task-056-overloading-policy.md"
FUNCTION_SPEC = ROOT / "spec" / "function-policy.md"


class Task56OverloadingPolicyTests(unittest.TestCase):
    def test_exact_definition_and_explicit_deferral_are_recorded(self):
        self.assertTrue(RECORD.is_file())
        text = " ".join(RECORD.read_text(encoding="utf-8").lower().split())
        self.assertIn(
            "freeze function overloading policy for 0.1; defer it if deterministic resolution is not yet fully specified.",
            text,
        )
        for phrase in (
            "status: `deferred`",
            "function overloading is deferred",
            "not `verified`",
            "arc self-hosting",
        ):
            self.assertIn(phrase, text)

    def test_different_signatures_do_not_silently_create_overloads(self):
        source = """
public int value(int input) { return input; };
public int value(string input) { return 0; };
public int main() { return 0; };
"""
        result = compile_source(source, "Task056DuplicateSignatures.Arc")
        self.assertFalse(result.ok)
        self.assertIn("ARC302", {item.code for item in result.diagnostics.items})

    def test_task_55_exact_call_boundary_remains_the_supported_subset(self):
        text = " ".join(FUNCTION_SPEC.read_text(encoding="utf-8").lower().split())
        for phrase in (
            "calls use a named function and positional arguments",
            "wrong arity reports `arc341`",
            "argument type mismatch reports `arc342`",
            "overloads",
            "not native compilation",
        ):
            self.assertIn(phrase, text)


if __name__ == "__main__":
    unittest.main()
