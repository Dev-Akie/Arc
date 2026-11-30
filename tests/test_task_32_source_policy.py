# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from compiler.stage0.arc0.source import SourceLoadError, load_source_file


ROOT = Path(__file__).resolve().parents[1]
TASK_DEFINITION = "Freeze the source encoding and newline policy; recommended source encoding is UTF-8."
POLICY = ROOT / "docs" / "task-032-source-encoding-and-newline-policy.md"


class Task32SourcePolicyTests(unittest.TestCase):
    def test_authoritative_definition_and_policy_record_exist(self):
        self.assertIn(f"32. {TASK_DEFINITION}", (ROOT / "Arc.md").read_text(encoding="utf-8"))
        text = POLICY.read_text(encoding="utf-8").lower()
        self.assertIn(TASK_DEFINITION.lower(), text)
        for term in (
            "utf-8",
            "lf",
            "crlf",
            "bare cr",
            "byte order mark",
            "final newline",
            "canonical in-memory",
            "arc003",
            "arc005",
        ):
            with self.subTest(term=term):
                self.assertIn(term, text)

    def test_accepts_utf8_lf_crlf_and_optional_bom_with_canonical_lf_text(self):
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / "Mixed.Arc"
            path.write_bytes(
                b"\xef\xbb\xbfpublic int main() {\r\n    print(\"caf\xc3\xa9\");\n};"
            )

            loaded = load_source_file(path)

        self.assertEqual(loaded.text, 'public int main() {\n    print("café");\n};')
        self.assertNotIn("\r", loaded.text)
        self.assertNotIn("\ufeff", loaded.text)

    def test_does_not_invent_a_final_newline(self):
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / "NoFinalNewline.Arc"
            path.write_bytes(b"public int main() { return 0; };")

            loaded = load_source_file(path)

        self.assertEqual(loaded.text[-1], ";")
        self.assertFalse(loaded.text.endswith("\n"))

    def test_rejects_a_bare_cr_as_an_unsupported_line_ending(self):
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / "BareCr.Arc"
            path.write_bytes(b"public int main() {\rreturn 0; };")

            with self.assertRaises(SourceLoadError) as raised:
                load_source_file(path)

        self.assertEqual(raised.exception.code, "ARC005")
        self.assertIn("LF or CRLF", raised.exception.message)


if __name__ == "__main__":
    unittest.main()
