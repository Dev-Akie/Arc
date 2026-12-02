# SPDX-License-Identifier: Apache-2.0

"""Test-first verification for Global Task 85 front-end unit-test coverage."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from compiler.stage0.arc0.diagnostics import Diagnostic, DiagnosticBag
from compiler.stage0.arc0.source import SourceFile, SourceLoadError, SourceSpan, load_source_file, make_span


ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / "docs" / "task-085-frontend-tests.md"
ADR = ROOT / "decisions" / "0028-task-085-frontend-tests.md"
TASK_DEFINITION = "Add unit tests for command-line parsing, file loading, source mapping, and diagnostic formatting."


class Task85FrontendTests(unittest.TestCase):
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
        self.assertIn("85. " + TASK_DEFINITION, arc)
        self.assertTrue(RECORD.is_file())
        self.assertTrue(ADR.is_file())
        record = " ".join(RECORD.read_text(encoding="utf-8").split())
        self.assertRegex(record, r"Status: (implemented_not_verified|verified)")
        self.assertIn(TASK_DEFINITION, record)

    def test_command_line_unit_matrix_covers_public_argument_seams(self):
        source = str(ROOT / "examples" / "hello" / "Main.Arc")
        for arguments in (("version",), ("--edition", "0.1", "version"), ("version", "--json")):
            with self.subTest(arguments=arguments):
                result = self.run_cli(*arguments)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertIn("arc-seed 0.1.0-stage0", result.stdout)

        checked = self.run_cli("check", source)
        self.assertEqual(checked.returncode, 0, checked.stderr)
        self.assertIn("ok ", checked.stdout)

        missing_argument = self.run_cli("check")
        self.assertEqual(missing_argument.returncode, 2)
        self.assertIn("usage:", missing_argument.stderr.lower())

        structured = self.run_cli("--diagnostics-format", "json", "check", source)
        self.assertEqual(structured.returncode, 0, structured.stderr)
        report = json.loads(structured.stdout)
        self.assertEqual(report["schema"], "arc-editor-diagnostics-v1")
        self.assertEqual(report["status"], "ok")
        self.assertEqual(report["diagnostics"], [])

    def test_file_loading_unit_matrix_covers_identity_utf8_and_errors(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            valid = root / "Valid.Arc"
            valid.write_text('public int main() { print("café"); return 0; };\n', encoding="utf-8")
            loaded = load_source_file(valid)
            self.assertEqual(loaded.identity, str(valid))
            self.assertIn("café", loaded.text)

            invalid = root / "Invalid.Arc"
            invalid.write_bytes(b"public int main() {\xff };\n")
            with self.assertRaises(SourceLoadError) as invalid_error:
                load_source_file(invalid)
            self.assertEqual(invalid_error.exception.code, "ARC003")

            missing = root / "Missing.Arc"
            with self.assertRaises(SourceLoadError) as missing_error:
                load_source_file(missing)
            self.assertEqual(missing_error.exception.code, "ARC002")

    def test_source_mapping_unit_matrix_covers_character_and_byte_spans(self):
        source = SourceFile("mapping.Arc", "aé\nβ\n")
        self.assertEqual(source.identity, "mapping.Arc")
        self.assertEqual(source.line_column_at(3), (2, 1))
        self.assertEqual(source.byte_offset_at(2), 3)
        self.assertEqual(source.char_offset_at_byte(3), 2)
        with self.assertRaises(ValueError):
            source.char_offset_at_byte(2)

        span = make_span(source, 1, 4, 1, 2)
        self.assertIsInstance(span, SourceSpan)
        self.assertEqual(span.lexeme, "é\nβ")
        self.assertEqual((span.start_byte, span.end_byte), (1, 6))
        self.assertEqual((span.display_end_line, span.display_end_column), (2, 2))

    def test_diagnostic_formatting_unit_matrix_covers_text_json_and_stability(self):
        source = SourceFile("diagnostic.Arc", 'print("é");\n')
        span = make_span(source, 0, len('print("é")'), 1, 1)
        diagnostic = Diagnostic("ARC324", "error", "unknown name `é`", span, "Declare the name")
        bag = DiagnosticBag()
        bag.items.append(diagnostic)

        text = bag.items[0]
        self.assertEqual(text.message, "unknown name `é`")
        rendered = bag.as_json()
        self.assertEqual(rendered, bag.as_json())
        payload = json.loads(rendered)
        self.assertEqual(payload[0]["code"], "ARC324")
        self.assertEqual(payload[0]["range"]["start"], {"line": 1, "column": 1})

        editor = json.loads(
            bag.as_editor_json(command="check", source="diagnostic.Arc", configuration={"edition": "0.1"})
        )
        self.assertEqual(editor["schema"], "arc-editor-diagnostics-v1")
        self.assertEqual(editor["status"], "error")
        self.assertEqual(editor["diagnostics"][0]["message"], "unknown name `é`")

    def test_records_preserve_stage0_and_compiler_evaluator_boundaries(self):
        combined = " ".join(
            (RECORD.read_text(encoding="utf-8") + "\n" + ADR.read_text(encoding="utf-8")).split()
        )
        self.assertIn("temporary Python Stage 0", combined)
        self.assertIn("reference evaluator remains separate", combined)
        self.assertIn("native output", combined)
        self.assertIn("Arc self-hosting", combined)


if __name__ == "__main__":
    unittest.main()
