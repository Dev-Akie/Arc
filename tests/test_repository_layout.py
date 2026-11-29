# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class RepositoryLayoutTests(unittest.TestCase):
    def test_canonical_compiler_layout_is_present(self):
        required = {
            "compiler": "compiler/README.md",
            "runtime": "runtime/README.md",
            "stdlib": "stdlib/README.md",
            "tests": "tests/README.md",
            "tools": "tools/README.md",
            "generated": "generated/README.md",
            "spec": "spec/README.md",
            "docs": "docs/README.md",
        }
        for directory, readme in required.items():
            with self.subTest(directory=directory):
                self.assertTrue((ROOT / directory).is_dir())
                self.assertTrue((ROOT / readme).is_file())


if __name__ == "__main__":
    unittest.main()
