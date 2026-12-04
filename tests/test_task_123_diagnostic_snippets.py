# SPDX-License-Identifier: Apache-2.0
"""Acceptance tests for source snippets and span underlining (Global Task 123)."""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from compiler.stage0.arc0.diagnostics import Diagnostic, format_diagnostic
from compiler.stage0.arc0.source import SourceFile, make_span


ROOT = Path(__file__).resolve().parents[1]
TASK_DEFINITION = "Render source snippets with line/column indicators and underline spans."
RECORD = ROOT / "docs" / "task-123-diagnostic-snippets.md"
MANIFEST = ROOT / "docs" / "task-123-diagnostic-snippets.json"
SPEC = ROOT / "spec" / "diagnostic-snippets.md"
DECISION = ROOT / "decisions" / "0065-task-123-diagnostic-snippets.md"


class Task123DiagnosticSnippetTests(unittest.TestCase):
    def test_exact_authoritative_task_definition(self):
        roadmap = (ROOT / "Arc.md").read_text(encoding="utf-8")
        self.assertIn(f"123. {TASK_DEFINITION}", roadmap)

    def test_task_evidence_artifacts_and_compiler_boundaries(self):
        for path in (RECORD, MANIFEST, SPEC, DECISION):
            self.assertTrue(path.is_file(), path)
        record = " ".join(RECORD.read_text(encoding="utf-8").split())
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        policy = SPEC.read_text(encoding="utf-8")
        self.assertIn(TASK_DEFINITION, record)
        self.assertIn("Python remains temporary Stage 0", record)
        self.assertIn("reference evaluator remains separate", record)
        self.assertIn("native compilation", record)
        self.assertIn("half-open source offsets", policy)
        self.assertIn("eight-column", policy)
        self.assertIn("JSON output", policy)
        self.assertEqual(manifest["task"], 123)
        self.assertEqual(manifest["definition"], TASK_DEFINITION)
        self.assertIn(manifest["status"], {"implemented_not_verified", "verified"})

        if os.environ.get("ARC_AUDIT_GENERATION") != "1":
            audit = json.loads((ROOT / "docs" / "task-audit-1-770.json").read_text(encoding="utf-8"))
            audit_task = next(item for item in audit["records"] if item["task"] == 123)
            board = json.loads((ROOT / "docs" / "project-board.json").read_text(encoding="utf-8"))
            board_task = next(
                item for phase in board["phases"] for item in phase["tasks"] if item["id"] == 123
            )
            self.assertEqual(manifest["status"], audit_task["status"])
            self.assertEqual(manifest["status"], board_task["status"])

    def test_single_line_span_shows_line_number_and_underlines_full_span(self):
        source = SourceFile("single.Arc", "header\nconst value = 42;\ntail\n")
        start = source.text.index("value")
        span = make_span(source, start, start + len("value = 42"))
        diagnostic = Diagnostic("ARC324", "error", "bad value", span)

        self.assertEqual(
            format_diagnostic(diagnostic),
            "single.Arc:2:7: error ARC324: bad value\n"
            "    2 | const value = 42;\n"
            "      |       ^^^^^^^^^^",
        )

    def test_multiline_span_underlines_each_inclusive_source_line(self):
        text = "alpha\nbravo\ncharlie"
        source = SourceFile("multi.Arc", text)
        span = make_span(source, 0, len(text))
        diagnostic = Diagnostic("ARC324", "error", "whole construct", span)

        self.assertEqual(
            format_diagnostic(diagnostic),
            "multi.Arc:1:1: error ARC324: whole construct\n"
            "    1 | alpha\n"
            "      | ^^^^^\n"
            "    2 | bravo\n"
            "      | ^^^^^\n"
            "    3 | charlie\n"
            "      | ^^^^^^^",
        )

    def test_multiline_span_clips_each_endpoint_to_its_source_column(self):
        text = "zero\n  alpha\n  omega\nend"
        source = SourceFile("partial.Arc", text)
        start = source.text.index("alpha")
        end = source.text.index("omega") + len("ome")
        span = make_span(source, start, end)
        diagnostic = Diagnostic("ARC324", "error", "partial construct", span)

        self.assertEqual(
            format_diagnostic(diagnostic),
            "partial.Arc:2:3: error ARC324: partial construct\n"
            "    2 |   alpha\n"
            "      |   ^^^^^\n"
            "    3 |   omega\n"
            "      | ^^^^^",
        )

    def test_zero_width_eof_span_on_final_empty_line_gets_one_caret(self):
        text = "first\n"
        source = SourceFile("eof.Arc", text)
        span = make_span(source, len(text), len(text))
        diagnostic = Diagnostic("ARC260", "error", "expected expression", span)

        self.assertEqual(
            format_diagnostic(diagnostic),
            "eof.Arc:2:1: error ARC260: expected expression\n"
            "    2 | \n"
            "      | ^",
        )

    def test_number_gutter_expands_for_two_digit_line_numbers(self):
        text = "\n" * 9 + "bad"
        source = SourceFile("line-ten.Arc", text)
        span = make_span(source, len(text) - 3, len(text))
        diagnostic = Diagnostic("ARC260", "error", "bad expression", span)

        self.assertEqual(
            format_diagnostic(diagnostic),
            "line-ten.Arc:10:1: error ARC260: bad expression\n"
            "    10 | bad\n"
            "       | ^^^",
        )

    def test_tabs_wide_unicode_and_combining_marks_keep_underlines_aligned(self):
        source = SourceFile("unicode.Arc", "\t界e\u0301x")
        start = source.text.index("x")
        span = make_span(source, start, start + 1)
        diagnostic = Diagnostic("ARC324", "error", "bad name", span)

        self.assertEqual(
            format_diagnostic(diagnostic),
            "unicode.Arc:1:5: error ARC324: bad name\n"
            "    1 |         界e\u0301x\n"
            "      |            ^",
        )

    def test_missing_span_has_no_fabricated_source_excerpt(self):
        diagnostic = Diagnostic("ARC324", "error", "no source span")
        self.assertEqual(
            format_diagnostic(diagnostic),
            "<unknown>: error ARC324: no source span",
        )

    def test_cli_text_uses_snippets_while_json_stays_structured(self):
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / "CompileError.Arc"
            path.write_text("public int main() { return missing; };\n", encoding="utf-8")
            common = [sys.executable, "-m", "compiler.stage0.arc0"]
            text_result = subprocess.run(
                [*common, "check", str(path)],
                cwd=ROOT,
                text=True,
                capture_output=True,
                check=False,
            )
            json_result = subprocess.run(
                [*common, "--json", "check", str(path)],
                cwd=ROOT,
                text=True,
                capture_output=True,
                check=False,
            )

        self.assertEqual(text_result.returncode, 1)
        self.assertIn(f"{path}:1:", text_result.stderr)
        self.assertIn("    1 | public int main() { return missing; };", text_result.stderr)
        underline = next(line for line in text_result.stderr.splitlines() if "^" in line)
        self.assertEqual(underline.count("^"), len("missing"))

        self.assertEqual(json_result.returncode, 1)
        payload = json.loads(json_result.stdout)
        self.assertEqual(payload[0]["code"], "ARC324")
        self.assertEqual(payload[0]["range"]["start"]["line"], 1)
        self.assertNotIn(" | ", json_result.stdout)

    def test_cli_runtime_failure_uses_the_same_snippet_renderer(self):
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / "RuntimeError.Arc"
            path.write_text("public int main() { return 1 / 0; };\n", encoding="utf-8")
            result = subprocess.run(
                [sys.executable, "-m", "compiler.stage0.arc0", "run", str(path)],
                cwd=ROOT,
                text=True,
                capture_output=True,
                check=False,
            )

        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout, "")
        self.assertIn("error ARC423: division by zero", result.stderr)
        self.assertIn("    1 | public int main() { return 1 / 0; };", result.stderr)
        underline = next(line for line in result.stderr.splitlines() if "^" in line)
        self.assertEqual(underline.count("^"), len("1 / 0"))


if __name__ == "__main__":
    unittest.main()
