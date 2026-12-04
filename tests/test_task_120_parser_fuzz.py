# SPDX-License-Identifier: Apache-2.0
"""Parser fuzz and hostile-depth contract for Global Task 120."""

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
TASK_DEFINITION = "Add parser fuzzing and enforce recursion/depth limits for hostile source input."
RECORD = ROOT / "docs" / "task-120-parser-fuzz.md"
MANIFEST = ROOT / "docs" / "task-120-parser-fuzz.json"
RUNNER = ROOT / "tests" / "fuzz" / "parser_fuzz.py"
MAX_DEPTH = 64


def load_manifest() -> dict:
    if not RECORD.is_file() or not MANIFEST.is_file() or not RUNNER.is_file():
        raise AssertionError("Task 120 record, manifest, and parser fuzzer are required")
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    if manifest.get("schema") != "arc-task-120-parser-fuzz-v1":
        raise AssertionError("Task 120 manifest schema is not authoritative")
    return manifest


def parse_source(text: str):
    source = SourceFile("task-120-hostile.Arc", text)
    diagnostics = DiagnosticBag()
    tokens = Lexer(source, diagnostics).tokenize()
    program = Parser(tokens, diagnostics).parse()
    return source, program, diagnostics


def hostile_programs(depth: int) -> dict[str, str]:
    nested_parentheses = "(" * depth + "0" + ")" * depth
    nested_unary = "!" * depth + "true"
    nested_assignment = " = ".join(["value"] * (depth + 1))
    nested_blocks = "{ " * depth + "return 0;" + " };" * depth
    return {
        "parentheses": f"public int main() {{ return {nested_parentheses}; }};",
        "unary": f"public bool main() {{ return {nested_unary}; }};",
        "assignment": f"public int main() {{ {nested_assignment}; return 0; }};",
        "blocks": f"public int main() {{ {nested_blocks} return 0; }};",
    }


class Task120ParserFuzzTests(unittest.TestCase):
    def test_authority_record_preserves_exact_definition_and_scope(self):
        manifest = load_manifest()
        self.assertEqual(manifest["task"], 120)
        self.assertEqual(manifest["definition"], TASK_DEFINITION)
        self.assertEqual(manifest["bounds"]["max_parser_nesting_depth"], MAX_DEPTH)
        roadmap = (ROOT / "Arc.md").read_text(encoding="utf-8")
        self.assertIn(f"120. {TASK_DEFINITION}", roadmap)
        record = RECORD.read_text(encoding="utf-8")
        self.assertIn(TASK_DEFINITION, record)
        self.assertIn("temporary Python Stage 0", record)
        self.assertIn("reference evaluator", record)
        self.assertIn("Task 121", record)

    def test_manifest_bounds_arbitrary_bytes_unicode_and_depth_inputs(self):
        manifest = load_manifest()
        bounds = manifest["bounds"]
        self.assertGreaterEqual(bounds["byte_case_count"], 96)
        self.assertGreaterEqual(bounds["unicode_case_count"], 96)
        self.assertGreaterEqual(bounds["max_source_length"], 256)
        self.assertEqual(manifest["seeds"]["bytes"], 120120)
        self.assertEqual(manifest["seeds"]["unicode"], 120121)
        self.assertEqual(
            set(manifest["adversarial_shapes"]),
            {"parentheses", "unary", "assignment", "blocks"},
        )
        self.assertEqual(manifest["validation"]["failure_policy"], "any_unexpected_exception_is_failure")

    def test_parser_reports_bounded_depth_diagnostic_instead_of_host_recursion_failure(self):
        for shape, text in hostile_programs(MAX_DEPTH * 3).items():
            with self.subTest(shape=shape):
                source, program, diagnostics = parse_source(text)
                self.assertIsNotNone(program)
                matching = [item for item in diagnostics.items if item.code == "ARC264"]
                self.assertTrue(matching, [item.to_dict() for item in diagnostics.items])
                for item in diagnostics.items:
                    self.assertIsNotNone(item.span)
                    self.assertIs(item.span.source, source)
                    self.assertLessEqual(item.span.end, len(source.text))

    def test_reasonable_nesting_remains_accepted(self):
        for shape, text in hostile_programs(24).items():
            with self.subTest(shape=shape):
                _, program, diagnostics = parse_source(text)
                self.assertIsNotNone(program)
                self.assertFalse(diagnostics.has_errors, [item.to_dict() for item in diagnostics.items])

    def test_bounded_parser_fuzz_campaign_is_safe_and_repeatable(self):
        manifest = load_manifest()
        from tests.fuzz.parser_fuzz import run_campaign

        first = run_campaign(manifest)
        second = run_campaign(manifest)
        self.assertEqual(first, second)
        self.assertTrue(first["all_cases_passed"], first)
        self.assertEqual(first["byte_cases"], manifest["bounds"]["byte_case_count"])
        self.assertEqual(first["unicode_cases"], manifest["bounds"]["unicode_case_count"])
        self.assertEqual(first["failures"], [])
        self.assertGreater(first["diagnostics_observed"], 0)

    def test_manifest_audit_and_project_board_status_agree(self):
        manifest = load_manifest()
        audit = json.loads((ROOT / "docs" / "task-audit-1-770.json").read_text(encoding="utf-8"))
        board = json.loads((ROOT / "docs" / "project-board.json").read_text(encoding="utf-8"))
        audit_record = next(item for item in audit["records"] if item["task"] == 120)
        board_task = next(task for phase in board["phases"] for task in phase["tasks"] if task["id"] == 120)
        self.assertEqual(audit_record["definition"], TASK_DEFINITION)
        self.assertEqual(board_task["definition"], TASK_DEFINITION)
        self.assertIn(manifest["status"], {"implemented_not_verified", "verified"})
        if os.environ.get("ARC_AUDIT_GENERATION") != "1":
            self.assertEqual(manifest["status"], audit_record["status"])
            self.assertEqual(manifest["status"], board_task["status"])

    def test_ci_contributor_and_audit_gates_are_registered(self):
        workflow = (ROOT / ".github" / "workflows" / "arc-bootstrap.yml").read_text(encoding="utf-8")
        contributor_gate = (ROOT / "scripts" / "check_contributor_reproduction.py").read_text(encoding="utf-8")
        audit_generator = (ROOT / "scripts" / "generate_task_audit.py").read_text(encoding="utf-8")
        self.assertIn("tests.test_task_120_parser_fuzz", workflow)
        self.assertIn("tests/fuzz/parser_fuzz.py", contributor_gate)
        self.assertIn("tests.test_task_120_parser_fuzz", contributor_gate)
        self.assertIn("verify_task_120_focused_tests", audit_generator)


if __name__ == "__main__":
    unittest.main()
