# SPDX-License-Identifier: Apache-2.0

"""Test-first verification for Global Task 70's nested fixture corpus."""

from __future__ import annotations

import json
from collections import Counter
from pathlib import Path
import unittest

from compiler.stage0.arc0.ir import IRVerifier
from compiler.stage0.arc0.lowering import lower_program
from compiler.stage0.arc0.pipeline import run_source


ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "docs" / "task-070-nested-fixtures.json"
RECORD = ROOT / "docs" / "task-070-nested-fixtures.md"
TASK_DEFINITION = "Create nested conditional, nested loop, switch, recursion, and scope fixtures."
EXPECTED_CATEGORIES = {"conditional", "loop", "switch", "recursion", "scope"}


class Task70NestedFixtureTests(unittest.TestCase):
    def test_authoritative_definition_record_and_manifest_exist(self):
        self.assertIn(f"70. {TASK_DEFINITION}", (ROOT / "Arc.md").read_text(encoding="utf-8"))
        self.assertTrue(RECORD.is_file(), "Task 70 evidence record is missing")
        self.assertTrue(MANIFEST.is_file(), "Task 70 fixture manifest is missing")
        record = RECORD.read_text(encoding="utf-8").lower()
        self.assertIn(TASK_DEFINITION.lower(), record)
        for topic in ("nested conditional", "nested loop", "switch", "recursion", "scope"):
            self.assertIn(topic, record)
        self.assertIn("temporary python stage 0", record)
        self.assertIn("reference evaluator", record)
        self.assertIn("not native compilation", record)

    def test_manifest_covers_each_required_fixture_category(self):
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        self.assertEqual(manifest["schema"], "arc-task-070-nested-fixtures-v1")
        self.assertEqual(manifest["task"], 70)
        self.assertEqual(manifest["definition"], TASK_DEFINITION)
        fixtures = manifest["fixtures"]
        self.assertEqual(manifest["count"], len(fixtures))
        self.assertGreaterEqual(len(fixtures), 25)
        self.assertEqual({item["category"] for item in fixtures}, EXPECTED_CATEGORIES)
        self.assertEqual(Counter(item["category"] for item in fixtures), Counter({category: 5 for category in EXPECTED_CATEGORIES}))
        paths = [item["path"] for item in fixtures]
        self.assertEqual(len(paths), len(set(paths)))
        self.assertTrue(all(path.startswith("fixtures/task70/") and path.endswith(".Arc") for path in paths))

    def test_every_fixture_compiles_runs_and_lowers_to_verified_ir(self):
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        for item in manifest["fixtures"]:
            with self.subTest(path=item["path"]):
                path = ROOT / item["path"]
                self.assertTrue(path.is_file())
                source = path.read_text(encoding="utf-8")
                result, execution, failure = run_source(source, item["path"])
                self.assertTrue(result.ok, [diagnostic.message for diagnostic in result.diagnostics.items])
                self.assertIsNone(failure)
                self.assertIsNotNone(execution)
                self.assertEqual(execution.output, item["expected_output"])
                self.assertEqual(execution.exit_code, item["expected_exit_code"])
                IRVerifier.assert_valid(lower_program(result.program))


if __name__ == "__main__":
    unittest.main()
