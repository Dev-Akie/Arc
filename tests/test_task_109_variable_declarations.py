# SPDX-License-Identifier: Apache-2.0
"""Focused syntax and AST contract for Global Task 109."""

from __future__ import annotations

import json
import os
from pathlib import Path
import unittest

from compiler.stage0.arc0.ast import ArrayLiteral, Binary, Call, Literal, VarDecl, ast_to_data, validate_ast
from compiler.stage0.arc0.diagnostics import DiagnosticBag
from compiler.stage0.arc0.lexer import Lexer
from compiler.stage0.arc0.parser import Parser
from compiler.stage0.arc0.source import SourceFile


ROOT = Path(__file__).resolve().parents[1]
TASK_DEFINITION = "Implement variable and constant declarations."


def parse_program(text: str):
    source = SourceFile("Task109Declarations.Arc", text)
    diagnostics = DiagnosticBag()
    program = Parser(Lexer(source, diagnostics).tokenize(), diagnostics).parse()
    if diagnostics.has_errors:
        raise AssertionError(diagnostics.as_json())
    return source, program


def parse_errors(text: str, *, local: bool = False) -> list[str]:
    source_text = f"public int main() {{ {text} return 0; }};" if local else text
    source = SourceFile("Task109Invalid.Arc", source_text)
    diagnostics = DiagnosticBag()
    Parser(Lexer(source, diagnostics).tokenize(), diagnostics).parse()
    return [item.code for item in diagnostics.items]


