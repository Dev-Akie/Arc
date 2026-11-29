# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import subprocess
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class Stage0BuildTests(unittest.TestCase):
    def test_stage0_build_check_is_deterministic_and_bootstrap_only(self):
        command = [sys.executable, "scripts/build_stage0.py", "--check"]
        first = subprocess.run(command, cwd=ROOT, text=True, capture_output=True, check=False)
        second = subprocess.run(command, cwd=ROOT, text=True, capture_output=True, check=False)
        self.assertEqual(first.returncode, 0, first.stderr)
        self.assertEqual(second.returncode, 0, second.stderr)
        self.assertEqual(first.stdout, second.stdout)
        self.assertIn('"status": "bootstrap_compiler"', first.stdout)
        self.assertIn('"language": "Python 3.13.17"', first.stdout)
        self.assertIn('"source_files":', first.stdout)


if __name__ == "__main__":
    unittest.main()
