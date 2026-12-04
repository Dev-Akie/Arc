# SPDX-License-Identifier: Apache-2.0

"""Positive parse corpus mapped to the frozen Arc 0.1 EBNF productions."""

from __future__ import annotations

import json
import hashlib
import re
import unittest
from pathlib import Path

from compiler.stage0.arc0.diagnostics import DiagnosticBag
from compiler.stage0.arc0.lexer import Lexer
from compiler.stage0.arc0.parser import Parser
from compiler.stage0.arc0.source import SourceFile


ROOT = Path(__file__).resolve().parents[1]
GRAMMAR = ROOT / "spec" / "Arc.ebnf"
MANIFEST = ROOT / "docs" / "task-118-positive-grammar-tests.json"
TASK_RECORD = ROOT / "docs" / "task-118-positive-grammar-tests.md"
DECISION = ROOT / "decisions" / "0060-task-118-repeat-each-grammar-conflict.md"


def grammar_productions() -> set[str]:
    text = GRAMMAR.read_text(encoding="utf-8")
    text = re.sub(r"\(\*.*?\*\)", "", text, flags=re.DOTALL)
    return set(re.findall(r"(?m)^([A-Za-z][A-Za-z0-9_]*)\s*=", text))


def function(body: str, signature: str = "public int main()") -> str:
    return f"{signature} {{\n{body}\n}};\n"


def parse_source(text: str):
    diagnostics = DiagnosticBag()
    source = SourceFile("Task118Positive.Arc", text)
    tokens = Lexer(source, diagnostics).tokenize()
    program = Parser(tokens, diagnostics).parse()
    return program, diagnostics


