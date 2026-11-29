# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import json
import os
import subprocess
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


@unittest.skipIf(os.environ.get("ARC_REPRODUCIBLE_CHECK") == "1", "outer reproducibility check owns the clean-copy invocation")
class ReproducibleStage0Tests(unittest.TestCase):
    def test_clean_copy_reproduces_bootstrap_manifest_and_suite(self):
        result = subprocess.run(
            [sys.executable, "scripts/check_reproducible_stage0.py"],
            cwd=ROOT,
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        report = json.loads(result.stdout)
        self.assertTrue(report["clean_copy"])
        self.assertTrue(report["manifest_match"])
        self.assertTrue(report["tests_passed"])


if __name__ == "__main__":
    unittest.main()
