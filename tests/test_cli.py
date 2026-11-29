# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class ArcCliTests(unittest.TestCase):
    def run_cli(self, *arguments):
        return subprocess.run(
            [sys.executable, "-m", "compiler.stage0.arc0", *arguments],
            cwd=ROOT,
            text=True,
            capture_output=True,
            check=False,
        )

    def test_version(self):
        result = self.run_cli("version")
        self.assertEqual(result.returncode, 0)
        self.assertIn("arc-seed 0.1.0-stage0", result.stdout)

    def test_version_reports_bootstrap_host_target_features_and_build(self):
        result = self.run_cli("version")
        self.assertEqual(result.returncode, 0)
        self.assertIn("status: bootstrap_compiler", result.stdout)
        self.assertIn("target: x86_64-linux-elf", result.stdout)
        self.assertIn("native backend: unavailable", result.stdout)
        self.assertIn("build: scripts/build_stage0.py --check", result.stdout)

        structured = self.run_cli("--json", "version")
        self.assertEqual(structured.returncode, 0)
        report = json.loads(structured.stdout)
        self.assertEqual(report["status"], "bootstrap_compiler")
        self.assertFalse(report["target"]["available"])
        self.assertIn("lexer", report["features"])

    def test_check_and_tokens_commands(self):
        source = str(ROOT / "examples" / "hello" / "Main.Arc")
        checked = self.run_cli("check", source)
        self.assertEqual(checked.returncode, 0)
        self.assertIn("ok", checked.stdout)
        tokens = self.run_cli("tokens", source)
        self.assertEqual(tokens.returncode, 0)
        self.assertIn("KEYWORD 'public'", tokens.stdout)
        self.assertIn("EOF", tokens.stdout)

    def test_json_diagnostics(self):
        source = str(ROOT / "fixtures" / "invalid" / "UnknownName.Arc")
        result = self.run_cli("--json", "check", source)
        self.assertEqual(result.returncode, 1)
        self.assertIn('"code": "ARC324"', result.stdout)

    def test_build_reports_native_backend_gap(self):
        source = str(ROOT / "examples" / "hello" / "Main.Arc")
        result = self.run_cli("build", source)
        self.assertEqual(result.returncode, 2)
        self.assertIn("native backend is not implemented", result.stderr)


if __name__ == "__main__":
    unittest.main()
