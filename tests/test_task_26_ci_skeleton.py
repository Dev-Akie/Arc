# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import subprocess
import sys
import unittest
from pathlib import Path

from compiler.stage0.arc0.formatter import format_source


ROOT = Path(__file__).resolve().parents[1]


class Task26CISkeletonTests(unittest.TestCase):
    def test_authoritative_definition_is_preserved(self):
        arc = (ROOT / "Arc.md").read_text(encoding="utf-8")
        self.assertIn(
            "26. Create a continuous-integration skeleton that checks formatting, "
            "documentation links, repository structure, and later compiler tests.",
            arc,
        )

    def test_documentation_link_checker_passes(self):
        checker = ROOT / "scripts" / "check_documentation_links.py"
        self.assertTrue(checker.is_file())
        result = subprocess.run(
            [sys.executable, str(checker)],
            cwd=ROOT,
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("documentation_links", result.stdout)

    def test_ci_declares_format_documentation_structure_and_compiler_gates(self):
        workflow = (ROOT / ".github" / "workflows" / "arc-bootstrap.yml").read_text(
            encoding="utf-8"
        )
        for command in (
            "git diff --check",
            "python scripts/check_documentation_links.py",
            "python -m unittest tests.test_repository_layout -v",
            "python -m compileall -q compiler",
            "python -m unittest discover -s tests -v",
            "python -m compiler.stage0.arc0 check",
            "python -m compiler.stage0.arc0 ir",
            "python -m compiler.stage0.arc0 fmt",
        ):
            with self.subTest(command=command):
                self.assertIn(command, workflow)

    def test_task_record_and_boundary_are_explicit(self):
        record = ROOT / "docs" / "task-026-ci-skeleton.md"
        self.assertTrue(record.is_file())
        text = record.read_text(encoding="utf-8").lower()
        for phrase in (
            "26. create a continuous-integration skeleton",
            "formatting",
            "documentation links",
            "repository structure",
            "compiler tests",
            "python",
            "temporary",
            "reference evaluator",
            "self-hosting",
        ):
            self.assertIn(phrase, text, phrase)
        self.assertIn("current status: `verified`", text)
        self.assertIn("46253632805", text)
        self.assertIn("46254155276", text)
        self.assertIn("stage0", text)
        self.assertIn("green", text)

    def test_formatter_preserves_owned_example_license_header(self):
        source_path = ROOT / "examples" / "control_flow" / "Main.Arc"
        source = source_path.read_text(encoding="utf-8")
        formatted, diagnostics = format_source(source, str(source_path))
        self.assertIsNotNone(formatted, [item.message for item in diagnostics.items])
        self.assertEqual(formatted, source)


if __name__ == "__main__":
    unittest.main()
