# SPDX-License-Identifier: Apache-2.0

"""Focused parser and AST contract for Global Task 111."""

from __future__ import annotations

import json
from pathlib import Path
import unittest

from compiler.stage0.arc0.ast import Block, BreakStmt, ContinueStmt, ExprStmt, ReturnStmt, VarDecl
from compiler.stage0.arc0.diagnostics import DiagnosticBag
from compiler.stage0.arc0.formatter import format_source
from compiler.stage0.arc0.ir import IRVerifier
from compiler.stage0.arc0.lexer import Lexer
from compiler.stage0.arc0.lowering import lower_program
from compiler.stage0.arc0.parser import Parser
from compiler.stage0.arc0.pipeline import compile_source, run_source
from compiler.stage0.arc0.source import SourceFile


ROOT = Path(__file__).resolve().parents[1]
TASK_DEFINITION = "Implement blocks and expression/statement termination rules."


def parse_program(text: str):
    source = SourceFile("Task111Blocks.Arc", text)
    diagnostics = DiagnosticBag()
    tokens = Lexer(source, diagnostics).tokenize()
    program = Parser(tokens, diagnostics).parse()
    if diagnostics.has_errors:
        raise AssertionError(diagnostics.as_json())
    return source, program


class Task111BlocksAndTerminatorsTests(unittest.TestCase):
    def test_authoritative_definition_and_frozen_grammar_are_preserved(self):
        roadmap = (ROOT / "Arc.md").read_text(encoding="utf-8")
        grammar = " ".join((ROOT / "spec" / "Arc.ebnf").read_text(encoding="utf-8").split())
        policy = " ".join((ROOT / "spec" / "block-policy.md").read_text(encoding="utf-8").split()).lower()
        self.assertIn(f"111. {TASK_DEFINITION}", roadmap)
        self.assertIn('ExpressionStatement = Expression ";" ;', grammar)
        self.assertIn('ReturnStatement = "return" [ Expression ] ";" ;', grammar)
        self.assertIn('NestedBlockStatement = Block ";" ;', grammar)
        self.assertIn("a standalone nested block without its completed-block semicolon reports `arc261`", policy)

    def test_task_record_and_decision_capture_scope_and_boundaries(self):
        record = ROOT / "docs" / "task-111-blocks-and-terminators.md"
        decision = ROOT / "decisions" / "0053-task-111-blocks-and-terminators.md"
        self.assertTrue(record.is_file())
        self.assertTrue(decision.is_file())
        for path in (record, decision):
            text = " ".join(path.read_text(encoding="utf-8").split()).lower()
            self.assertIn(TASK_DEFINITION.lower(), text)
            self.assertIn("completed-block semicolon", text)
            self.assertIn("temporary stage 0 bootstrap", text)
            self.assertIn("reference evaluator remains separate", text)
            self.assertIn("self-hosting", text)

        manifest = json.loads((ROOT / "docs" / "task-111-blocks-and-terminators.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["task"], 111)
        self.assertEqual(manifest["definition"], TASK_DEFINITION)
        self.assertIn(manifest["status"], {"implemented_not_verified", "verified"})
        self.assertIn(f"Status: `{manifest['status']}`", record.read_text(encoding="utf-8"))
        verification = manifest["verification"]
        report_path = ROOT / verification.get("public_clone_report", "")
        if report_path.is_file():
            report = json.loads(report_path.read_text(encoding="utf-8"))
            self.assertEqual(report["schema"], "arc-contributor-reproduction-report-v1")
            self.assertEqual(report["revision"], verification["implementation_commit"])
            self.assertEqual(report["clone_mode"], "remote_git_clone")
            self.assertTrue(report["clean_git_clone"])
            self.assertTrue(report["all_checks_passed"])
            self.assertTrue(report["clean_tree_after_checks"])
            self.assertEqual(report["hidden_local_files"], [])
            named_checks = {item["name"]: item for item in report["checks"]}
            self.assertTrue(named_checks["block and statement terminator contract"]["passed"])
            self.assertTrue(named_checks["complete test suite"]["passed"])

    def test_generated_audit_and_board_preserve_the_global_task(self):
        manifest = json.loads((ROOT / "docs" / "task-111-blocks-and-terminators.json").read_text(encoding="utf-8"))
        audit = json.loads((ROOT / "docs" / "task-audit-1-770.json").read_text(encoding="utf-8"))
        audit_record = next(row for row in audit["records"] if row["task"] == 111)
        self.assertEqual(audit_record["definition"], TASK_DEFINITION)
        self.assertIn(audit_record["status"], {"implemented_not_verified", "verified"})
        board = json.loads((ROOT / "docs" / "project-board.json").read_text(encoding="utf-8"))
        board_task = next(
            task
            for phase in board["phases"]
            for task in phase["tasks"]
            if task["id"] == 111
        )
        self.assertEqual(board_task["definition"], TASK_DEFINITION)
        self.assertEqual(board_task["status"], audit_record["status"])
        self.assertIn(board_task["status"], {"implemented_not_verified", "verified"})
        self.assertIn(manifest["status"], {"implemented_not_verified", "verified"})

    def test_generator_requires_verified_manifest_and_public_clone_gate(self):
        from scripts.generate_task_audit import task_111_record_is_verified

        manifest = json.loads((ROOT / "docs" / "task-111-blocks-and-terminators.json").read_text(encoding="utf-8"))
        if manifest["status"] == "verified":
            self.assertTrue(task_111_record_is_verified())
        else:
            self.assertFalse(task_111_record_is_verified())

    def test_task_contract_is_registered_in_ci_and_clean_clone_gate(self):
        gate = (ROOT / "scripts" / "check_contributor_reproduction.py").read_text(encoding="utf-8")
        gate_test = (ROOT / "tests" / "test_task_30_contributor_reproduction.py").read_text(encoding="utf-8")
        workflow = (ROOT / ".github" / "workflows" / "arc-bootstrap.yml").read_text(encoding="utf-8")
        for text in (gate, gate_test, workflow):
            self.assertIn("tests.test_task_111_blocks_and_terminators", text)

    def test_statement_nodes_cover_their_required_terminators(self):
        _, program = parse_program(
            "public int main() { var value = 1; value = value + 1; return value; };"
        )
        function = program.declarations[0]
        declaration, expression, returned = function.body.statements
        self.assertIsInstance(declaration, VarDecl)
        self.assertIsInstance(expression, ExprStmt)
        self.assertIsInstance(returned, ReturnStmt)
        self.assertEqual(declaration.span.lexeme, "var value = 1;")
        self.assertEqual(expression.span.lexeme, "value = value + 1;")
        self.assertEqual(returned.span.lexeme, "return value;")

    def test_nested_block_statement_span_includes_completed_block_semicolon(self):
        _, program = parse_program("public int main() { { return 1; }; return 2; };")
        nested = program.declarations[0].body.statements[0]
        self.assertIsInstance(nested, Block)
        self.assertEqual(nested.span.lexeme, "{ return 1; };")

    def test_missing_expression_and_nested_block_terminators_are_rejected(self):
        cases = (
            ("var value = 1", "ARC211"),
            ("1", "ARC220"),
            ("return 1", "ARC216"),
            ("{ return 0; }", "ARC261"),
            ("break", "ARC217"),
            ("continue", "ARC218"),
        )
        for statement, expected_code in cases:
            with self.subTest(statement=statement):
                result = compile_source(f"public int main() {{ {statement} }};")
                self.assertFalse(result.ok)
                self.assertIn(expected_code, {item.code for item in result.diagnostics.items})

    def test_break_and_continue_nodes_include_their_semicolon(self):
        _, program = parse_program("public int main() { break; continue; return 0; };")
        break_statement, continue_statement, _ = program.declarations[0].body.statements
        self.assertIsInstance(break_statement, BreakStmt)
        self.assertIsInstance(continue_statement, ContinueStmt)
        self.assertEqual(break_statement.span.lexeme, "break;")
        self.assertEqual(continue_statement.span.lexeme, "continue;")

    def test_nested_blocks_round_trip_execute_and_lower_to_verified_ir(self):
        source = "public int main() { var total = 1; { var inner = 2; total += inner; }; return total; };"
        formatted, diagnostics = format_source(source, "Task111Format.Arc")
        self.assertIsNotNone(formatted, [item.message for item in diagnostics.items])
        reparsed, reparsed_diagnostics = format_source(formatted, "Task111Format.Arc")
        self.assertIsNotNone(reparsed, [item.message for item in reparsed_diagnostics.items])
        self.assertEqual(formatted, reparsed)

        result, execution, failure = run_source(source, "Task111Run.Arc")
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.exit_code, 3)

        compiled = compile_source(source, "Task111IR.Arc")
        self.assertTrue(compiled.ok, [item.message for item in compiled.diagnostics.items])
        IRVerifier.assert_valid(lower_program(compiled.program))


if __name__ == "__main__":
    unittest.main()
