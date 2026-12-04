# SPDX-License-Identifier: Apache-2.0

"""Acceptance tests for Global Task 125 terminal colors and plain fallback."""

from __future__ import annotations

import io
import json
import os
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch

from compiler.stage0.arc0.cli import print_diagnostics, print_runtime_failure
from compiler.stage0.arc0.diagnostics import (
    Diagnostic,
    DiagnosticBag,
    RuntimeFailure,
    format_diagnostic,
)


ROOT = Path(__file__).resolve().parents[1]
TASK_DEFINITION = "Support terminal color with a plain-text fallback."


class TerminalBuffer(io.StringIO):
    def isatty(self) -> bool:
        return True


class Task125TerminalColorTests(unittest.TestCase):
    def setUp(self):
        self.diagnostics = DiagnosticBag()
        self.diagnostics.add("ARC324", "unknown name")

    def test_authoritative_definition_and_evidence_artifact(self):
        roadmap = (ROOT / "Arc.md").read_text(encoding="utf-8")
        self.assertIn(f"125. {TASK_DEFINITION}", roadmap)
        record = ROOT / "docs" / "task-125-terminal-color.md"
        policy = ROOT / "spec" / "diagnostic-color.md"
        decision = ROOT / "decisions" / "0067-task-125-terminal-color.md"
        manifest = ROOT / "docs" / "task-125-terminal-color.json"
        for path in (record, policy, decision, manifest):
            self.assertTrue(path.is_file(), f"missing Task125 evidence: {path}")
        data = json.loads(manifest.read_text(encoding="utf-8"))
        record_text = record.read_text(encoding="utf-8")
        policy_text = policy.read_text(encoding="utf-8")
        decision_text = decision.read_text(encoding="utf-8")
        self.assertEqual(data["task"], 125)
        self.assertEqual(data["definition"], TASK_DEFINITION)
        self.assertIn(data["status"], {"implemented_not_verified", "verified"})
        self.assertTrue(all(data["requirements"].values()))
        self.assertIn(TASK_DEFINITION, record_text)
        self.assertIn("Status:", decision_text)
        self.assertIn("JSON", policy_text)

    def test_interactive_text_diagnostics_use_color(self):
        output = TerminalBuffer()
        with patch.dict(os.environ, {"TERM": "xterm"}, clear=True):
            with redirect_stderr(output):
                print_diagnostics(self.diagnostics, as_json=False)
        self.assertIn("\x1b[1;31merror\x1b[0m ARC324", output.getvalue())

    def test_redirected_text_diagnostics_fall_back_to_plain_text(self):
        output = io.StringIO()
        with patch.dict(os.environ, {"TERM": "xterm"}, clear=True):
            with redirect_stderr(output):
                print_diagnostics(self.diagnostics, as_json=False)
        self.assertNotIn("\x1b[", output.getvalue())
        self.assertIn("error ARC324", output.getvalue())

    def test_no_color_environment_disables_terminal_colors(self):
        output = TerminalBuffer()
        with patch.dict(os.environ, {"TERM": "xterm", "NO_COLOR": "1"}, clear=True):
            with redirect_stderr(output):
                print_diagnostics(self.diagnostics, as_json=False)
        self.assertNotIn("\x1b[", output.getvalue())
        self.assertIn("error ARC324", output.getvalue())

    def test_dumb_terminal_uses_plain_text(self):
        output = TerminalBuffer()
        with patch.dict(os.environ, {"TERM": "dumb"}, clear=True):
            with redirect_stderr(output):
                print_diagnostics(self.diagnostics, as_json=False)
        self.assertNotIn("\x1b[", output.getvalue())

    def test_json_diagnostics_never_contain_terminal_control_sequences(self):
        output = TerminalBuffer()
        with redirect_stdout(output):
            print_diagnostics(self.diagnostics, as_json=True)
        rendered = output.getvalue()
        self.assertNotIn("\x1b[", rendered)
        self.assertEqual(json.loads(rendered)[0]["code"], "ARC324")

    def test_runtime_json_diagnostics_remain_uncolored_on_a_terminal(self):
        output = TerminalBuffer()
        with redirect_stderr(output):
            print_runtime_failure(RuntimeFailure("ARC423", "division by zero"), as_json=True)
        rendered = output.getvalue()
        self.assertNotIn("\x1b[", rendered)
        self.assertEqual(json.loads(rendered)[0]["code"], "ARC423")

    def test_plain_formatter_default_is_unchanged(self):
        diagnostic = Diagnostic("ARC324", "error", "unknown name")
        self.assertEqual(
            format_diagnostic(diagnostic),
            "<unknown>: error ARC324: unknown name",
        )

    def test_runtime_text_diagnostics_use_color_only_on_a_terminal(self):
        failure = RuntimeFailure("ARC423", "division by zero")
        terminal = TerminalBuffer()
        with patch.dict(os.environ, {"TERM": "xterm"}, clear=True):
            with redirect_stderr(terminal):
                print_runtime_failure(failure, as_json=False)
        self.assertIn("\x1b[", terminal.getvalue())

        redirected = io.StringIO()
        with patch.dict(os.environ, {"TERM": "xterm"}, clear=True):
            with redirect_stderr(redirected):
                print_runtime_failure(failure, as_json=False)
        self.assertNotIn("\x1b[", redirected.getvalue())


if __name__ == "__main__":
    unittest.main()
