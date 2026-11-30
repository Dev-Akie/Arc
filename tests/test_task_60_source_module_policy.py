# SPDX-License-Identifier: Apache-2.0

"""Focused verification for Global Task 60 source-module boundaries."""

from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from compiler.stage0.arc0.pipeline import compile_source, run_source


ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / "docs" / "task-060-source-module-policy.md"
SPEC = ROOT / "spec" / "source-module-policy.md"


class Task60SourceModulePolicyTests(unittest.TestCase):
    def run_cli(self, *arguments: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, "-m", "compiler.stage0.arc0", *arguments],
            cwd=ROOT,
            text=True,
            capture_output=True,
            check=False,
        )

    def test_authoritative_record_and_spec_freeze_the_exact_boundary(self):
        required_definition = "freeze source module boundaries and whether multiple source files are accepted in 0.1."
        for path in (RECORD, SPEC):
            self.assertTrue(path.is_file())
            text = " ".join(path.read_text(encoding="utf-8").lower().split())
            self.assertIn(required_definition, text)
        record = " ".join(RECORD.read_text(encoding="utf-8").lower().split())
        for topic in (
            "exactly one source file",
            "multiple source files are not accepted",
            "single compilation unit",
            "import",
            "module graph",
            "phase n",
            "temporary python stage 0",
            "separate reference evaluator",
        ):
            self.assertIn(topic, record)

    def test_pipeline_accepts_one_source_unit_and_preserves_its_identity(self):
        source = "public int main() { return 7; };\n"
        compiled = compile_source(source, "Task060Single.Arc")
        self.assertTrue(compiled.ok, [item.message for item in compiled.diagnostics.items])
        self.assertEqual(compiled.source.path, "Task060Single.Arc")

        compiled_again, execution, failure = run_source(source, "Task060Run.Arc")
        self.assertTrue(compiled_again.ok, [item.message for item in compiled_again.diagnostics.items])
        self.assertIsNone(failure)
        self.assertIsNotNone(execution)
        self.assertEqual(execution.exit_code, 7)

    def test_cli_accepts_one_path_but_rejects_a_second_source_path(self):
        with tempfile.TemporaryDirectory() as temporary:
            first = Path(temporary) / "Main.Arc"
            second = Path(temporary) / "Helper.Arc"
            first.write_text("public int main() { return 0; };\n", encoding="utf-8")
            second.write_text("public int helper() { return 1; };\n", encoding="utf-8")

            one_source = self.run_cli("check", str(first))
            two_sources = self.run_cli("check", str(first), str(second))

        self.assertEqual(one_source.returncode, 0)
        self.assertIn(f"ok {first}", one_source.stdout)
        self.assertEqual(two_sources.returncode, 2)
        self.assertEqual(two_sources.stdout, "")
        self.assertIn("unrecognized arguments", two_sources.stderr)

    def test_arc_01_does_not_fabricate_cross_file_import_semantics(self):
        source = 'import Helper;\npublic int main() { return 0; };\n'
        compiled = compile_source(source, "Task060Import.Arc")
        self.assertFalse(compiled.ok)
        self.assertTrue(compiled.diagnostics.items)
        self.assertNotEqual(compiled.diagnostics.items[0].code, "ARC000")


if __name__ == "__main__":
    unittest.main()
