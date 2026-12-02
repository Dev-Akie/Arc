# SPDX-License-Identifier: Apache-2.0

"""Test-first verification for Global Task 96 token-stream golden snapshots."""

from __future__ import annotations

import json
import unittest
from pathlib import Path

from compiler.stage0.arc0.diagnostics import DiagnosticBag
from compiler.stage0.arc0.lexer import Lexer
from compiler.stage0.arc0.snapshots import SNAPSHOT_SCHEMA, token_stream_snapshot
from compiler.stage0.arc0.source import SourceFile


ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / "docs" / "task-096-token-stream-snapshots.md"
GOLDEN_DIR = ROOT / "tests" / "golden" / "token_streams"
TASK_DEFINITION = "Implement token-stream snapshots for golden tests."


def lex_fixture(path: Path):
    relative = path.relative_to(ROOT).as_posix()
    source = SourceFile(relative, path.read_text(encoding="utf-8"))
    diagnostics = DiagnosticBag()
    tokens = Lexer(source, diagnostics).tokenize()
    return source, tokens, diagnostics


class Task96TokenSnapshotTests(unittest.TestCase):
    def test_authority_record_preserves_the_exact_task_boundary(self):
        roadmap = (ROOT / "Arc.md").read_text(encoding="utf-8")
        self.assertIn(f"96. {TASK_DEFINITION}", roadmap)
        self.assertTrue(RECORD.is_file())
        record = RECORD.read_text(encoding="utf-8")
        self.assertIn(TASK_DEFINITION, record)
        self.assertIn("Status: implemented_not_verified", record)
        self.assertIn("golden", record.lower())
        self.assertIn("deterministic", record.lower())

    def test_every_arc_fixture_has_a_matching_deterministic_snapshot(self):
        fixtures = sorted(GOLDEN_DIR.glob("*.Arc"))
        self.assertGreaterEqual(len(fixtures), 2)
        for fixture in fixtures:
            snapshot_path = fixture.with_suffix(".json")
            self.assertTrue(snapshot_path.is_file(), fixture)
            source, tokens, diagnostics = lex_fixture(fixture)
            self.assertFalse(diagnostics.has_errors, [item.to_dict() for item in diagnostics.items])
            expected = snapshot_path.read_text(encoding="utf-8")
            first = token_stream_snapshot(source, tokens)
            second = token_stream_snapshot(source, Lexer(source, DiagnosticBag()).tokenize())
            self.assertEqual(first, expected, fixture.name)
            self.assertEqual(first, second, fixture.name)

    def test_snapshots_are_canonical_json_with_source_spans_and_token_metadata(self):
        fixture = GOLDEN_DIR / "basic.Arc"
        source, tokens, diagnostics = lex_fixture(fixture)
        self.assertFalse(diagnostics.has_errors, [item.to_dict() for item in diagnostics.items])
        rendered = token_stream_snapshot(source, tokens)
        self.assertTrue(rendered.endswith("\n"))
        payload = json.loads(rendered)
        self.assertEqual(payload["schema"], SNAPSHOT_SCHEMA)
        self.assertEqual(payload["source"], "tests/golden/token_streams/basic.Arc")
        self.assertEqual(len(payload["tokens"]), len(tokens))
        for item in payload["tokens"]:
            self.assertEqual(
                set(item),
                {"interpolated", "kind", "lexeme", "numeric_base", "numeric_suffix", "span", "value"},
            )
            self.assertEqual(
                set(item["span"]),
                {"column", "end", "end_byte", "end_column", "end_line", "line", "start", "start_byte"},
            )
        self.assertEqual(payload["tokens"][-1]["kind"], "EOF")
        self.assertEqual(payload["tokens"][-1]["span"]["start"], payload["tokens"][-1]["span"]["end"])
        self.assertEqual(payload["tokens"][-1]["span"]["start_byte"], payload["tokens"][-1]["span"]["end_byte"])

        by_lexeme = {item["lexeme"]: item for item in payload["tokens"] if item["lexeme"]}
        self.assertEqual(by_lexeme["0x2A"]["value"], 42)
        self.assertEqual(by_lexeme["0x2A"]["numeric_base"], 16)
        self.assertEqual(by_lexeme['"Arc\\n"']["value"], "Arc\n")
        self.assertEqual(by_lexeme["'β'"]["value"], "β")


if __name__ == "__main__":
    unittest.main()
