# SPDX-License-Identifier: Apache-2.0

"""Test-first verification for Global Task 78's command-line contract."""

from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / "docs" / "task-078-cli-arguments.md"
ADR = ROOT / "decisions" / "0021-task-078-cli-arguments.md"
SOURCE = ROOT / "examples" / "hello" / "Main.Arc"
FUNCTIONS = ROOT / "examples" / "functions" / "Main.Arc"


class Task78CliArgumentTests(unittest.TestCase):
    exact_definition = (
        "Implement command-line argument parsing for `check`, `tokens`, `ast`, "
        "`build`, `run` (only when safe/available), and `version` commands."
    )

    def run_cli(self, *arguments: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, "-m", "compiler.stage0.arc0", *arguments],
            cwd=ROOT,
            text=True,
            capture_output=True,
            check=False,
        )

    def test_authority_and_task_artifacts_exist(self):
        arc = (ROOT / "Arc.md").read_text(encoding="utf-8")
        self.assertIn("78. " + self.exact_definition, arc)
        self.assertTrue(RECORD.is_file())
        self.assertTrue(ADR.is_file())
        record = RECORD.read_text(encoding="utf-8")
        self.assertIn("Status: implemented_not_verified", record)
        self.assertIn(self.exact_definition, record)

    def test_required_commands_have_explicit_argument_contracts(self):
        source = str(SOURCE)
        cases = (
            ("check", 0, "ok "),
            ("tokens", 0, "EOF"),
            ("ast", 0, '"name": "main"'),
            ("run", 0, "Hello, Arc!"),
        )
        for command, expected_code, expected_text in cases:
            with self.subTest(command=command):
                result = self.run_cli(command, source)
                self.assertEqual(result.returncode, expected_code, result.stderr)
                self.assertIn(expected_text, result.stdout)

        build = self.run_cli("build", source)
        self.assertEqual(build.returncode, 2)
        self.assertIn("native backend is not implemented", build.stderr)

        version = self.run_cli("version")
        self.assertEqual(version.returncode, 0, version.stderr)
        self.assertIn("arc-seed 0.1.0-stage0", version.stdout)

    def test_json_option_is_valid_before_or_after_the_command(self):
        source = str(SOURCE)
        for arguments in (("--json", "version"), ("version", "--json")):
            with self.subTest(arguments=arguments):
                result = self.run_cli(*arguments)
                self.assertEqual(result.returncode, 0, result.stderr)
                report = json.loads(result.stdout)
                self.assertEqual(report["status"], "bootstrap_compiler")

        trailing = self.run_cli("check", source, "--json")
        self.assertEqual(trailing.returncode, 0, trailing.stderr)
        self.assertIn("ok ", trailing.stdout)

    def test_missing_or_unknown_arguments_are_rejected_by_the_parser(self):
        for arguments in ((), ("unknown",), ("check",), ("build",)):
            with self.subTest(arguments=arguments):
                result = self.run_cli(*arguments)
                self.assertEqual(result.returncode, 2)
                self.assertIn("usage:", result.stderr.lower())

    def test_run_is_reference_evaluator_only_and_preserves_exit_code(self):
        result = self.run_cli("run", str(FUNCTIONS))
        self.assertEqual(result.returncode, 42, result.stderr)
        self.assertIn("Hello, Arc!", result.stdout)

        record = RECORD.read_text(encoding="utf-8")
        adr = ADR.read_text(encoding="utf-8")
        combined = record + "\n" + adr
        self.assertIn("temporary Python Stage 0", combined)
        self.assertIn("reference evaluator remains separate", combined)
        self.assertIn("native output", combined)
        self.assertIn("self-hosting", combined)


if __name__ == "__main__":
    unittest.main()
