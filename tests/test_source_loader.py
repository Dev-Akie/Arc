# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from compiler.stage0.arc0.source import SourceLoadError, SourceFile, load_source_file


ROOT = Path(__file__).resolve().parents[1]


class CanonicalSourceLoaderTests(unittest.TestCase):
    def test_loads_utf8_source_and_preserves_the_requested_identity(self):
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / "Main.Arc"
            path.write_bytes('public int main() { print("hé"); return 0; };\n'.encode("utf-8"))

            loaded = load_source_file(path)

        self.assertIsInstance(loaded, SourceFile)
        self.assertEqual(loaded.path, str(path))
        self.assertIn("hé", loaded.text)

    def test_normalizes_allowed_crlf_input_for_the_canonical_source_buffer(self):
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / "CrLf.Arc"
            path.write_bytes(b"public int main() {\r\n    return 0;\r\n};\r\n")

            loaded = load_source_file(path)

        self.assertNotIn("\r", loaded.text)
        self.assertEqual(loaded.text, "public int main() {\n    return 0;\n};\n")

    def test_rejects_missing_source_with_stable_diagnostic_code(self):
        missing = Path(tempfile.gettempdir()) / "arc-source-loader-does-not-exist.Arc"

        with self.assertRaises(SourceLoadError) as raised:
            load_source_file(missing)

        self.assertEqual(raised.exception.code, "ARC002")
        self.assertIn(str(missing), raised.exception.message)

    def test_rejects_invalid_utf8_with_stable_diagnostic_code(self):
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / "Invalid.Arc"
            path.write_bytes(b"public int main() {\xff };\n")

            with self.assertRaises(SourceLoadError) as raised:
                load_source_file(path)

        self.assertEqual(raised.exception.code, "ARC003")
        self.assertIn(str(path), raised.exception.message)

    def test_cli_reports_loader_errors_as_json_diagnostics(self):
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / "Invalid.Arc"
            path.write_bytes(b"\xff\xfe\xfd")

            result = subprocess.run(
                [sys.executable, "-m", "compiler.stage0.arc0", "--json", "check", str(path)],
                cwd=ROOT,
                text=True,
                capture_output=True,
                check=False,
            )

        self.assertEqual(result.returncode, 2)
        diagnostics = json.loads(result.stdout)
        self.assertEqual(diagnostics[0]["code"], "ARC003")
        self.assertEqual(diagnostics[0]["severity"], "error")


if __name__ == "__main__":
    unittest.main()
