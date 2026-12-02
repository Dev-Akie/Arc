# SPDX-License-Identifier: Apache-2.0

"""Focused contract for Global Task 102's AST node taxonomy."""

from __future__ import annotations

from dataclasses import fields, is_dataclass
from pathlib import Path
import unittest

from compiler.stage0.arc0 import ast as ast_module
from compiler.stage0.arc0.ast import ast_to_data
from compiler.stage0.arc0.diagnostics import DiagnosticBag
from compiler.stage0.arc0.lexer import Lexer
from compiler.stage0.arc0.parser import Parser
from compiler.stage0.arc0.source import SourceFile


ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / "docs" / "task-102-ast-node-types.md"
MANIFEST = ROOT / "docs" / "task-102-ast-node-types.json"
DECISION = ROOT / "decisions" / "0044-task-102-ast-node-types.md"
TASK_DEFINITION = "Define AST node types for compilation units, declarations, functions, types, blocks, statements, and expressions."


NODE_CATEGORIES = {
    "compilation_units": ("Program",),
    "declarations": ("VarDecl", "FunctionDecl"),
    "functions": ("FunctionDecl", "Parameter"),
    "types": ("TypeRef",),
    "blocks": ("Block",),
    "statements": (
        "VarDecl",
        "Block",
        "ExprStmt",
        "ReturnStmt",
        "IfStmt",
        "SwitchStmt",
        "RepeatRangeStmt",
        "RepeatEachStmt",
        "WhileStmt",
        "DoWhileStmt",
        "BreakStmt",
        "ContinueStmt",
    ),
    "expressions": (
        "Literal",
        "Name",
        "ArrayLiteral",
        "Unary",
        "Binary",
        "Assign",
        "Call",
        "Index",
        "Member",
        "Conversion",
    ),
}

SUPPORTING_NODES = ("SwitchOption",)


def parse_program(text: str) -> tuple[object, DiagnosticBag]:
    diagnostics = DiagnosticBag()
    source = SourceFile("Task102.Arc", text)
    tokens = Lexer(source, diagnostics).tokenize()
    program = Parser(tokens, diagnostics).parse()
    return program, diagnostics


def ast_node_names(value: object) -> set[str]:
    names: set[str] = set()
    if is_dataclass(value):
        names.add(type(value).__name__)
        for field in fields(value):
            if field.name == "span":
                continue
            names.update(ast_node_names(getattr(value, field.name)))
    elif isinstance(value, (list, tuple)):
        for child in value:
            names.update(ast_node_names(child))
    elif isinstance(value, dict):
        for child in value.values():
            names.update(ast_node_names(child))
    return names


class Task102AstNodeTypeTests(unittest.TestCase):
    def test_authoritative_definition_and_evidence_records_exist(self):
        self.assertIn(f"102. {TASK_DEFINITION}", (ROOT / "Arc.md").read_text(encoding="utf-8"))
        self.assertTrue(RECORD.is_file())
        self.assertTrue(MANIFEST.is_file())
        self.assertTrue(DECISION.is_file())
        record = RECORD.read_text(encoding="utf-8").lower()
        self.assertIn(TASK_DEFINITION.lower(), record)
        for category in NODE_CATEGORIES:
            self.assertIn(category.replace("_", " "), record)

    def test_ast_module_defines_every_authoritative_node_family(self):
        expected = {name for names in NODE_CATEGORIES.values() for name in names} | set(SUPPORTING_NODES)
        for name in sorted(expected):
            with self.subTest(name=name):
                node_type = getattr(ast_module, name, None)
                self.assertIsNotNone(node_type)
                self.assertTrue(is_dataclass(node_type))
                self.assertTrue(fields(node_type), name)

        self.assertIn("declarations", {field.name for field in fields(ast_module.Program)})
        self.assertIn("body", {field.name for field in fields(ast_module.FunctionDecl)})
        self.assertIn("statements", {field.name for field in fields(ast_module.Block)})
        self.assertEqual(ast_module.TypeRef("int", array=True).display(), "int[]")

    def test_representative_parser_output_reaches_each_ast_family(self):
        program, diagnostics = parse_program(
            """int global = 0;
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
        )
        self.assertFalse(diagnostics.has_errors, [item.to_dict() for item in diagnostics.items])
        found = ast_node_names(program)
        expected = {name for names in NODE_CATEGORIES.values() for name in names} | set(SUPPORTING_NODES)
        self.assertTrue(expected <= found, sorted(expected - found))

    def test_ast_data_preserves_node_kinds_at_the_compiler_boundary(self):
        program, diagnostics = parse_program("public int main() { return 0; };\n")
        self.assertFalse(diagnostics.has_errors)
        data = ast_to_data(program)
        self.assertEqual(data["node"], "Program")
        self.assertEqual(data["declarations"][0]["node"], "FunctionDecl")
        self.assertEqual(data["declarations"][0]["body"]["node"], "Block")
        self.assertEqual(data["declarations"][0]["body"]["statements"][0]["node"], "ReturnStmt")


if __name__ == "__main__":
    unittest.main()
