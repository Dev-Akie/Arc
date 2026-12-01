# SPDX-License-Identifier: Apache-2.0

"""Test-first verification for Global Task 79 source-file loading."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from compiler.stage0.arc0.source import SourceLoadError, SourceFile, load_source_file


ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / "docs" / "task-079-source-file-loading.md"
ADR = ROOT / "decisions" / "0022-task-079-source-file-loading.md"
TASK_DEFINITION = "Implement source-file loading with UTF-8 validation and clear file-read errors."


class Task79SourceFileLoadingTests(unittest.TestCase):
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
        self.assertIn("79. " + TASK_DEFINITION, arc)
        self.assertTrue(RECORD.is_file())
        self.assertTrue(ADR.is_file())
        record = RECORD.read_text(encoding="utf-8")
        self.assertIn("Status: implemented_not_verified", record)
        self.assertIn(TASK_DEFINITION, record)

    def test_loads_valid_utf8_and_preserves_source_identity(self):
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / "Main.Arc"
            path.write_bytes('public int main() { print("café"); return 0; };\n'.encode("utf-8"))

            loaded = load_source_file(path)

        self.assertIsInstance(loaded, SourceFile)
        self.assertEqual(loaded.path, str(path))
        self.assertIn("café", loaded.text)

    def test_rejects_invalid_utf8_with_clear_stable_error(self):
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / "Invalid.Arc"
            path.write_bytes(b"public int main() {\xff };\n")

            with self.assertRaises(SourceLoadError) as raised:
                load_source_file(path)

        self.assertEqual(raised.exception.code, "ARC003")
        self.assertIn("not valid UTF-8", raised.exception.message)
        self.assertIn(str(path), raised.exception.message)

    def test_reports_missing_and_unreadable_paths_clearly(self):
        with tempfile.TemporaryDirectory() as temporary:
            missing = Path(temporary) / "Missing.Arc"
            with self.assertRaises(SourceLoadError) as missing_error:
                load_source_file(missing)

            directory = Path(temporary) / "Directory.Arc"
            directory.mkdir()
            with self.assertRaises(SourceLoadError) as unreadable_error:
                load_source_file(directory)

        self.assertEqual(missing_error.exception.code, "ARC002")
        self.assertIn("source file not found", missing_error.exception.message)
        self.assertIn(str(missing), missing_error.exception.message)
        self.assertEqual(unreadable_error.exception.code, "ARC004")
        self.assertIn("cannot read source file", unreadable_error.exception.message)
        self.assertIn(str(directory), unreadable_error.exception.message)

    def test_cli_surfaces_loader_errors_without_tracebacks(self):
        with tempfile.TemporaryDirectory() as temporary:
            invalid = Path(temporary) / "Invalid.Arc"
            invalid.write_bytes(b"\xff\xfe\xfd")
            missing = Path(temporary) / "Missing.Arc"

            invalid_result = self.run_cli("--json", "check", str(invalid))
            missing_result = self.run_cli("check", str(missing))

        self.assertEqual(invalid_result.returncode, 2)
        self.assertEqual(invalid_result.stderr, "")
        diagnostics = json.loads(invalid_result.stdout)
        self.assertEqual(diagnostics[0]["code"], "ARC003")
        self.assertEqual(diagnostics[0]["severity"], "error")

        self.assertEqual(missing_result.returncode, 2)
        self.assertIn("error ARC002", missing_result.stderr)
        self.assertNotIn("Traceback", missing_result.stderr)


if __name__ == "__main__":
    unittest.main()
