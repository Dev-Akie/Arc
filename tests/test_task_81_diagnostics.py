# SPDX-License-Identifier: Apache-2.0

"""Test-first verification for Global Task 81 diagnostic contracts."""

from __future__ import annotations

import json
import unittest
from pathlib import Path

from compiler.stage0.arc0.diagnostics import (
    Diagnostic,
    DiagnosticBag,
    DiagnosticCategory,
    DiagnosticSeverity,
    format_diagnostic,
    resolve_error_code,
)
from compiler.stage0.arc0.source import SourceFile, make_span


ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / "docs" / "task-081-diagnostics.md"
ADR = ROOT / "decisions" / "0024-task-081-diagnostics.md"
TASK_DEFINITION = "Implement diagnostic categories, severity levels, error codes, and stable error-message formatting."


class Task81DiagnosticsTests(unittest.TestCase):
    def test_authority_and_task_artifacts_exist(self):
        arc = (ROOT / "Arc.md").read_text(encoding="utf-8")
        self.assertIn("81. " + TASK_DEFINITION, arc)
        self.assertTrue(RECORD.is_file())
        self.assertTrue(ADR.is_file())
        record = " ".join(RECORD.read_text(encoding="utf-8").split())
        self.assertIn("Status: verified", record)
        self.assertIn(TASK_DEFINITION, record)

    def test_error_code_ranges_resolve_to_stable_categories(self):
        expected = {
            "ARC001": DiagnosticCategory.SOURCE,
            "ARC105": DiagnosticCategory.LEXICAL,
            "ARC222": DiagnosticCategory.SYNTAX,
            "ARC324": DiagnosticCategory.SEMANTIC,
            "ARC423": DiagnosticCategory.RUNTIME,
            "ARC516": DiagnosticCategory.COMPILER,
        }
        for code, category in expected.items():
            metadata = resolve_error_code(code.lower())
            self.assertEqual(metadata.code, code)
            self.assertEqual(metadata.category, category)
            self.assertEqual(metadata.default_severity, DiagnosticSeverity.ERROR)

        with self.assertRaises(ValueError):
            resolve_error_code("ARC12")

    def test_severity_levels_and_bag_error_policy_are_explicit(self):
        self.assertEqual(
            {level.value for level in DiagnosticSeverity},
            {"error", "warning", "note", "help"},
        )
        source = SourceFile("severity.Arc", "x")
        span = make_span(source, 0, 1, 1, 1)
        bag = DiagnosticBag()
        bag.add("ARC324", "unknown name", span)
        bag.add("ARC324", "possible name", span, severity="warning")

        self.assertEqual(bag.items[0].severity, DiagnosticSeverity.ERROR)
        self.assertEqual(bag.items[0].category, DiagnosticCategory.SEMANTIC)
        self.assertEqual(bag.items[1].severity, DiagnosticSeverity.WARNING)
        self.assertFalse(bag.items[1].category is None)
        self.assertTrue(bag.has_errors)
        self.assertEqual(bag.items[0].to_dict()["category"], "semantic")

    def test_text_and_json_formats_are_stable_and_complete(self):
        source = SourceFile("stable.Arc", 'print("é");\n')
        span = make_span(source, 0, len('print("é")'), 1, 1)
        diagnostic = Diagnostic(
            "ARC324",
            "error",
            "unknown name `é`",
            span,
            "Declare the name before use",
        )
        expected_text = (
            "stable.Arc:1:1: error ARC324: unknown name `é`\n"
            "    1 | print(\"é\");\n"
            "      | ^^^^^^^^^^\n"
            "  hint: Declare the name before use"
        )

        self.assertEqual(format_diagnostic(diagnostic), expected_text)
        self.assertEqual(format_diagnostic(diagnostic), expected_text)

        bag = DiagnosticBag()
        bag.items.append(diagnostic)
        encoded = bag.as_json()
        self.assertEqual(encoded, bag.as_json())
        payload = json.loads(encoded)
        self.assertEqual(
            payload[0],
            {
                "category": "semantic",
                "code": "ARC324",
                "file": "stable.Arc",
                "hint": "Declare the name before use",
                "message": "unknown name `é`",
                "range": {
                    "end": {"column": 11, "line": 1},
                    "start": {"column": 1, "line": 1},
                },
                "severity": "error",
            },
        )


if __name__ == "__main__":
    unittest.main()
