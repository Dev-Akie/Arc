# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]

# These paths are copied from the initial repository structure in Arc.md
# Section 196.  The test deliberately checks the complete listed structure,
# not only the top-level directories that happened to exist in Stage 0.
SECTION_196_DIRECTORIES = (
    "decisions",
    "spec",
    "compiler",
    "compiler/stage0",
    "compiler/frontend",
    "compiler/ast",
    "compiler/semantic",
    "compiler/ir",
    "compiler/backend",
    "compiler/linker",
    "runtime",
    "runtime/core",
    "runtime/memory",
    "runtime/platform",
    "stdlib",
    "stdlib/Core",
    "tools",
    "tools/arc-cli",
    "tools/formatter",
    "tools/test-runner",
    "tests",
    "tests/lexer",
    "tests/parser",
    "tests/compile-pass",
    "tests/compile-fail",
    "tests/runtime",
    "tests/integration",
    "tests/fuzz",
    "examples",
    "examples/hello",
    "docs",
    "scripts",
    "release",
)


class Task23RepositoryStructureTests(unittest.TestCase):
    def setUp(self) -> None:
        self.arc = (ROOT / "Arc.md").read_text(encoding="utf-8")

    def test_authoritative_definition_and_section_196_are_preserved(self) -> None:
        self.assertIn(
            "23. Create the directory structure in Section 196 and add a short "
            "`README.md` inside each major subsystem directory.",
            self.arc,
        )
        section = self.arc[self.arc.index("## 196. Stage 0") : self.arc.index("## 197. Stage 1")]
        for path in ("compiler/", "runtime/", "stdlib/", "tools/", "tests/", "examples/", "release/"):
            self.assertIn(path, section, path)

    def test_every_section_196_directory_exists(self) -> None:
        missing = [path for path in SECTION_196_DIRECTORIES if not (ROOT / path).is_dir()]
        self.assertEqual(missing, [], f"missing Section 196 directories: {missing}")

    def test_every_major_subsystem_directory_has_a_short_readme(self) -> None:
        missing = [
            path
            for path in SECTION_196_DIRECTORIES
            if not (ROOT / path / "README.md").is_file()
        ]
        self.assertEqual(missing, [], f"directories without README.md: {missing}")
        for path in SECTION_196_DIRECTORIES:
            readme = (ROOT / path / "README.md").read_text(encoding="utf-8").strip()
            with self.subTest(path=path):
                self.assertGreaterEqual(len(readme), 40)

    def test_readmes_preserve_bootstrap_and_authority_boundaries(self) -> None:
        readmes = "\n".join(
            (ROOT / path / "README.md").read_text(encoding="utf-8")
            for path in SECTION_196_DIRECTORIES
        ).lower()
        self.assertIn("temporary", readmes)
        self.assertIn("arc.md", readmes)
        self.assertIn("python", readmes)
        self.assertIn("not implemented", readmes)


if __name__ == "__main__":
    unittest.main()
