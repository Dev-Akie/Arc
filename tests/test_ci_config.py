# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class CIConfigTests(unittest.TestCase):
    def test_bootstrap_ci_declares_all_local_gates(self):
        workflow = (ROOT / ".github" / "workflows" / "arc-bootstrap.yml").read_text(encoding="utf-8")
        for command in (
            "python scripts/build_stage0.py --check",
            "python scripts/check_documentation_links.py",
            "python -m unittest tests.test_repository_layout -v",
            "python -m unittest discover -s tests -v",
            "python -m compileall -q compiler",
            "git diff --check",
            "fmt",
            "ir",
        ):
            with self.subTest(command=command):
                self.assertIn(command, workflow)
        self.assertIn("python-version: \"3.13\"", workflow)


if __name__ == "__main__":
    unittest.main()
