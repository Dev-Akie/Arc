# SPDX-License-Identifier: Apache-2.0
"""Focused parser contract for Global Task 114 loop syntax."""

from __future__ import annotations

import json
import os
from pathlib import Path
import unittest

from compiler.stage0.arc0.ast import (
    Binary,
    DoWhileStmt,
    RepeatEachStmt,
    RepeatRangeStmt,
    WhileStmt,
    ast_to_data,
)
from compiler.stage0.arc0.diagnostics import DiagnosticBag
from compiler.stage0.arc0.lexer import Lexer
from compiler.stage0.arc0.parser import Parser
from compiler.stage0.arc0.source import SourceFile


ROOT = Path(__file__).resolve().parents[1]
TASK_DEFINITION = "Implement `repeat` counting, `repeat each`, `while`, and `do while` parsing."


def parse_program(text: str):
    source = SourceFile("Task114.Arc", text)
    diagnostics = DiagnosticBag()
    program = Parser(Lexer(source, diagnostics).tokenize(), diagnostics).parse()
    return source, program, diagnostics


def main_statements(source: str):
    source_file, program, diagnostics = parse_program(source)
    if diagnostics.has_errors:
        return source_file, None, diagnostics
    function = next(item for item in program.declarations if getattr(item, "name", None) == "main")
    return source_file, function.body.statements, diagnostics


