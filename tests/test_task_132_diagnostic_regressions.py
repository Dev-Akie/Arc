# SPDX-License-Identifier: Apache-2.0

"""Regression corpus for stable Arc diagnostic codes and categories."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from compiler.stage0.arc0.diagnostics import Diagnostic, DiagnosticCategory
from compiler.stage0.arc0.pipeline import compile_source


ROOT = Path(__file__).resolve().parents[1]
TASK_DEFINITION = "Add a diagnostic regression corpus and prevent message changes from hiding diagnostic categories."
MANIFEST = ROOT / "docs" / "task-132-diagnostic-regressions.json"
RECORD = ROOT / "docs" / "task-132-diagnostic-regressions.md"
SPEC = ROOT / "spec" / "diagnostic-regression-corpus.md"
BASE_CORPUS = ROOT / "docs" / "task-068-invalid-fixtures.json"
EXPECTED_CATEGORIES = {
    "source-loading": ("ARC002", "source"),
    "lexical": ("ARC100", "lexical"),
    "syntax": ("ARC212", "syntax"),
    "semantic": ("ARC324", "semantic"),
    "runtime": ("ARC423", "runtime"),
    "compiler": ("ARC517", "compiler"),
}
EXPECTED_RANGE_CATEGORIES = (
    (1, "source"),
    (100, "lexical"),
    (200, "syntax"),
    (300, "semantic"),
    (400, "runtime"),
    (500, "compiler"),
    (600, "internal"),
)


class Task132DiagnosticRegressionTests(unittest.TestCase):
    def run_cli(self, command: str, path: Path) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [
                sys.executable,
                "-m",
                "compiler.stage0.arc0",
                "--diagnostics-format",
                "json",
                command,
                str(path),
            ],
            cwd=ROOT,
            text=True,
            capture_output=True,
            check=False,
        )

    def test_authoritative_definition_and_frozen_corpus_exist(self):
        roadmap = (ROOT / "Arc.md").read_text(encoding="utf-8")
        self.assertIn(f"132. {TASK_DEFINITION}", roadmap)
        for path in (MANIFEST, RECORD, SPEC):
            self.assertTrue(path.is_file(), f"missing Task132 evidence: {path}")

        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        self.assertEqual(manifest["task"], 132)
        self.assertEqual(manifest["definition"], TASK_DEFINITION)
        self.assertIn(manifest["status"], {"implemented_not_verified", "verified"})
        self.assertTrue(all(manifest["requirements"].values()))
        self.assertEqual(manifest["fixture_corpus_count"], 100)
        self.assertEqual(len(manifest["fixture_cases"]), manifest["fixture_corpus_count"])
        self.assertIn("category expectations are independent of message text", manifest["stability_rule"])
        record = " ".join(RECORD.read_text(encoding="utf-8").split())
        specification = " ".join(SPEC.read_text(encoding="utf-8").split()).lower()
        self.assertIn(TASK_DEFINITION, record)
        self.assertIn("the category expectation is checked directly", specification)
        self.assertIn("never inferred from message words", specification)

    def test_existing_invalid_fixtures_keep_frozen_categories_codes_and_spans(self):
        self.assertTrue(MANIFEST.is_file(), "Task132 diagnostic corpus has not been created")
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        base = json.loads(BASE_CORPUS.read_text(encoding="utf-8"))
        by_path = {entry["path"]: entry["diagnostic"] for entry in base["fixtures"]}
        cases = manifest["fixture_cases"]
        self.assertEqual({case["path"] for case in cases}, set(by_path))
        self.assertEqual(len(cases), 100)
        self.assertEqual(
            {case["diagnostic"]["category"] for case in cases},
            {"lexical", "syntax", "semantic"},
        )

        for case in cases:
            with self.subTest(path=case["path"]):
                self.assertIn(case["path"], by_path)
                source_path = ROOT / case["path"]
                result = compile_source(source_path.read_text(encoding="utf-8"), case["path"])
                self.assertFalse(result.ok)
                self.assertEqual(len(result.diagnostics.items), 1)
                actual = result.diagnostics.items[0].to_dict()
                expected = case["diagnostic"]
                self.assertEqual(actual["code"], expected["code"])
                self.assertEqual(actual["category"], expected["category"])
                self.assertEqual(actual["severity"], expected["severity"])
                self.assertEqual(actual["range"], expected["range"])
                self.assertTrue(actual["message"].strip())

                base_expected = by_path[case["path"]]
                self.assertEqual(expected["code"], base_expected["code"])
                self.assertEqual(expected["severity"], base_expected["severity"])
                self.assertEqual(expected["range"], base_expected["range"])
                number = int(expected["code"][3:])
                expected_category = next(
                    category for lower_bound, category in reversed(EXPECTED_RANGE_CATEGORIES)
                    if number >= lower_bound
                )
                self.assertEqual(expected["category"], expected_category)

    def test_category_is_code_based_when_message_wording_changes(self):
        original = Diagnostic("ARC324", "error", "unknown name `missing`")
        reworded = Diagnostic("ARC324", "error", "lexical syntax runtime internal failure")
        self.assertEqual(original.category, DiagnosticCategory.SEMANTIC)
        self.assertEqual(reworded.category, DiagnosticCategory.SEMANTIC)
        self.assertNotEqual(original.message, reworded.message)
        self.assertEqual(original.to_dict()["category"], reworded.to_dict()["category"])

    def test_all_diagnostic_ranges_remain_explicitly_categorized(self):
        for number, category in EXPECTED_RANGE_CATEGORIES:
            with self.subTest(code=f"ARC{number:03d}"):
                diagnostic = Diagnostic(
                    f"ARC{number:03d}",
                    "error",
                    "message wording may mention a different diagnostic phase",
                )
                self.assertEqual(diagnostic.to_dict()["category"], category)

    def test_cli_json_categories_are_independent_of_diagnostic_messages(self):
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        declared_cases = {case["name"]: case for case in manifest["category_cli_cases"]}
        self.assertEqual(set(declared_cases), set(EXPECTED_CATEGORIES))
        for name, (expected_code, expected_category) in EXPECTED_CATEGORIES.items():
            with self.subTest(category=name):
                case = declared_cases[name]
                self.assertEqual(case["code"], expected_code)
                self.assertEqual(case["category"], expected_category)
                self.assertEqual(case["severity"], "error")
                command = case["command"]
                if name == "source-loading":
                    with tempfile.TemporaryDirectory(prefix="arc-task132-missing-") as directory:
                        path = Path(directory) / "missing.Arc"
                        result = self.run_cli(command, path)
                        self.assertFalse(path.exists())
                elif name == "runtime":
                    with tempfile.TemporaryDirectory(prefix="arc-task132-runtime-") as directory:
                        path = Path(directory) / "RuntimeFailure.Arc"
                        path.write_text(
                            "public int main() { return 1 / 0; };\n",
                            encoding="utf-8",
                        )
                        result = self.run_cli(command, path)
                        self.assertEqual(result.returncode, 1)
                        payload = json.loads(result.stderr)
                        self.assertEqual(payload["schema"], "arc-editor-diagnostics-v1")
                        diagnostics = payload["diagnostics"]
                        self.assert_category_fields(diagnostics, expected_code, expected_category)
                        continue
                else:
                    path = ROOT / case["input"]
                    result = self.run_cli(command, path)

                self.assertEqual(result.returncode, 2 if name in {"source-loading", "compiler"} else 1)
                output = result.stdout if name != "runtime" else result.stderr
                payload = json.loads(output)
                if name == "compiler":
                    self.assertEqual(payload["schema"], "arc-build-log-v1")
                else:
                    self.assertEqual(payload["schema"], "arc-editor-diagnostics-v1")
                self.assert_category_fields(payload["diagnostics"], expected_code, expected_category)

    def assert_category_fields(self, diagnostics: list[dict], code: str, category: str) -> None:
        self.assertEqual(len(diagnostics), 1)
        diagnostic = diagnostics[0]
        self.assertEqual(diagnostic["code"], code)
        self.assertEqual(diagnostic["category"], category)
        self.assertEqual(diagnostic["severity"], "error")
        self.assertIsInstance(diagnostic["message"], str)
        self.assertTrue(diagnostic["message"].strip())


if __name__ == "__main__":
    unittest.main()
