# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from compiler.stage0.arc0.ast import AST_NODE_TYPES, ast_to_data, validate_ast
from compiler.stage0.arc0.diagnostics import DiagnosticBag
from compiler.stage0.arc0.lexer import Lexer
from compiler.stage0.arc0.parser import Parser
from compiler.stage0.arc0.source import SourceFile


ROOT = Path(__file__).resolve().parents[1]
TASK_DEFINITION = "Implement AST pretty-print/debug output."
RECORD = ROOT / "docs" / "task-117-ast-debug-output.md"
MANIFEST = ROOT / "docs" / "task-117-ast-debug-output.json"
DECISION = ROOT / "decisions" / "0059-task-117-ast-debug-output.md"
SOURCE_TEXT = """int global = 0;
public int main(int count) {
    var value: int = -count;
    var values = [value, 2];
    value = value + 1;
    value = values[0];
    value = value.member;
    value = values[0]->int;
    print(value);
    if (true) { value = value; } else if (false) { value = value; } else { value = value; };
    switch (value) { option 1 if true { value = value; } default { value = value; } };
    repeat i from 0 to 1 step 1 { value += i; };
    repeat each (i, item) in values { value += item; };
    while (false) { break; };
    do { continue; } while (false);
    return value;
};
"""
CLI_SOURCE_TEXT = "public int main() { var value: int = 1; return value; };\n"


def parse_program(text: str):
    diagnostics = DiagnosticBag()
    source = SourceFile("Task117.Arc", text)
    program = Parser(Lexer(source, diagnostics).tokenize(), diagnostics).parse()
    return program, diagnostics


def serialized_node_names(value):
    if isinstance(value, dict):
        names = {value["node"]} if "node" in value else set()
        for child in value.values():
            names.update(serialized_node_names(child))
        return names
    if isinstance(value, list):
        names = set()
        for child in value:
            names.update(serialized_node_names(child))
        return names
    return set()


def contains_span_key(value):
    if isinstance(value, dict):
        return "span" in value or any(contains_span_key(child) for child in value.values())
    if isinstance(value, list):
        return any(contains_span_key(child) for child in value)
    return False


