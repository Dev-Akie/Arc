# SPDX-License-Identifier: Apache-2.0

"""Test-first verification for Global Task 84 build-log and editor output contracts."""

from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

from compiler.stage0.arc0.buildlog import (
    BUILD_LOG_SCHEMA,
    EDITOR_DIAGNOSTICS_SCHEMA,
    BuildLog,
)
from compiler.stage0.arc0.config import CompilerConfig
from compiler.stage0.arc0.diagnostics import DiagnosticBag
from compiler.stage0.arc0.source import SourceFile, make_span


ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / "docs" / "task-084-build-logs.md"
ADR = ROOT / "decisions" / "0027-task-084-build-logs.md"
TASK_DEFINITION = "Implement deterministic build logs and machine-readable diagnostic output for editor integration."


class Task84BuildLogTests(unittest.TestCase):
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
        self.assertIn("84. " + TASK_DEFINITION, arc)
        self.assertTrue(RECORD.is_file())
        self.assertTrue(ADR.is_file())
        record = " ".join(RECORD.read_text(encoding="utf-8").split())
        self.assertRegex(record, r"Status: (implemented_not_verified|verified)")
        self.assertIn(TASK_DEFINITION, record)

    def test_build_log_is_stable_and_contains_configuration_and_ordered_events(self):
        configuration = CompilerConfig(
            edition="0.1",
            target="x86_64-linux-elf",
            optimization_mode="release",
            output_path="build/arc-program",
            diagnostics_format="json",
        )
        log = BuildLog("build", "examples/hello/Main.Arc", configuration)
        log.record("source.load", "succeeded", encoding="utf-8")
        log.record("compile", "succeeded", diagnostic_count=0)
        log.record("native.backend", "unavailable", reason="stage0")
        log.finish("failed", exit_code=2)

        encoded = log.as_json()
        self.assertEqual(encoded, log.as_json())
        payload = json.loads(encoded)
        self.assertEqual(payload["schema"], BUILD_LOG_SCHEMA)
        self.assertEqual(payload["command"], "build")
        self.assertEqual(payload["configuration"], configuration.to_dict())
        self.assertEqual([event["sequence"] for event in payload["events"]], [1, 2, 3, 4, 5])
        self.assertEqual(
            [event["name"] for event in payload["events"]],
            ["command.start", "source.load", "compile", "native.backend", "command.finish"],
        )
        self.assertEqual(payload["result"], {"exit_code": 2, "status": "failed"})
        self.assertNotIn("timestamp", encoded)

    def test_editor_diagnostics_are_a_stable_machine_readable_envelope(self):
        source = SourceFile("Editor.Arc", "public int main() { return missing; };\n")
        span = make_span(source, 27, 34, 1, 28)
        diagnostics = DiagnosticBag()
        diagnostics.add("ARC324", "unknown name", span)
        configuration = CompilerConfig(diagnostics_format="json")

        encoded = diagnostics.as_editor_json(
            command="check",
            source="Editor.Arc",
            configuration=configuration,
        )
        payload = json.loads(encoded)
        self.assertEqual(payload["schema"], EDITOR_DIAGNOSTICS_SCHEMA)
        self.assertEqual(payload["status"], "error")
        self.assertEqual(payload["command"], "check")
        self.assertEqual(payload["source"], "Editor.Arc")
        self.assertEqual(payload["configuration"], configuration.to_dict())
        self.assertEqual(payload["diagnostics"][0]["code"], "ARC324")
        self.assertEqual(encoded, diagnostics.as_editor_json(command="check", source="Editor.Arc", configuration=configuration))

    def test_cli_check_uses_editor_envelope_only_for_explicit_diagnostics_format(self):
        source = str(ROOT / "fixtures" / "invalid" / "UnknownName.Arc")
        structured = self.run_cli("--diagnostics-format", "json", "check", source)
        self.assertEqual(structured.returncode, 1)
        payload = json.loads(structured.stdout)
        self.assertEqual(payload["schema"], EDITOR_DIAGNOSTICS_SCHEMA)
        self.assertEqual(payload["command"], "check")
        self.assertEqual(payload["diagnostics"][0]["code"], "ARC324")
        self.assertEqual(payload["configuration"]["diagnostics_format"], "json")

        legacy = self.run_cli("--json", "check", source)
        self.assertEqual(legacy.returncode, 1)
        legacy_payload = json.loads(legacy.stdout)
        self.assertIsInstance(legacy_payload, list)
        self.assertEqual(legacy_payload[0]["code"], "ARC324")

    def test_cli_build_emits_deterministic_machine_readable_log(self):
        source = str(ROOT / "examples" / "hello" / "Main.Arc")
        first = self.run_cli("--diagnostics-format", "json", "build", source)
        second = self.run_cli("--diagnostics-format", "json", "build", source)
        self.assertEqual(first.returncode, 2)
        self.assertEqual(first.stderr, "")
        self.assertEqual(first.stdout, second.stdout)
        payload = json.loads(first.stdout)
        self.assertEqual(payload["schema"], BUILD_LOG_SCHEMA)
        self.assertEqual(payload["result"], {"exit_code": 2, "status": "failed"})
        self.assertEqual(payload["diagnostics"][0]["code"], "ARC517")
        self.assertEqual(payload["configuration"]["diagnostics_format"], "json")
        self.assertEqual(payload["events"][-2]["status"], "unavailable")


if __name__ == "__main__":
    unittest.main()