class Task114LoopParsingTests(unittest.TestCase):
    def test_authoritative_definition_and_frozen_loop_grammar_are_preserved(self):
        roadmap = (ROOT / "Arc.md").read_text(encoding="utf-8")
        grammar = (ROOT / "spec" / "Arc.ebnf").read_text(encoding="utf-8")
        policy = (ROOT / "spec" / "control-flow-policy.md").read_text(encoding="utf-8")
        self.assertIn(f"114. {TASK_DEFINITION}", roadmap)
        for production in (
            'RepeatStatement       = RepeatRangeStatement | RepeatEachStatement ;',
            'RepeatRangeStatement  = "repeat" Identifier "from" Expression "to" Expression',
            '[ "step" Expression ] Block ";" ;',
            'RepeatEachStatement   = "repeat" "each"',
            'WhileStatement        = "while" "(" Expression ")" Block ";" ;',
            'DoWhileStatement      = "do" Block "while" "(" Expression ")" ";" ;',
        ):
            self.assertIn(production, grammar)
        normalized_grammar = " ".join(grammar.split())
        self.assertIn(
            'RepeatEachStatement = "repeat" "each" ( Identifier | "(" Identifier "," Identifier ")" ) "in" Expression Block ";" ;',
            normalized_grammar,
        )
        normalized_policy = " ".join(policy.split())
        for required in (
            "Both endpoints are inclusive.",
            "default step, when omitted, is `+1` for an ascending range and `-1` for a descending range",
            "have a collection that is evaluated once before iteration.",
            "`while (condition) { ... };` tests before each iteration and may execute zero times.",
            "`do { ... } while (condition);` executes its body before testing",
            "ARC240",
            "ARC244",
            "ARC247",
            "ARC251",
        ):
            self.assertIn(required, normalized_policy)

    def test_task_record_decision_and_gate_registration_cover_task_114(self):
        for relative in (
            "docs/task-114-loop-parsing.md",
            "docs/task-114-loop-parsing.json",
            "decisions/0056-task-114-loop-parsing.md",
            "tests/test_task_114_loop_parsing.py",
        ):
            with self.subTest(path=relative):
                path = ROOT / relative
                self.assertTrue(path.is_file(), path)
                self.assertIn(TASK_DEFINITION, path.read_text(encoding="utf-8"))
        marker = "tests.test_task_114_loop_parsing"
        for relative in (
            ".github/workflows/arc-bootstrap.yml",
            "scripts/check_contributor_reproduction.py",
            "tests/test_task_30_contributor_reproduction.py",
        ):
            with self.subTest(gate=relative):
                self.assertIn(marker, (ROOT / relative).read_text(encoding="utf-8"))

    def test_counting_repeat_parses_full_endpoints_and_optional_step(self):
        _, statements, diagnostics = main_statements(
            "public int main() { repeat item from start + 2 to finish - 1 step stride * 2 { "
            "return item; }; repeat down from 3 to 0 { return down; }; return 0; };"
        )
        self.assertFalse(diagnostics.has_errors, [item.to_dict() for item in diagnostics.items])
        ascending, descending = statements[:2]
        self.assertIsInstance(ascending, RepeatRangeStmt)
        self.assertEqual(ascending.name, "item")
        self.assertIsInstance(ascending.start, Binary)
        self.assertEqual(ascending.start.operator, "+")
        self.assertIsInstance(ascending.end, Binary)
        self.assertEqual(ascending.end.operator, "-")
        self.assertIsInstance(ascending.step, Binary)
        self.assertEqual(ascending.step.operator, "*")
        self.assertIsNone(descending.step)
        self.assertEqual(descending.name, "down")

    def test_repeat_each_parses_item_binding_and_optional_index_binding(self):
        _, statements, diagnostics = main_statements(
            "public int main() { int[] values = [1, 2]; "
            "repeat each value in values { return value; }; "
            "repeat each (index, item) in values[0] { return index; }; return 0; };"
        )
        self.assertFalse(diagnostics.has_errors, [item.to_dict() for item in diagnostics.items])
        single, indexed = statements[1:3]
        self.assertIsInstance(single, RepeatEachStmt)
        self.assertEqual(single.name, "value")
        self.assertIsNone(single.index_name)
        self.assertIsInstance(indexed, RepeatEachStmt)
        self.assertEqual(indexed.name, "item")
        self.assertEqual(indexed.index_name, "index")
        self.assertEqual(indexed.iterable.__class__.__name__, "Index")

    def test_while_and_do_while_keep_their_distinct_ast_field_order(self):
        _, statements, diagnostics = main_statements(
            "public int main() { while (ready && count < limit) { count += 1; }; "
            "do { count -= 1; } while (count > 0); return count; };"
        )
        self.assertFalse(diagnostics.has_errors, [item.to_dict() for item in diagnostics.items])
        before, after = statements[:2]
        self.assertIsInstance(before, WhileStmt)
        self.assertEqual(before.condition.operator, "&&")
        self.assertEqual(len(before.body.statements), 1)
        self.assertIsInstance(after, DoWhileStmt)
        self.assertEqual(after.condition.operator, ">")
        self.assertEqual(len(after.body.statements), 1)
        self.assertEqual(ast_to_data(before)["node"], "WhileStmt")
        self.assertEqual(ast_to_data(after)["node"], "DoWhileStmt")

    def test_loop_forms_nest_recursively_inside_loop_blocks(self):
        _, statements, diagnostics = main_statements(
            "public int main() { int[] values = [1]; repeat each value in values { "
            "repeat i from 0 to 1 { while (ready) { do { return i; } while (again); }; }; "
            "}; return 0; };"
        )
        self.assertFalse(diagnostics.has_errors, [item.to_dict() for item in diagnostics.items])
        each = statements[1]
        self.assertIsInstance(each, RepeatEachStmt)
        counting = each.body.statements[0]
        self.assertIsInstance(counting, RepeatRangeStmt)
        loop = counting.body.statements[0]
        self.assertIsInstance(loop, WhileStmt)
        do_loop = loop.body.statements[0]
        self.assertIsInstance(do_loop, DoWhileStmt)

    def test_each_loop_span_covers_the_complete_form_and_its_semicolon(self):
        snippets = (
            "repeat i from 1 to 2 { return i; };",
            "repeat each value in values { return value; };",
            "while (ready) { return 1; };",
            "do { return 1; } while (ready);",
        )
        for snippet in snippets:
            with self.subTest(snippet=snippet):
                source = f"public int main() {{ {snippet} return 0; }};"
                source_file, statements, diagnostics = main_statements(source)
                self.assertFalse(diagnostics.has_errors, [item.to_dict() for item in diagnostics.items])
                loop = statements[0]
                self.assertIs(loop.span.source, source_file)
                self.assertEqual(source[loop.span.start:loop.span.end], snippet)

    def test_malformed_loop_headers_and_required_blocks_are_rejected(self):
        cases = (
            ("repeat from 0 to 1 { };", "ARC241"),
            ("repeat i 0 to 1 { };", "ARC242"),
            ("repeat i from 0 1 { };", "ARC243"),
            ("repeat i from 0 to 1 return 1;", "ARC221"),
            ("repeat each in values { };", "ARC238"),
            ("repeat each (index item) in values { };", "ARC235"),
            ("repeat each item values { };", "ARC239"),
            ("while ready { };", "ARC245"),
            ("while (ready { };", "ARC246"),
            ("do { } (ready);", "ARC248"),
            ("do { } while ready;", "ARC249"),
            ("do { } while (ready;", "ARC250"),
        )
        for statement, expected in cases:
            with self.subTest(statement=statement):
                _, _, diagnostics = parse_program(f"public int main() {{ {statement} return 0; }};")
                self.assertIn(expected, {item.code for item in diagnostics.items})

    def test_all_four_loop_forms_require_the_frozen_trailing_semicolon(self):
        cases = (
            ("repeat i from 0 to 1 { }", "ARC244"),
            ("int[] values = [1]; repeat each value in values { }", "ARC240"),
            ("while (true) { }", "ARC247"),
            ("do { } while (true)", "ARC251"),
        )
        for statement, expected in cases:
            with self.subTest(statement=statement):
                _, _, diagnostics = parse_program(f"public int main() {{ {statement} return 0; }};")
                self.assertIn(expected, {item.code for item in diagnostics.items})

    def test_generated_audit_and_board_status_agree_with_manifest(self):
        manifest = json.loads((ROOT / "docs" / "task-114-loop-parsing.json").read_text(encoding="utf-8"))
        audit = json.loads((ROOT / "docs" / "task-audit-1-770.json").read_text(encoding="utf-8"))
        board = json.loads((ROOT / "docs" / "project-board.json").read_text(encoding="utf-8"))
        audit_task = next(item for item in audit["records"] if item["task"] == 114)
        board_task = next(task for phase in board["phases"] for task in phase["tasks"] if task["id"] == 114)
        self.assertEqual(audit_task["definition"], TASK_DEFINITION)
        self.assertEqual(board_task["definition"], TASK_DEFINITION)
        self.assertEqual(audit_task["status"], board_task["status"])
        if os.environ.get("ARC_AUDIT_GENERATION") != "1":
            self.assertEqual(audit_task["status"], manifest["status"])


if __name__ == "__main__":
    unittest.main()