class Task109VariableDeclarationTests(unittest.TestCase):
    def test_authoritative_definition_grammar_and_task_records_are_exact(self):
        roadmap = (ROOT / "Arc.md").read_text(encoding="utf-8")
        grammar = (ROOT / "spec" / "Arc.ebnf").read_text(encoding="utf-8")
        self.assertIn(f"109. {TASK_DEFINITION}", roadmap)
        self.assertIn(
            '( "var" | "const" ) Identifier [ ":" Type ]',
            " ".join(grammar.split()),
        )
        self.assertIn('Type Identifier "=" Expression ";"', " ".join(grammar.split()))

        record_path = ROOT / "docs" / "task-109-variable-declarations.md"
        manifest_path = ROOT / "docs" / "task-109-variable-declarations.json"
        decision_path = ROOT / "decisions" / "0051-task-109-variable-declarations.md"
        self.assertTrue(record_path.is_file())
        self.assertTrue(manifest_path.is_file())
        self.assertTrue(decision_path.is_file())
        record = record_path.read_text(encoding="utf-8")
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        self.assertIn(TASK_DEFINITION, record)
        self.assertIn("Task 41", record)
        self.assertEqual(manifest["schema"], "arc-task-109-variable-declarations-v1")
        self.assertEqual(manifest["task"], 109)
        self.assertEqual(manifest["definition"], TASK_DEFINITION)
        self.assertIn(manifest["status"], {"implemented_not_verified", "verified"})
        self.assertEqual(manifest["tests"]["focused_tests"], 7)
        if manifest["status"] == "verified":
            verification = manifest["verification"]
            self.assertIn("150/150 passed", verification["public_clone_gate"])
            self.assertIn(verification["implementation_evidence_commit"], verification["public_clone_gate"])
            self.assertIn("150/150 passed", verification["evidence_sync_clone_gate"])
            self.assertIn(verification["evidence_sync_commit"], verification["evidence_sync_clone_gate"])
            if verification.get("verified_state_clone_gate") not in {None, "pending"}:
                verified_gate = verification["verified_state_clone_gate"]
                self.assertIn(verification["verified_state_commit"], verified_gate)
                self.assertIn("remote_git_clone", verified_gate)
                self.assertIn("clean_git_clone=true", verified_gate)
                self.assertIn("all_checks_passed=true", verified_gate)
                self.assertIn("clean_tree_after_checks=true", verified_gate)
            if os.environ.get("ARC_AUDIT_GENERATION") != "1":
                board = json.loads((ROOT / "docs" / "project-board.json").read_text(encoding="utf-8"))
                board_tasks = {
                    task["id"]: task
                    for phase in board["phases"]
                    for task in phase["tasks"]
                }
                task110 = json.loads((ROOT / "docs" / "task-110-function-declarations.json").read_text(encoding="utf-8"))
                self.assertEqual(board_tasks[109]["status"], "verified")
                self.assertEqual(board_tasks[110]["status"], task110["status"])
        self.assertIn("Task 41", decision_path.read_text(encoding="utf-8"))

    def test_all_keyword_led_forms_preserve_mutability_annotation_and_initializer(self):
        _, program = parse_program(
            "var inferred = 1; var typed: int = 2; "
            "const fixed = 3; const fixedTyped: int = 4;"
        )
        inferred, typed, fixed, fixed_typed = program.declarations
        self.assertTrue(all(isinstance(item, VarDecl) for item in program.declarations))
        self.assertEqual([item.name for item in program.declarations], ["inferred", "typed", "fixed", "fixedTyped"])
        self.assertEqual([item.is_const for item in program.declarations], [False, False, True, True])
        self.assertIsNone(inferred.type_ref)
        self.assertEqual(typed.type_ref.name, "int")
        self.assertIsNone(fixed.type_ref)
        self.assertEqual(fixed_typed.type_ref.name, "int")
        self.assertEqual([item.initializer.value for item in program.declarations], [1, 2, 3, 4])

    def test_type_first_global_declaration_is_an_initialized_mutable_binding(self):
        _, program = parse_program("int total = 5;")
        declaration = program.declarations[0]
        self.assertIsInstance(declaration, VarDecl)
        self.assertEqual(declaration.name, "total")
        self.assertFalse(declaration.is_const)
        self.assertEqual(declaration.type_ref.name, "int")
        self.assertEqual(declaration.initializer.value, 5)

    def test_keyword_and_type_first_forms_parse_in_local_statement_lists(self):
        _, program = parse_program(
            "public int main() { var mutable = 1; const fixed: int = 2; "
            "int typed = 3; return mutable + fixed + typed; };"
        )
        function = program.declarations[0]
        mutable, fixed, typed, _ = function.body.statements
        self.assertEqual([mutable.name, fixed.name, typed.name], ["mutable", "fixed", "typed"])
        self.assertEqual([mutable.is_const, fixed.is_const, typed.is_const], [False, True, False])
        self.assertIsNone(mutable.type_ref)
        self.assertEqual(fixed.type_ref.name, "int")
        self.assertEqual(typed.type_ref.name, "int")

    def test_initializers_accept_full_expressions_and_array_annotations(self):
        _, program = parse_program(
            "var result = calculate(1, 2 + 3); var values: int[] = [4, 5];"
        )
        call_decl, array_decl = program.declarations
        self.assertIsInstance(call_decl.initializer, Call)
        self.assertEqual(len(call_decl.initializer.arguments), 2)
        self.assertIsInstance(call_decl.initializer.arguments[1], Binary)
        self.assertTrue(array_decl.type_ref.array)
        self.assertIsInstance(array_decl.initializer, ArrayLiteral)
        self.assertEqual([item.value for item in array_decl.initializer.items], [4, 5])

    def test_declaration_spans_ownership_and_ast_serialization_are_preserved(self):
        source, program = parse_program("const answer: int = 20 + 22;")
        declaration = program.declarations[0]
        self.assertEqual(declaration.span.lexeme, "const answer: int = 20 + 22;")
        self.assertIs(declaration.span.source, source)
        validate_ast(program)
        encoded = json.dumps(ast_to_data(declaration), sort_keys=True)
        node = json.loads(encoded)
        self.assertEqual(node["node"], "VarDecl")
        self.assertEqual(node["name"], "answer")
        self.assertTrue(node["is_const"])
        self.assertEqual(node["initializer"]["node"], "Binary")

    def test_missing_names_types_initializers_and_semicolons_report_parser_errors(self):
        cases = (
            ("var = 1;", False, "ARC209"),
            ("var value: = 1;", False, "ARC252"),
            ("var value;", False, "ARC210"),
            ("const value", False, "ARC210"),
            ("var value = 1", False, "ARC211"),
            ("int value;", False, "ARC204"),
            ("int value = 1", False, "ARC205"),
            ("int value;", True, "ARC214"),
            ("int value = 1", True, "ARC215"),
        )
        for source_text, local, diagnostic in cases:
            with self.subTest(source=source_text, local=local, diagnostic=diagnostic):
                self.assertIn(diagnostic, parse_errors(source_text, local=local))


if __name__ == "__main__":
    unittest.main()
