# SPDX-License-Identifier: Apache-2.0

"""Focused contract for Global Task 103 AST spans and ownership."""

from __future__ import annotations

from dataclasses import fields
from pathlib import Path
import unittest

from compiler.stage0.arc0.ast import AST_NODE_TYPES, Binary, Name, Program, Unary, ast_children, ast_to_data, validate_ast
from compiler.stage0.arc0.diagnostics import DiagnosticBag
from compiler.stage0.arc0.lexer import Lexer
from compiler.stage0.arc0.parser import Parser
from compiler.stage0.arc0.source import SourceFile, make_span


ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / "docs" / "task-103-ast-spans-and-ownership.md"
MANIFEST = ROOT / "docs" / "task-103-ast-spans-and-ownership.json"
DECISION = ROOT / "decisions" / "0045-task-103-ast-spans-and-ownership.md"
TASK_DEFINITION = "Define AST source-span storage and parent/child ownership rules."


def parse_program(text: str):
    diagnostics = DiagnosticBag()
    source = SourceFile("Task103.Arc", text)
    program = Parser(Lexer(source, diagnostics).tokenize(), diagnostics).parse()
    return source, program, diagnostics


class Task103AstSpanOwnershipTests(unittest.TestCase):
    def test_authoritative_definition_and_evidence_records_exist(self):
        self.assertIn(f"103. {TASK_DEFINITION}", (ROOT / "Arc.md").read_text(encoding="utf-8"))
        self.assertTrue(RECORD.is_file())
        self.assertTrue(MANIFEST.is_file())
        self.assertTrue(DECISION.is_file())
        record = RECORD.read_text(encoding="utf-8").lower()
        self.assertIn(TASK_DEFINITION.lower(), record)
        for term in ("source span", "parent", "child", "ownership", "same source", "contain"):
            with self.subTest(term=term):
                self.assertIn(term, record)

    def test_every_ast_node_declares_a_source_span_storage_field(self):
        for node_type in AST_NODE_TYPES:
            with self.subTest(node=node_type.__name__):
                self.assertIn("span", {item.name for item in fields(node_type)})

    def test_ast_children_exposes_owned_nodes_without_parent_pointers(self):
        _, program, diagnostics = parse_program("public int main() { return 0; };\n")
        self.assertFalse(diagnostics.has_errors)
        children = ast_children(program)
        self.assertEqual([type(child).__name__ for child in children], ["FunctionDecl"])
        self.assertEqual([type(child).__name__ for child in ast_children(children[0])], ["TypeRef", "Block"])

    def test_parser_assigns_source_spans_and_owns_the_complete_ast_tree(self):
        text = """int global = 1;
public int main(int input) {
    var value: int = input + global;
    if (true) { value = value + 1; } else { value = value; };
    return value;
};"""
        source, program, diagnostics = parse_program(text)
        self.assertFalse(diagnostics.has_errors, [item.to_dict() for item in diagnostics.items])
        validate_ast(program)
        self.assertIsNotNone(program.span)
        self.assertIs(program.span.source, source)
        self.assertEqual(program.span.start, 0)
        self.assertEqual(program.span.end, len(text))
        self.assertEqual(ast_to_data(program)["node"], "Program")
        self.assertNotIn("span", ast_to_data(program))

    def test_foreign_source_child_is_not_owned_by_a_parent(self):
        parent_source = SourceFile("parent.Arc", "abc")
        child_source = SourceFile("child.Arc", "abc")
        parent_span = make_span(parent_source, 0, 3)
        child_span = make_span(child_source, 0, 1)
        tree = Unary("-", Name("x", child_span), parent_span)
        with self.assertRaisesRegex(ValueError, "same source"):
            validate_ast(tree)

    def test_shared_or_out_of_range_children_fail_the_ownership_contract(self):
        source = SourceFile("ownership.Arc", "abcdef")
        parent_span = make_span(source, 0, 3)
        shared = Name("x", make_span(source, 0, 1))
        with self.assertRaisesRegex(ValueError, "more than one parent"):
            validate_ast(Binary("+", shared, shared, parent_span))

        outside = Name("y", make_span(source, 4, 5))
        with self.assertRaisesRegex(ValueError, "contained"):
            validate_ast(Unary("-", outside, parent_span))

    def test_missing_child_span_is_rejected_instead_of_becoming_synthetic_metadata(self):
        source = SourceFile("missing.Arc", "x")
        parent_span = make_span(source, 0, 1)
        with self.assertRaisesRegex(ValueError, "missing source span"):
            validate_ast(Program([Name("x")], parent_span))


if __name__ == "__main__":
    unittest.main()
