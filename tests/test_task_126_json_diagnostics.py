# SPDX-License-Identifier: Apache-2.0

"""Acceptance tests for Global Task 126 JSON diagnostic fields."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from compiler.stage0.arc0.diagnostics import DiagnosticBag


ROOT = Path(__file__).resolve().parents[1]
TASK_DEFINITION = "Support JSON diagnostics with file, range, code, severity, and message."
RECORD = ROOT / "docs" / "task-126-json-diagnostics.md"
SPEC = ROOT / "spec" / "diagnostics-json.md"
MANIFEST = ROOT / "docs" / "task-126-json-diagnostics.json"
REQUIRED_FIELDS = {"file", "range", "code", "severity", "message"}


class Task126JsonDiagnosticsTests(unittest.TestCase):
    def run_cli(self, *arguments: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, "-m", "compiler.stage0.arc0", *arguments],
            cwd=ROOT,
            text=True,
            capture_output=True,
            check=False,
        )

    def assert_required_fields(self, diagnostic: dict[str, object]) -> None:
        self.assertTrue(REQUIRED_FIELDS.issubset(diagnostic))
        self.assertIsInstance(diagnostic["code"], str)
        self.assertIsInstance(diagnostic["severity"], str)
        self.assertIsInstance(diagnostic["message"], str)

    def test_authoritative_definition_spec_and_evidence_record_exist(self):
        roadmap = (ROOT / "Arc.md").read_text(encoding="utf-8")
        self.assertIn(f"126. {TASK_DEFINITION}", roadmap)
        self.assertTrue(RECORD.is_file())
        self.assertTrue(SPEC.is_file())
        self.assertTrue(MANIFEST.is_file())
        record = " ".join(RECORD.read_text(encoding="utf-8").split())
        specification = SPEC.read_text(encoding="utf-8")
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        self.assertIn(TASK_DEFINITION, record)
        self.assertIn("file", specification)
        self.assertIn("range", specification)
        self.assertEqual(manifest["task"], 126)
        self.assertEqual(manifest["definition"], TASK_DEFINITION)
        self.assertIn(manifest["status"], {"implemented_not_verified", "verified"})
        self.assertTrue(all(manifest["requirements"].values()))

    def test_legacy_json_includes_all_fields_and_exact_source_range(self):
        result = self.run_cli("--json", "check", "fixtures/invalid/UnknownName.Arc")
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stderr, "")
        diagnostics = json.loads(result.stdout)
        self.assertEqual(len(diagnostics), 1)
        diagnostic = diagnostics[0]
        self.assert_required_fields(diagnostic)
        self.assertEqual(diagnostic["file"], "fixtures/invalid/UnknownName.Arc")
        self.assertEqual(diagnostic["range"], {
            "start": {"line": 4, "column": 11},
            "end": {"line": 4, "column": 22},
        })
        self.assertEqual(diagnostic["code"], "ARC324")
        self.assertEqual(diagnostic["severity"], "error")
        self.assertEqual(diagnostic["message"], "unknown name `notDeclared`")

    def test_editor_json_envelope_preserves_all_diagnostic_fields(self):
        result = self.run_cli(
            "--diagnostics-format", "json", "check", "fixtures/invalid/UnknownName.Arc"
        )
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stderr, "")
        payload = json.loads(result.stdout)
        self.assertEqual(payload["schema"], "arc-editor-diagnostics-v1")
        diagnostic = payload["diagnostics"][0]
        self.assert_required_fields(diagnostic)
        self.assertEqual(diagnostic["file"], "fixtures/invalid/UnknownName.Arc")
        self.assertEqual(diagnostic["range"]["start"], {"line": 4, "column": 11})
        self.assertEqual(diagnostic["code"], "ARC324")
        self.assertEqual(diagnostic["severity"], "error")
        self.assertEqual(diagnostic["message"], "unknown name `notDeclared`")

    def test_source_loading_error_names_file_and_explicitly_omits_unknown_range(self):
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / "InvalidUtf8.Arc"
            path.write_bytes(b"\xff\xfe")
            result = self.run_cli("--json", "check", str(path))

        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stderr, "")
        diagnostic = json.loads(result.stdout)[0]
        self.assert_required_fields(diagnostic)
        self.assertEqual(diagnostic["file"], str(path))
        self.assertIsNone(diagnostic["range"])
        self.assertEqual(diagnostic["code"], "ARC003")
        self.assertEqual(diagnostic["severity"], "error")
        self.assertIn("not valid UTF-8", diagnostic["message"])

    def test_spanless_diagnostic_serializes_null_location_fields(self):
        diagnostics = DiagnosticBag()
        diagnostics.add("ARC517", "native backend unavailable")

        payload = json.loads(diagnostics.as_json())
        self.assert_required_fields(payload[0])
        self.assertIsNone(payload[0]["file"])
        self.assertIsNone(payload[0]["range"])
        self.assertEqual(payload[0]["code"], "ARC517")
        self.assertEqual(payload[0]["severity"], "error")
        self.assertEqual(payload[0]["message"], "native backend unavailable")

    def test_runtime_json_keeps_program_output_separate_from_complete_diagnostic(self):
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / "RuntimeFailure.Arc"
            path.write_text(
                'public int main() { print("before"); return 1 / 0; };\n',
                encoding="utf-8",
            )
            result = self.run_cli("--json", "run", str(path))

        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout, "before\n")
        diagnostic = json.loads(result.stderr)[0]
        self.assert_required_fields(diagnostic)
        self.assertEqual(diagnostic["file"], str(path))
        self.assertIsInstance(diagnostic["range"], dict)
        self.assertEqual(diagnostic["code"], "ARC423")
        self.assertEqual(diagnostic["severity"], "error")
        self.assertIn("division by zero", diagnostic["message"])
        self.assertNotIn("\x1b[", result.stderr)


if __name__ == "__main__":
    unittest.main()