# Each key names an EBNF production. Each value is one or more independent
# valid Arc 0.1 source examples that exercise that production.
POSITIVE_CASES: dict[str, tuple[str, ...]] = {
    "CompilationUnit": ("", "int value = 1;\n"),
    "Declaration": ("int global = 1;\n", function("return 0;")),
    "FunctionDeclaration": (
        function("return 0;"),
        function("", "private int helper()"),
    ),
    "ParameterList": (function("return left + right;", "public int add(int left, int right)"),),
    "Parameter": (function("return value;", "public int identity(int value)"),),
    "Visibility": (
        "public int a() {}; private int b() {}; protected int c() {}; internal int d() {};\n",
    ),
    "VariableDeclaration": (function("var inferred = 1; int explicit = 2;"),),
    "InferredVariableDeclaration": (
        function("var inferred = 1; const fixed: int = 2;"),
    ),
    "TypeFirstVariableDeclaration": (function("int value = 1;"),),
    "Statement": (function("value(); return;"),),
    "ExpressionStatement": (function("consume(1);"),),
    "ReturnStatement": (function("return; return 1;"),),
    "NestedBlockStatement": (function("{ var nested = 1; };"),),
    "BreakStatement": (function("while (true) { break; };"),),
    "ContinueStatement": (function("while (true) { continue; };"),),
    "Block": (function("{ var nested = 1; };"),),
    "IfStatement": (
        function("if (true) {} else if (false) {} else {};"),
    ),
    "SwitchStatement": (
        function("switch (value) { option 1, 2 if true {} default {} };"),
    ),
    "OptionClause": (
        function("switch (value) { option 1, 2 if true {} };"),
    ),
    "DefaultClause": (function("switch (value) { default {} };"),),
    "RepeatStatement": (function("repeat index from 0 to 2 {} ;"),),
    "RepeatRangeStatement": (
        function("repeat index from 0 to 2 step 1 {};"),
        function("repeat index from 2 to 0 {};"),
    ),
    "RepeatEachStatement": (
        function("int[] values = [1]; repeat each item in values {};"),
        function("int[] values = [1]; repeat each (index, item) in values {};"),
    ),
    "WhileStatement": (function("while (true) {};"),),
    "DoWhileStatement": (function("do {} while (false);"),),
    "Expression": (function("var result = (1 + 2) * 3;"),),
    "AssignmentExpression": (
        function("var value = 0; value = 1; value += 2;"),
    ),
    "AssignmentOperator": (
        function("var x = 1; x = 2; x += 1; x -= 1; x *= 2; x /= 2; x %= 2;"),
    ),
    "LogicalOrExpression": (function("var result = true || false;"),),
    "LogicalAndExpression": (function("var result = true && false;"),),
    "BitwiseOrExpression": (function("var result = 1 | 2;"),),
    "BitwiseXorExpression": (function("var result = 1 ^ 2;"),),
    "BitwiseAndExpression": (function("var result = 3 & 1;"),),
    "EqualityExpression": (function("var result = 1 == 1; var other = 1 != 2;"),),
    "RelationalExpression": (
        function("var a = 1 < 2; var b = 1 <= 2; var c = 2 > 1; var d = 2 >= 1;"),
    ),
    "ShiftExpression": (function("var left = 1 << 2; var right = 8 >> 1;"),),
    "AdditiveExpression": (function("var sum = 1 + 2; var difference = 3 - 1;"),),
    "MultiplicativeExpression": (
        function("var product = 2 * 3; var quotient = 6 / 2; var remainder = 7 % 3;"),
    ),
    "UnaryExpression": (function("var a = !false; var b = ~1; var c = +1; var d = -1;"),),
    "UnaryOperator": (function("var a = !false; var b = ~1; var c = +1; var d = -1;"),),
    "PostfixExpression": (function("var result = target.call(1)[0].field -> int;"),),
    "PostfixOperation": (function("var result = target.call(1)[0].field -> int;"),),
    "Call": (function("invoke(); invoke(1, 2);"),),
    "ArgumentList": (function("invoke(1, 2, 3);"),),
    "Index": (function("var value = values[0];"),),
    "Member": (function("var value = object.member;"),),
    "Conversion": (function("var value = source -> int;"),),
    "PrimaryExpression": (
        function("var a = 1; var b = name; var c = (1 + 2); var d = [1, 2];"),
    ),
    "BooleanLiteral": (function("var a = true; var b = false;"),),
    "ArrayLiteral": (function("var empty = []; var values = [1, 2, 3];"),),
    "Type": (function("int[] values = [];"),),
    "ArraySuffix": (function("int[] values = [];"),),
    "TypeName": (
        "".join(
            function("return 0;", f"public int accept_{name}({name} value)")
            for name in (
                "bool", "i8", "i16", "i32", "i64", "i128", "u8", "u16",
                "u32", "u64", "u128", "f32", "f64", "string", "int",
                "float", "char", "void",
            )
        ),
    ),
    "IntegerLiteral": (function("var value = 123u16;"),),
    "DecimalInteger": (function("var value = 1_234i32;"),),
    "BinaryInteger": (function("var value = 0b10_01u8;"),),
    "OctalInteger": (function("var value = 0o7_1u16;"),),
    "HexInteger": (function("var value = 0xA_Fu32;"),),
    "FloatLiteral": (function("var a = 1.25f32; var b = 2f64;"),),
    "DecimalFloat": (function("var a = 1.25; var b = .5; var c = 2.; var d = 3e2;"),),
    "Exponent": (function("var a = 1e2; var b = 1E-2; var c = 1e+2;"),),
    "IntegerSuffix": (
        function("var a = 1i8; var b = 1i16; var c = 1i32; var d = 1i64; var e = 1i128; var f = 1u8; var g = 1u16; var h = 1u32; var i = 1u64; var j = 1u128;"),
    ),
    "FloatSuffix": (function("var a = 1.0f32; var b = 1.0f64;"),),
    "StringLiteral": (function('var a = "text"; var b = r"raw";'),),
    "NormalStringLiteral": (function('var value = "plain text";'),),
    "RawStringLiteral": (function('var value = r"raw text";'),),
    "Interpolation": (function('var value = "answer {1 + 1}";'),),
    "CharacterLiteral": (function("var value = 'A';"),),
    "CharacterContent": (function(r"var a = 'A'; var b = '\n';"),),
    "Escape": (function(r'''var a = "\n"; var b = "\r"; var c = "\t"; var d = "\\"; var e = "\""; var f = "\u{41}";'''),),
    "CharacterEscape": (function(r"var a = '\n'; var b = '\r'; var c = '\t'; var d = '\\'; var e = '\''; var f = '\u{41}';"),),
    "StringCharacter": (function('var value = "abc";'),),
    "RawStringCharacter": (function('var value = r"raw text";'),),
    "Character": (function("var value = 'λ';"),),
    "Identifier": (function("var _name2 = 1;"),),
    "DecimalDigits": (function("var value = 12_345;"),),
    "BinaryDigits": (function("var value = 0b10_01;"),),
    "OctalDigits": (function("var value = 0o7_1;"),),
    "HexDigits": (function("var value = 0xA_F;"),),
    "binaryDigit": (function("var value = 0b1;"),),
    "octalDigit": (function("var value = 0o7;"),),
    "hexDigit": (function("var value = 0xF;"),),
    "digit": (function("var value = 7;"),),
    "letter": (function("var a = Alpha;"),),
    "Whitespace": (function("var\tvalue\n= 1;"),),
    "LineComment": (function("// trailing line comment\nvar value = 1;"),),
    "DocumentationComment": ("/// documented entry\npublic int main() { return 0; };\n",),
    "BlockComment": (function("/* block comment */ var value = 1;"),),
}


