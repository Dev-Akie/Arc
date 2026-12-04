# SPDX-License-Identifier: Apache-2.0

"""Focused verification for Global Task 61's complete Arc 0.1 grammar."""

from __future__ import annotations

import re
import json
import unittest
from pathlib import Path

from compiler.stage0.arc0.diagnostics import DiagnosticBag
from compiler.stage0.arc0.lexer import Lexer
from compiler.stage0.arc0.operator_policy import ARC_01_SELECTED_OPERATORS
from compiler.stage0.arc0.parser import Parser, TYPE_NAMES
from compiler.stage0.arc0.pipeline import compile_source
from compiler.stage0.arc0.source import SourceFile


ROOT = Path(__file__).resolve().parents[1]
GRAMMAR = ROOT / "spec" / "Arc.ebnf"
RECORD = ROOT / "docs" / "task-061-grammar.md"
EDITION_MANIFEST = ROOT / "spec" / "arc-0.1-edition.json"


def parse_only(source_text: str):
    diagnostics = DiagnosticBag()
    source = SourceFile("Task061RepeatEach.Arc", source_text)
    tokens = Lexer(source, diagnostics).tokenize()
    program = Parser(tokens, diagnostics).parse()
    return program, diagnostics


def grammar_without_comments(text: str) -> str:
    return re.sub(r"\(\*.*?\*\)", "", text, flags=re.DOTALL)


class Task61GrammarTests(unittest.TestCase):
    def test_authoritative_definition_and_record_scope_are_present(self):
        self.assertTrue(GRAMMAR.is_file())
        self.assertTrue(RECORD.is_file())
        definition = "write `spec/arc.ebnf` for the complete arc 0.1 grammar."
        record = " ".join(RECORD.read_text(encoding="utf-8").lower().split())
        self.assertIn(definition, record)
        for topic in (
            "compilationunit",
            "single source file",
            "bitwise and shift",
            "interpolation",
            "fixed-width suffixes",
            "comments",
            "temporary python stage 0",
            "separate reference evaluator",
        ):
            self.assertIn(topic, record)

    def test_grammar_has_unique_productions_for_every_arc_01_surface(self):
        text = GRAMMAR.read_text(encoding="utf-8")
        grammar = grammar_without_comments(text)
        productions = re.findall(r"(?m)^([A-Za-z][A-Za-z0-9_]*)\s*=", grammar)
        self.assertEqual(len(productions), len(set(productions)))
        required = {
            "CompilationUnit",
            "Declaration",
            "FunctionDeclaration",
            "VariableDeclaration",
            "Statement",
            "Block",
            "IfStatement",
            "SwitchStatement",
            "RepeatStatement",
            "WhileStatement",
            "DoWhileStatement",
            "Expression",
            "AssignmentExpression",
            "LogicalOrExpression",
            "LogicalAndExpression",
            "BitwiseOrExpression",
            "BitwiseXorExpression",
            "BitwiseAndExpression",
            "EqualityExpression",
            "RelationalExpression",
            "ShiftExpression",
            "AdditiveExpression",
            "MultiplicativeExpression",
            "UnaryExpression",
            "PostfixExpression",
            "PrimaryExpression",
            "Type",
            "IntegerLiteral",
            "FloatLiteral",
            "StringLiteral",
            "CharacterLiteral",
            "Interpolation",
            "Identifier",
            "LineComment",
            "DocumentationComment",
            "BlockComment",
        }
        self.assertTrue(required.issubset(productions), sorted(required - set(productions)))
        for operator in ARC_01_SELECTED_OPERATORS:
            self.assertIn(f'"{operator}"', grammar, operator)
        for type_name in TYPE_NAMES:
            self.assertIn(f'"{type_name}"', grammar, type_name)

    def test_grammar_excludes_later_module_and_advanced_declaration_forms(self):
        grammar = grammar_without_comments(GRAMMAR.read_text(encoding="utf-8"))
        for later_production in (
            "ImportDeclaration",
            "ExportDeclaration",
            "ClassDeclaration",
            "RecordDeclaration",
            "TraitDeclaration",
            "InterfaceDeclaration",
            "GenericParameter",
            "Lifetime",
            "Attribute",
            "AsyncFunctionDeclaration",
        ):
            self.assertNotRegex(grammar, rf"(?m)^{later_production}\s*=")

    def test_representative_programs_follow_the_grammar_and_existing_parser(self):
        sources = (
            "public int main() { var value: int = 2 + 3 * 4; return value; };\n",
            'public int main() { string text = "Arc {1 + 1}"; print(text); return [1, 2].length; };\n',
            """public int main() {
    int value = 0;
    if (true) { value = 1; };
    switch (value) { option 1 { value += 2; } default { value = 3; } };
    repeat i from 0 to 1 { value += i; };
    while (false) { break; };
    do { continue; } while (false);
    return value;
};
""",
        )
        for index, source in enumerate(sources):
            result = compile_source(source, f"Task061Example{index}.Arc")
            self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])

    def test_repeat_each_grammar_preserves_the_preceding_task_54_binding_policy(self):
        grammar = grammar_without_comments(GRAMMAR.read_text(encoding="utf-8"))
        normalized = " ".join(grammar.split())
        self.assertIn(
            'RepeatEachStatement = "repeat" "each" ( Identifier | "(" Identifier "," Identifier ")" ) "in" Expression Block ";" ;',
            normalized,
        )
        for source in (
            "public int main() { int[] values = [1]; repeat each item in values {}; return 0; };",
            "public int main() { int[] values = [1]; repeat each (index, item) in values {}; return 0; };",
        ):
            with self.subTest(source=source):
                _, diagnostics = parse_only(source)
                self.assertFalse(diagnostics.has_errors, [item.to_dict() for item in diagnostics.items])

    def test_repeat_each_extra_identifier_form_is_rejected_with_frozen_diagnostic(self):
        source = (
            "public int main() { int[] values = [1]; "
            "repeat each (index, item) value in values {}; return 0; };"
        )
        _, diagnostics = parse_only(source)
        self.assertIn("ARC239", {item.code for item in diagnostics.items})

    def test_repeat_each_conformance_fixtures_pass_or_report_the_expected_error(self):
        positive_path = ROOT / "tests" / "compile-pass" / "repeat_each_binding.Arc"
        positive = compile_source(positive_path.read_text(encoding="utf-8"), str(positive_path))
        self.assertTrue(positive.ok, [item.to_dict() for item in positive.diagnostics.items])

        negative_path = ROOT / "tests" / "compile-fail" / "repeat_each_extra_identifier.Arc"
        negative = compile_source(negative_path.read_text(encoding="utf-8"), str(negative_path))
        expected = json.loads(
            (ROOT / "tests" / "compile-fail" / "repeat_each_extra_identifier.json").read_text(
                encoding="utf-8"
            )
        )
        self.assertFalse(negative.ok)
        self.assertEqual(expected["diagnostic_code"], "ARC239")
        self.assertIn(expected["diagnostic_code"], {item.code for item in negative.diagnostics.items})

    def test_task_73_manifest_reviews_the_task_54_policy_alignment_decision(self):
        manifest = json.loads(EDITION_MANIFEST.read_text(encoding="utf-8"))
        self.assertIn("spec/control-flow-policy.md", manifest["authoritative_files"])
        self.assertIn(
            "decisions/0061-task-061-grammar-policy-alignment.md",
            manifest["authoritative_files"],
        )


if __name__ == "__main__":
    unittest.main()
