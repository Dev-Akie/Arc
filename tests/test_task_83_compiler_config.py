# SPDX-License-Identifier: Apache-2.0

"""Test-first verification for Global Task 83 compiler configuration."""

from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

from compiler.stage0.arc0.config import (
    DEFAULT_DIAGNOSTICS_FORMAT,
    DEFAULT_EDITION,
    DEFAULT_OPTIMIZATION_MODE,
    DEFAULT_TARGET,
    CompilerConfig,
    CompilerConfigError,
    build_report,
)


ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / "docs" / "task-083-compiler-config.md"
ADR = ROOT / "decisions" / "0026-task-083-compiler-config.md"
TASK_DEFINITION = "Implement a compiler configuration object for edition, target, optimization mode, output path, and diagnostics format."


class Task83CompilerConfigTests(unittest.TestCase):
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
        self.assertIn("83. " + TASK_DEFINITION, arc)
        self.assertTrue(RECORD.is_file())
        self.assertTrue(ADR.is_file())
        record = " ".join(RECORD.read_text(encoding="utf-8").split())
        self.assertIn("Status: implemented_not_verified", record)
        self.assertIn(TASK_DEFINITION, record)

    def test_defaults_and_serialization_cover_every_required_field(self):
        config = CompilerConfig()
        self.assertEqual(config.edition, DEFAULT_EDITION)
        self.assertEqual(config.target, DEFAULT_TARGET)
        self.assertEqual(config.optimization_mode, DEFAULT_OPTIMIZATION_MODE)
        self.assertIsNone(config.output_path)
        self.assertEqual(config.diagnostics_format, DEFAULT_DIAGNOSTICS_FORMAT)
        self.assertEqual(
            config.to_dict(),
            {
                "edition": DEFAULT_EDITION,
                "target": DEFAULT_TARGET,
                "optimization_mode": DEFAULT_OPTIMIZATION_MODE,
                "output_path": None,
                "diagnostics_format": DEFAULT_DIAGNOSTICS_FORMAT,
            },
        )

        configured = CompilerConfig(
            edition="0.1",
            target="x86_64-linux-elf",
            optimization_mode="release",
            output_path="build/arc-program",
            diagnostics_format="json",
        )
        self.assertEqual(configured.output_path, Path("build/arc-program"))
        self.assertEqual(configured.to_dict()["output_path"], str(Path("build/arc-program")))
        self.assertEqual(build_report("arc-seed test", configured)["configuration"], configured.to_dict())

    def test_invalid_configuration_is_rejected_without_claiming_support(self):
        invalid = (
            {"edition": ""},
            {"target": ""},
            {"optimization_mode": "turbo"},
            {"diagnostics_format": "xml"},
            {"output_path": ""},
        )
        for overrides in invalid:
            with self.subTest(overrides=overrides):
                with self.assertRaises(CompilerConfigError):
                    CompilerConfig(**overrides)

    def test_cli_builds_one_configuration_from_options_before_or_after_command(self):
        options = (
            "--edition",
            "0.1",
            "--target",
            "x86_64-linux-elf",
            "--optimization-mode",
            "release",
            "--output",
            "build/arc-program",
            "--diagnostics-format",
            "json",
        )
        for arguments in (("version", *options), (*options, "version")):
            with self.subTest(arguments=arguments):
                result = self.run_cli(*arguments)
                self.assertEqual(result.returncode, 0, result.stderr)
                report = json.loads(result.stdout)
                self.assertEqual(
                    report["configuration"],
                    {
                        "edition": "0.1",
                        "target": "x86_64-linux-elf",
                        "optimization_mode": "release",
                        "output_path": str(Path("build/arc-program")),
                        "diagnostics_format": "json",
                    },
                )

    def test_task_record_preserves_stage0_and_long_term_boundaries(self):
        combined = RECORD.read_text(encoding="utf-8") + "\n" + ADR.read_text(encoding="utf-8")
        self.assertIn("temporary Python Stage 0", combined)
        self.assertIn("reference evaluator remains separate", combined)
        self.assertIn("native output", combined)
        self.assertIn("Arc self-hosting", combined)


if __name__ == "__main__":
    unittest.main()
