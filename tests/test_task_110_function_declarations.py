# SPDX-License-Identifier: Apache-2.0
"""Focused syntax and AST contract for Global Task 110."""

from __future__ import annotations

import json
from pathlib import Path
import unittest

from compiler.stage0.arc0.ast import FunctionDecl, ast_to_data, validate_ast
from compiler.stage0.arc0.diagnostics import DiagnosticBag
from compiler.stage0.arc0.lexer import Lexer
from compiler.stage0.arc0.parser import Parser
from compiler.stage0.arc0.source import SourceFile


ROOT = Path(__file__).resolve().parents[1]
TASK_DEFINITION = "Implement function declarations, parameters, and return annotations."


def parse_program(text: str):
    source = SourceFile("Task110Functions.Arc", text)
    diagnostics = DiagnosticBag()
    program = Parser(Lexer(source, diagnostics).tokenize(), diagnostics).parse()
    if diagnostics.has_errors:
        raise AssertionError(diagnostics.as_json())
    return source, program


def parse_errors(text: str) -> list[str]:
    source = SourceFile("Task110InvalidFunctions.Arc", text)
    diagnostics = DiagnosticBag()
    Parser(Lexer(source, diagnostics).tokenize(), diagnostics).parse()
    return [item.code for item in diagnostics.items]


