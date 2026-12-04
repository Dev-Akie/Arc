# SPDX-License-Identifier: Apache-2.0

"""Test-first verification for Global Task 73's Arc 0.1 edition freeze."""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "spec" / "arc-0.1-edition.json"
RECORD = ROOT / "docs" / "task-073-edition-freeze.md"
ADR = ROOT / "decisions" / "0016-task-073-arc-0-1-edition-freeze.md"
CHECKER = ROOT / "scripts" / "check_edition_freeze.py"


class Task73EditionFreezeTests(unittest.TestCase):
    exact_definition = "Freeze the Arc 0.1 language edition and reject unreviewed syntax additions until the first conformance suite passes."

    def test_authoritative_definition_and_artifacts_exist(self):
        arc = (ROOT / "Arc.md").read_text(encoding="utf-8")
        self.assertIn("73. " + self.exact_definition, arc)
        self.assertTrue(MANIFEST.is_file())
        self.assertTrue(RECORD.is_file())
        self.assertTrue(ADR.is_file())
        self.assertTrue(CHECKER.is_file())
        record = RECORD.read_text(encoding="utf-8")
        self.assertIn("Status: verified", record)
        self.assertIn("temporary Python Stage 0", record)
        self.assertIn("separate reference evaluator", record)
        self.assertIn("first conformance suite", record)

    def test_manifest_freezes_authoritative_scope_and_conformance_gate(self):
        data = json.loads(MANIFEST.read_text(encoding="utf-8"))
        self.assertEqual(data["schema"], "arc-language-edition-freeze-v1")
        self.assertEqual(data["task"], 73)
        self.assertEqual(data["edition"], "Arc 0.1")
        self.assertEqual(data["definition"], self.exact_definition)
        self.assertEqual(data["freeze_state"], "frozen_until_first_conformance_suite_passes")
        self.assertTrue(data["syntax_addition_policy"]["reject_unreviewed"])
        self.assertEqual(data["conformance_suite"]["status"], "not_yet_passed")
        self.assertGreaterEqual(len(data["authoritative_files"]), 8)
        self.assertGreaterEqual(len(data["deferred_syntax"]), 8)
        for relative_path, digest in data["authoritative_files"].items():
            with self.subTest(path=relative_path):
                self.assertTrue((ROOT / relative_path).is_file())
                self.assertRegex(digest, r"^[0-9a-f]{64}$")
        for required in ("spec/Arc.ebnf", "spec/lexical-rules.md", "spec/type-system.md", "spec/runtime-semantics.md"):
            self.assertIn(required, data["authoritative_files"])
        for reviewed_alignment_source in (
            "spec/control-flow-policy.md",
            "decisions/0061-task-061-grammar-policy-alignment.md",
        ):
            self.assertIn(reviewed_alignment_source, data["authoritative_files"])
        for deferred in ("import", "class", "record", "trait", "interface", "generic", "async", "ownership"):
            self.assertIn(deferred, data["deferred_syntax"])

    def test_freeze_checker_accepts_the_committed_scope(self):
        result = subprocess.run(
            [sys.executable, str(CHECKER), "--root", str(ROOT)],
            cwd=ROOT,
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("verified arc-edition-freeze-v1", result.stdout)

    def test_freeze_checker_rejects_an_unreviewed_grammar_change(self):
        with tempfile.TemporaryDirectory(prefix="arc-task73-freeze-") as temporary:
            temp_root = Path(temporary)
            (temp_root / "spec").mkdir(parents=True)
            (temp_root / "decisions").mkdir(parents=True)
            shutil.copy2(MANIFEST, temp_root / "spec" / MANIFEST.name)
            shutil.copy2(ROOT / "spec" / "Arc.ebnf", temp_root / "spec" / "Arc.ebnf")
            shutil.copy2(ADR, temp_root / "decisions" / ADR.name)
            grammar = temp_root / "spec" / "Arc.ebnf"
            grammar.write_text(grammar.read_text(encoding="utf-8") + "\n(* unreviewed syntax *)\n", encoding="utf-8")
            result = subprocess.run(
                [sys.executable, str(CHECKER), "--root", str(temp_root)],
                cwd=ROOT,
                text=True,
                capture_output=True,
                check=False,
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("ARC_EDITION_UNREVIEWED", result.stderr)

    def test_ci_enforces_the_edition_freeze_gate(self):
        workflow = (ROOT / ".github" / "workflows" / "arc-bootstrap.yml").read_text(encoding="utf-8")
        self.assertIn("python scripts/check_edition_freeze.py", workflow)


if __name__ == "__main__":
    unittest.main()
