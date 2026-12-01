# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import json
import unittest
from pathlib import Path

from compiler.stage0.arc0.pipeline import compile_source


ROOT = Path(__file__).resolve().parents[1]
ROADMAP = ROOT / "Arc.md"
RECORD = ROOT / "docs" / "task-068-invalid-fixtures.md"
MANIFEST = ROOT / "docs" / "task-068-invalid-fixtures.json"

TASK_DEFINITION = (
    "Create at least 100 invalid fixtures with the exact expected diagnostic "
    "category and source span."
)


class Task68InvalidFixtureTests(unittest.TestCase):
    def load_manifest(self) -> dict:
        self.assertTrue(RECORD.is_file(), "Task 68 evidence record is missing")
        self.assertTrue(MANIFEST.is_file(), "Task 68 fixture manifest is missing")
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        self.assertEqual(manifest["task"], 68)
        self.assertEqual(manifest["definition"], TASK_DEFINITION)
        return manifest

    def test_authoritative_definition_and_corpus_shape(self):
        manifest = self.load_manifest()
        roadmap = ROADMAP.read_text(encoding="utf-8")
        self.assertIn(f"68. {TASK_DEFINITION}", roadmap)
        fixtures = manifest["fixtures"]
        self.assertGreaterEqual(len(fixtures), 100)
        self.assertEqual(manifest["count"], len(fixtures))
        paths = [item["path"] for item in fixtures]
        self.assertEqual(len(paths), len(set(paths)))
        self.assertTrue(all(path.startswith("fixtures/invalid/") for path in paths))
        self.assertTrue(all(path.endswith(".Arc") for path in paths))
        self.assertTrue(all((ROOT / path).is_file() for path in paths))

    def test_each_fixture_has_exactly_one_expected_diagnostic(self):
        manifest = self.load_manifest()
        for entry in manifest["fixtures"]:
            with self.subTest(path=entry["path"]):
                path = ROOT / entry["path"]
                result = compile_source(path.read_text(encoding="utf-8"), entry["path"])
                self.assertFalse(result.ok)
                self.assertEqual(len(result.diagnostics.items), 1)
                diagnostic = result.diagnostics.items[0]
                expected = entry["diagnostic"]
                self.assertEqual(diagnostic.code, expected["code"])
                self.assertEqual(diagnostic.severity, expected["severity"])
                self.assertIsNotNone(diagnostic.span)
                self.assertEqual(
                    {
                        "start": {
                            "line": diagnostic.span.line,
                            "column": diagnostic.span.column,
                        },
                        "end": {
                            "line": diagnostic.span.display_end_line,
                            "column": diagnostic.span.display_end_column,
                        },
                    },
                    expected["range"],
                )
                message_contains = expected.get("message_contains")
                if message_contains:
                    self.assertIn(message_contains, diagnostic.message)

    def test_manifest_and_record_explain_stage0_boundary(self):
        manifest = self.load_manifest()
        record = RECORD.read_text(encoding="utf-8").lower()
        self.assertEqual(manifest["validation"]["diagnostic_count"], "exactly_one")
        self.assertIn("temporary python stage 0", record)
        self.assertIn("reference evaluator", record)
        self.assertIn("not native compilation", record)
        self.assertIn("source span", record)


if __name__ == "__main__":
    unittest.main()