class Task110FunctionDeclarationTests(unittest.TestCase):
    def test_authoritative_definition_and_normative_declaration_grammar(self):
        roadmap = (ROOT / "Arc.md").read_text(encoding="utf-8")
        grammar = " ".join((ROOT / "spec" / "Arc.ebnf").read_text(encoding="utf-8").split())
        self.assertIn(f"110. {TASK_DEFINITION}", roadmap)
        self.assertIn(
            'FunctionDeclaration = [ Visibility ] Type Identifier "(" [ ParameterList ] ")" Block ";" ;',
            grammar,
        )
        self.assertIn("ParameterList = Parameter { ", grammar)
        self.assertIn('Parameter = Type Identifier ;', grammar)
        self.assertIn('Visibility = "public" | "private" | "protected" | "internal" ;', grammar)

    def test_explicit_return_type_parameter_order_and_visibility_are_preserved(self):
        _, program = parse_program(
            "public int add(int left, string label, int[] values) {};"
            "private void announce(string message) {};"
            "protected float ratio() {};"
            "internal char letter() {};"
            "bool enabled() {};"
        )
        self.assertTrue(all(isinstance(declaration, FunctionDecl) for declaration in program.declarations))
        add, announce, ratio, letter, enabled = program.declarations
        self.assertEqual(add.name, "add")
        self.assertEqual(add.return_type.display(), "int")
        self.assertEqual(
            [(parameter.name, parameter.type_ref.display()) for parameter in add.parameters],
            [("left", "int"), ("label", "string"), ("values", "int[]")],
        )
        self.assertEqual(
            [declaration.visibility for declaration in (add, announce, ratio, letter, enabled)],
            ["public", "private", "protected", "internal", "internal"],
        )
        self.assertEqual(announce.return_type.display(), "void")
        self.assertEqual(ratio.return_type.display(), "float")
        self.assertEqual(letter.return_type.display(), "char")
        self.assertEqual(enabled.parameters, [])

    def test_function_source_span_includes_visibility_and_final_semicolon(self):
        text = "public int main() {};"
        source, program = parse_program(text)
        declaration = program.declarations[0]
        self.assertIs(declaration.span.source, source)
        self.assertEqual((declaration.span.start, declaration.span.end), (0, len(text)))
        validate_ast(program)
        self.assertEqual(ast_to_data(program)["declarations"][0]["node"], "FunctionDecl")

    def test_builtin_return_and_parameter_type_annotations_follow_the_grammar(self):
        type_names = (
            "bool", "i8", "i16", "i32", "i64", "i128", "u8", "u16", "u32",
            "u64", "u128", "f32", "f64", "string", "int", "float", "char", "void",
        )
        source = "".join(f"{type_name} f_{type_name}({type_name} value) {{}};" for type_name in type_names)
        _, program = parse_program(source)
        self.assertEqual(len(program.declarations), len(type_names))
        for type_name, declaration in zip(type_names, program.declarations):
            with self.subTest(type_name=type_name):
                self.assertEqual(declaration.return_type.name, type_name)
                self.assertEqual(declaration.parameters[0].type_ref.name, type_name)

    def test_array_type_annotations_cover_the_complete_type_and_serialize(self):
        text = "public int[] copy(string[] values) {};"
        source, program = parse_program(text)
        declaration = program.declarations[0]
        self.assertTrue(declaration.return_type.array)
        self.assertEqual(source.text[
            declaration.return_type.span.start:declaration.return_type.span.end
        ], "int[]")
        parameter = declaration.parameters[0]
        self.assertTrue(parameter.type_ref.array)
        self.assertEqual(source.text[
            parameter.type_ref.span.start:parameter.type_ref.span.end
        ], "string[]")
        self.assertEqual(source.text[parameter.span.start:parameter.span.end], "string[] values")
        data = ast_to_data(declaration)
        self.assertEqual(data["node"], "FunctionDecl")
        self.assertEqual(data["return_type"], {"node": "TypeRef", "name": "int", "array": True})
        self.assertEqual(data["parameters"][0]["name"], "values")
        validate_ast(program)

    def test_malformed_function_headers_and_terminators_report_syntax_diagnostics(self):
        cases = (
            ("int () {};", "ARC202"),
            ("f() {};", "ARC202"),
            ("int f(, int value) {};", "ARC252"),
            ("int f(int) {};", "ARC206"),
            ("int f(int value,) {};", "ARC252"),
            ("int f(int value {};", "ARC207"),
            ("int f();", "ARC221"),
            ("int f() {", "ARC222"),
            ("int f() {}", "ARC208"),
            ("function int f() {};", "ARC200"),
        )
        for source, expected_code in cases:
            with self.subTest(source=source):
                self.assertIn(expected_code, parse_errors(source))

    def test_task_record_manifest_and_decision_preserve_exact_scope(self):
        record_path = ROOT / "docs" / "task-110-function-declarations.md"
        manifest_path = ROOT / "docs" / "task-110-function-declarations.json"
        decision_path = ROOT / "decisions" / "0052-task-110-function-declarations.md"
        self.assertTrue(record_path.is_file())
        self.assertTrue(manifest_path.is_file())
        self.assertTrue(decision_path.is_file())
        record = record_path.read_text(encoding="utf-8")
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        self.assertIn(TASK_DEFINITION, record)
        self.assertIn("spec/Arc.ebnf", record)
        self.assertIn("Task 55", record)
        self.assertEqual(manifest["task"], 110)
        self.assertEqual(manifest["definition"], TASK_DEFINITION)
        self.assertIn(manifest["status"], {"implemented_not_verified", "verified"})
        self.assertEqual(manifest["tests"]["file"], "tests/test_task_110_function_declarations.py")
        self.assertTrue({
            "all built-in return and parameter types",
            "all visibility forms and default internal visibility",
            "ordered and empty parameter lists",
            "complete function and array-type source spans",
            "malformed headers, delimiters, body, and semicolon diagnostics",
        } <= set(manifest["tests"]["coverage"]))
        self.assertIn(f"Status: `{manifest['status']}`", record)
        if manifest["status"] == "verified":
            verification = manifest["verification"]
            for gate_key, commit_key in (
                ("public_clone_gate", "implementation_commit"),
                ("evidence_sync_clone_gate", "evidence_sync_commit"),
            ):
                gate = verification[gate_key]
                self.assertIn(verification[commit_key], gate)
                self.assertIn("remote_git_clone", gate)
                self.assertIn("clean_git_clone=true", gate)
                self.assertIn("all_checks_passed=true", gate)
                self.assertIn("clean_tree_after_checks=true", gate)
        self.assertIn(TASK_DEFINITION, decision_path.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