class Task117AstDebugOutputTests(unittest.TestCase):
    def test_authoritative_definition_and_evidence_records_exist(self):
        self.assertIn(f"117. {TASK_DEFINITION}", (ROOT / "Arc.md").read_text(encoding="utf-8"))
        for path in (RECORD, MANIFEST, DECISION):
            self.assertTrue(path.is_file(), path)
        self.assertIn(TASK_DEFINITION, RECORD.read_text(encoding="utf-8"))

    def test_pretty_output_covers_every_ast_node_type(self):
        program, diagnostics = parse_program(SOURCE_TEXT)
        self.assertFalse(diagnostics.has_errors, [item.to_dict() for item in diagnostics.items])
        data = ast_to_data(program)
        encoded = json.dumps(data, indent=2, sort_keys=True)
        self.assertEqual(serialized_node_names(json.loads(encoded)), {node.__name__ for node in AST_NODE_TYPES})
        self.assertIn("\n  \"declarations\": [", encoded)

    def test_pretty_output_omits_source_spans_recursively(self):
        program, diagnostics = parse_program(SOURCE_TEXT)
        self.assertFalse(diagnostics.has_errors)
        self.assertFalse(contains_span_key(ast_to_data(program)))

    def test_if_branch_tuples_are_rendered_as_nested_json_arrays(self):
        program, diagnostics = parse_program("public int main() { if (true) { return 1; } else { return 0; }; };\n")
        self.assertFalse(diagnostics.has_errors, [item.to_dict() for item in diagnostics.items])
        conditional = ast_to_data(program)["declarations"][0]["body"]["statements"][0]
        self.assertIsInstance(conditional["branches"], list)
        self.assertIsInstance(conditional["branches"][0], list)
        self.assertEqual(conditional["branches"][0][1]["node"], "Block")

    def test_rendering_does_not_mutate_or_invalidate_the_ast(self):
        program, diagnostics = parse_program(SOURCE_TEXT)
        self.assertFalse(diagnostics.has_errors)
        before = ast_to_data(program)
        validate_ast(program)
        ast_to_data(program)
        validate_ast(program)
        self.assertEqual(ast_to_data(program), before)

    def test_ast_cli_emits_readable_deterministic_json_only(self):
        with tempfile.TemporaryDirectory(prefix="arc-task117-") as temporary:
            source_path = Path(temporary) / "Debug.Arc"
            source_path.write_text(CLI_SOURCE_TEXT, encoding="utf-8")
            result = subprocess.run(
                [sys.executable, "-m", "compiler.stage0.arc0", "ast", str(source_path)],
                cwd=ROOT,
                text=True,
                capture_output=True,
                check=False,
            )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stderr, "")
        self.assertTrue(result.stdout.endswith("\n"))
        self.assertEqual(result.stdout, json.dumps(json.loads(result.stdout), indent=2, sort_keys=True) + "\n")
        self.assertFalse(contains_span_key(json.loads(result.stdout)))

    def test_cli_debug_output_is_independent_of_source_filename(self):
        with tempfile.TemporaryDirectory(prefix="arc-task117-") as temporary:
            outputs = []
            for filename in ("First.Arc", "Second.Arc"):
                source_path = Path(temporary) / filename
                source_path.write_text(CLI_SOURCE_TEXT, encoding="utf-8")
                result = subprocess.run(
                    [sys.executable, "-m", "compiler.stage0.arc0", "ast", str(source_path)],
                    cwd=ROOT,
                    text=True,
                    capture_output=True,
                    check=False,
                )
                self.assertEqual(result.returncode, 0, result.stderr)
                outputs.append(result.stdout)
        self.assertEqual(outputs[0], outputs[1])

    def test_workflow_and_reproduction_gate_run_the_focused_contract(self):
        workflow = (ROOT / ".github" / "workflows" / "arc-bootstrap.yml").read_text(encoding="utf-8")
        reproduction = (ROOT / "scripts" / "check_contributor_reproduction.py").read_text(encoding="utf-8")
        contributor_tests = (ROOT / "tests" / "test_task_30_contributor_reproduction.py").read_text(encoding="utf-8")
        audit_generator = (ROOT / "scripts" / "generate_task_audit.py").read_text(encoding="utf-8")
        self.assertIn("tests.test_task_117_ast_debug_output", workflow)
        self.assertIn("tests.test_task_117_ast_debug_output", reproduction)
        self.assertIn("tests.test_task_117_ast_debug_output", contributor_tests)
        self.assertIn("docs/task-117-ast-debug-output.md", reproduction)
        self.assertIn("docs/task-117-ast-debug-output.json", reproduction)
        self.assertIn("verify_task_117_focused_tests()", audit_generator)
        self.assertIn("task_117_record_is_verified()", audit_generator)

    def test_task_status_agrees_across_manifest_audit_and_board(self):
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        audit = json.loads((ROOT / "docs" / "task-audit-1-770.json").read_text(encoding="utf-8"))
        audit_task = next(item for item in audit["records"] if item["task"] == 117)
        board = json.loads((ROOT / "docs" / "project-board.json").read_text(encoding="utf-8"))
        board_task = next(item for phase in board["phases"] for item in phase["tasks"] if item["id"] == 117)
        self.assertEqual(manifest["definition"], TASK_DEFINITION)
        if os.environ.get("ARC_AUDIT_GENERATION") != "1":
            self.assertEqual(manifest["status"], audit_task["status"])
            self.assertEqual(manifest["status"], board_task["status"])
            self.assertIn(manifest["status"], {"implemented_not_verified", "verified"})


if __name__ == "__main__":
    unittest.main()