class Task118PositiveGrammarTests(unittest.TestCase):
    def test_matrix_accounts_for_every_grammar_production(self):
        productions = grammar_productions()
        self.assertEqual(len(productions), 88)
        self.assertEqual(set(POSITIVE_CASES), productions)
        self.assertTrue(all(POSITIVE_CASES.values()))
        self.assertEqual(sum(len(sources) for sources in POSITIVE_CASES.values()), 93)

    def test_every_production_accepts_its_positive_examples(self):
        for production, sources in POSITIVE_CASES.items():
            for index, text in enumerate(sources):
                with self.subTest(production=production, example=index):
                    _, diagnostics = parse_source(text)
                    self.assertFalse(
                        diagnostics.has_errors,
                        [item.to_dict() for item in diagnostics.items],
                    )

    def test_repeat_each_positive_forms_follow_the_resolved_task_54_policy(self):
        decision = DECISION.read_text(encoding="utf-8")
        self.assertIn("resolved_by_task_61_decision_0061", decision)
        self.assertEqual(len(POSITIVE_CASES["RepeatEachStatement"]), 2)
        for text in POSITIVE_CASES["RepeatEachStatement"]:
            _, diagnostics = parse_source(text)
            self.assertFalse(diagnostics.has_errors, [item.to_dict() for item in diagnostics.items])

    def test_manifest_and_generated_audit_match_complete_production_coverage(self):
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        record = TASK_RECORD.read_text(encoding="utf-8")
        record_status = re.search(r"(?m)^\*\*Current status:\*\* `([^`]+)`", record)
        self.assertIsNotNone(record_status)
        self.assertEqual(manifest["task"], 118)
        self.assertEqual(manifest["definition"], "Add positive parser tests for every grammar production.")
        self.assertEqual(manifest["status"], record_status.group(1))
        self.assertEqual(manifest["grammar_production_count"], 88)
        self.assertEqual(manifest["implementation"]["test_file"], "tests/test_task_118_positive_grammar.py")
        self.assertEqual(manifest["implementation"]["covered_production_count"], 88)
        self.assertEqual(set(manifest["implementation"]["covered_productions"]), grammar_productions())
        self.assertEqual(manifest["implementation"]["positive_example_count"], 93)
        self.assertEqual(manifest["implementation"]["pending_productions"], [])
        canonical_grammar = GRAMMAR.read_bytes().replace(b"\r\n", b"\n").replace(b"\r", b"\n")
        self.assertEqual(
            manifest["grammar_sha256"],
            hashlib.sha256(canonical_grammar).hexdigest(),
        )
        self.assertIn("88/88", manifest["verification"]["focused_tests"])


if __name__ == "__main__":
    unittest.main()
