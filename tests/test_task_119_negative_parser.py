# SPDX-License-Identifier: Apache-2.0
"""Negative parser matrix for Global Task 119."""

from __future__ import annotations

import json
import os
import unittest
from pathlib import Path

from compiler.stage0.arc0.diagnostics import DiagnosticBag
from compiler.stage0.arc0.lexer import Lexer
from compiler.stage0.arc0.parser import Parser
from compiler.stage0.arc0.source import SourceFile


ROOT = Path(__file__).resolve().parents[1]
TASK_DEFINITION = (
    "Add negative parser tests for missing semicolons, missing braces, malformed declarations, "
    "malformed calls, and malformed control flow."
)

# Each entry is source that must be rejected, the stable parser diagnostic,
# and the exact offending token (or <EOF> for a missing closing delimiter).
NEGATIVE_CASES: dict[str, tuple[tuple[str, str, str], ...]] = {
    "missing_semicolons": (
        ("int global = 1", "ARC205", "<EOF>"),
        ("public int main() { return 0 } ;", "ARC216", "}"),
        ("public int main() { invoke() };", "ARC220", "}"),
    ),
    "missing_braces": (
        ("int main() return 0;", "ARC221", "return"),
        ("int main() { return 0;", "ARC222", "<EOF>"),
        ("public int main() { if (true) return 1; };", "ARC221", "return"),
    ),
    "malformed_declarations": (
        ("var = 1;", "ARC209", "="),
        ("var value = ;", "ARC260", ";"),
        ("public int main(int) { return 0; };", "ARC206", ")"),
    ),
    "malformed_calls": (
        ("public int main() { invoke(, 1); return 0; };", "ARC260", ","),
        ("public int main() { invoke(1; return 0; };", "ARC255", ";"),
        ("public int main() { invoke(1,); return 0; };", "ARC260", "<last:)>"),
    ),
    "malformed_control_flow": (
        ("public int main() { if true {}; return 0; };", "ARC225", "true"),
        ("public int main() { while (true {}; return 0; };", "ARC246", "<last:{>"),
        ("public int main() { do {} until (true); return 0; };", "ARC248", "until"),
    ),
}


def parse_source(name: str, text: str):
    diagnostics = DiagnosticBag()
    source = SourceFile(name, text)
    tokens = Lexer(source, diagnostics).tokenize()
    program = Parser(tokens, diagnostics).parse()
    return source, program, diagnostics


class Task119NegativeParserTests(unittest.TestCase):
    def test_exact_authoritative_task_definition_is_preserved(self):
        roadmap = (ROOT / "Arc.md").read_text(encoding="utf-8")
        self.assertIn(f"119. {TASK_DEFINITION}", roadmap)

    def test_matrix_covers_all_five_required_negative_categories(self):
        self.assertEqual(
            set(NEGATIVE_CASES),
            {
                "missing_semicolons",
                "missing_braces",
                "malformed_declarations",
                "malformed_calls",
                "malformed_control_flow",
            },
        )
        self.assertEqual(sum(map(len, NEGATIVE_CASES.values())), 15)

    def test_every_case_reports_its_expected_parser_diagnostic_and_exact_span(self):
        for category, cases in NEGATIVE_CASES.items():
            for index, (text, expected_code, marker) in enumerate(cases):
                with self.subTest(category=category, case=index, expected=expected_code):
                    source, program, diagnostics = parse_source(
                        f"Task119_{category}_{index}.Arc", text
                    )
                    codes = [item.code for item in diagnostics.items]
                    self.assertIsNotNone(program)
                    self.assertIn(expected_code, codes, [item.to_dict() for item in diagnostics.items])
                    self.assertTrue(codes)
                    self.assertTrue(
                        all(code.startswith("ARC2") for code in codes),
                        [item.to_dict() for item in diagnostics.items],
                    )
                    self.assertTrue(all(item.span.source is source for item in diagnostics.items))
                    diagnostic = next(item for item in diagnostics.items if item.code == expected_code)
                    if marker == "<EOF>":
                        marker_text = ""
                        start = len(text)
                    elif marker.startswith("<last:") and marker.endswith(">"):
                        marker_text = marker[6:-1]
                        start = text.rfind(marker_text)
                    else:
                        marker_text = marker
                        start = text.index(marker_text)
                    end = start + len(marker_text)
                    self.assertGreaterEqual(start, 0)
                    self.assertEqual((diagnostic.span.start, diagnostic.span.end), (start, end))
                    self.assertEqual(diagnostic.span.lexeme, marker_text)
                    self.assertEqual(
                        (diagnostic.span.line, diagnostic.span.column),
                        source.line_column_at(start),
                    )

    def test_task_record_and_focused_gates_are_registered(self):
        record = ROOT / "docs" / "task-119-negative-parser.md"
        manifest_path = ROOT / "docs" / "task-119-negative-parser.json"
        self.assertTrue(record.is_file())
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        record_text = record.read_text(encoding="utf-8")
        self.assertEqual(manifest["task"], 119)
        self.assertEqual(manifest["definition"], TASK_DEFINITION)
        self.assertIn(f"**Current status:** `{manifest['status']}`", record_text)
        implementation = manifest["implementation"]
        self.assertEqual(implementation["case_count"], 15)
        self.assertEqual(set(implementation["required_categories"]), set(NEGATIVE_CASES))
        self.assertEqual(
            implementation["cases_by_category"],
            {category: [code for _, code, _ in cases] for category, cases in NEGATIVE_CASES.items()},
        )
        workflow = (ROOT / ".github" / "workflows" / "arc-bootstrap.yml").read_text(encoding="utf-8")
        self.assertIn("tests.test_task_119_negative_parser", workflow)
        contributor_gate = (ROOT / "scripts" / "check_contributor_reproduction.py").read_text(encoding="utf-8")
        self.assertIn("tests/test_task_119_negative_parser.py", contributor_gate)
        self.assertIn("tests.test_task_119_negative_parser", contributor_gate)
        generator = (ROOT / "scripts" / "generate_task_audit.py").read_text(encoding="utf-8")
        self.assertIn("verify_task_119_focused_tests", generator)

    def test_manifest_generated_audit_and_project_board_status_agree(self):
        manifest = json.loads((ROOT / "docs" / "task-119-negative-parser.json").read_text(encoding="utf-8"))
        audit = json.loads((ROOT / "docs" / "task-audit-1-770.json").read_text(encoding="utf-8"))
        board = json.loads((ROOT / "docs" / "project-board.json").read_text(encoding="utf-8"))
        audit_record = next(item for item in audit["records"] if item["task"] == 119)
        board_task = next(task for phase in board["phases"] for task in phase["tasks"] if task["id"] == 119)
        self.assertEqual(audit_record["definition"], TASK_DEFINITION)
        self.assertEqual(board_task["definition"], TASK_DEFINITION)
        self.assertIn(manifest["status"], {"implemented_not_verified", "verified"})
        if os.environ.get("ARC_AUDIT_GENERATION") != "1":
            self.assertEqual(manifest["status"], audit_record["status"])
            self.assertEqual(manifest["status"], board_task["status"])


if __name__ == "__main__":
    unittest.main()