# SPDX-License-Identifier: Apache-2.0

"""Test-first coverage for Global Task 69's precedence/associativity matrix."""

from __future__ import annotations

import json
from itertools import combinations
from pathlib import Path
import unittest

from compiler.stage0.arc0 import operator_policy
from compiler.stage0.arc0.ast import Assign, Binary, Call, Conversion, Index, Member, Unary
from compiler.stage0.arc0.diagnostics import DiagnosticBag
from compiler.stage0.arc0.lexer import Lexer
from compiler.stage0.arc0.parser import Parser
from compiler.stage0.arc0.source import SourceFile


ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "docs" / "task-069-precedence-associativity.json"
RECORD = ROOT / "docs" / "task-069-precedence-associativity.md"
TASK_DEFINITION = "Create test cases for every operator-precedence pair and every associativity rule."

PREFIX_FORMS = (
    ("!", 12, "right"),
    ("~", 12, "right"),
    ("unary +", 12, "right"),
    ("unary -", 12, "right"),
)
PREFIX_STAGE0_TOKENS = {"!": "!", "unary +": "+", "unary -": "-"}
POSTFIX_FORMS = (
    ("call", 13, "left"),
    ("index", 13, "left"),
    ("member", 13, "left"),
    ("conversion", 13, "left"),
)


def binary_forms() -> list[dict[str, object]]:
    return [
        {
            "id": f"binary:{operator}",
            "family": "binary",
            "operator": operator,
            "precedence": precedence,
            "associativity": operator_policy.ARC_01_OPERATOR_ASSOCIATIVITY[operator],
            "stage0": operator in operator_policy.STAGE0_BINARY_OPERATORS
            or operator in operator_policy.STAGE0_ASSIGNMENT_OPERATORS,
        }
        for operator, precedence in sorted(operator_policy.ARC_01_OPERATOR_PRECEDENCE.items())
        if operator not in {"!", "~"}
    ]


def all_forms() -> list[dict[str, object]]:
    forms = binary_forms()
    forms.extend(
        {
            "id": f"prefix:{operator}",
            "family": "prefix",
            "operator": operator,
            "precedence": precedence,
            "associativity": associativity,
            "stage0": PREFIX_STAGE0_TOKENS.get(operator) in operator_policy.STAGE0_UNARY_OPERATORS,
        }
        for operator, precedence, associativity in PREFIX_FORMS
    )
    forms.extend(
        {
            "id": f"postfix:{operator}",
            "family": "postfix",
            "operator": operator,
            "precedence": precedence,
            "associativity": associativity,
            "stage0": True,
        }
        for operator, precedence, associativity in POSTFIX_FORMS
    )
    return sorted(forms, key=lambda item: str(item["id"]))


def precedence_pairs() -> list[dict[str, object]]:
    forms = {str(item["id"]): item for item in all_forms()}
    result: list[dict[str, object]] = []
    for left_id, right_id in combinations(sorted(forms), 2):
        left = forms[left_id]
        right = forms[right_id]
        left_level = int(left["precedence"])
        right_level = int(right["precedence"])
        if left_level > right_level:
            relation = "left_higher"
        elif left_level < right_level:
            relation = "right_higher"
        else:
            relation = "same_precedence"
        result.append(
            {
                "left": left_id,
                "right": right_id,
                "left_precedence": left_level,
                "right_precedence": right_level,
                "relation": relation,
            }
        )
    return result


def associativity_rules() -> list[dict[str, object]]:
    return [
        {
            "id": str(form["id"]),
            "family": str(form["family"]),
            "operator": str(form["operator"]),
            "precedence": int(form["precedence"]),
            "associativity": str(form["associativity"]),
            "stage0": bool(form["stage0"]),
        }
        for form in all_forms()
    ]


def parse_expression(expression: str):
    source = SourceFile("Task069Precedence.Arc", f"var value = {expression};")
    diagnostics = DiagnosticBag()
    tokens = Lexer(source, diagnostics).tokenize()
    program = Parser(tokens, diagnostics).parse()
    if diagnostics.has_errors:
        raise AssertionError(diagnostics.as_json())
    return program.declarations[0].initializer


class Task69PrecedenceAssociativityTests(unittest.TestCase):
    def test_authoritative_definition_record_and_manifest_exist(self):
        self.assertIn(f"69. {TASK_DEFINITION}", (ROOT / "Arc.md").read_text(encoding="utf-8"))
        self.assertTrue(RECORD.is_file(), "Task 69 evidence record is missing")
        self.assertTrue(MANIFEST.is_file(), "Task 69 manifest is missing")
        record = RECORD.read_text(encoding="utf-8").lower()
        self.assertIn(TASK_DEFINITION.lower(), record)
        self.assertIn("temporary python stage 0", record)
        self.assertIn("not native compilation", record)
        self.assertIn("reference evaluator", record)

    def test_manifest_enumerates_every_precedence_pair_and_rule(self):
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        self.assertEqual(manifest["schema"], "arc-task-069-precedence-associativity-v1")
        self.assertEqual(manifest["task"], 69)
        self.assertEqual(manifest["definition"], TASK_DEFINITION)
        self.assertEqual(manifest["forms"], all_forms())
        self.assertEqual(manifest["precedence_pairs"], precedence_pairs())
        self.assertEqual(manifest["associativity_rules"], associativity_rules())
        self.assertEqual(
            manifest["parser_cases"],
            {
                "supported_nonassignment_pairs": 105,
                "supported_assignment_pairs": 15,
                "prefix_chain_cases": 9,
                "postfix_chain_cases": 4,
            },
        )
        self.assertEqual(len(manifest["forms"]), 34)
        self.assertEqual(len(manifest["precedence_pairs"]), 561)
        self.assertEqual(len(manifest["associativity_rules"]), 34)

    def test_every_supported_nonassignment_pair_groups_by_precedence(self):
        operators = sorted(operator_policy.STAGE0_BINARY_OPERATORS)
        for left_operator, right_operator in combinations(operators, 2):
            expression = parse_expression(f"a {left_operator} b {right_operator} c")
            left_level = operator_policy.STAGE0_BINARY_PRECEDENCE[left_operator]
            right_level = operator_policy.STAGE0_BINARY_PRECEDENCE[right_operator]
            self.assertIsInstance(expression, Binary)
            if left_level > right_level:
                self.assertEqual(expression.operator, right_operator)
                self.assertIsInstance(expression.left, Binary)
                self.assertEqual(expression.left.operator, left_operator)
            elif left_level < right_level:
                self.assertEqual(expression.operator, left_operator)
                self.assertIsInstance(expression.right, Binary)
                self.assertEqual(expression.right.operator, right_operator)
            else:
                self.assertEqual(expression.operator, right_operator)
                self.assertIsInstance(expression.left, Binary)
                self.assertEqual(expression.left.operator, left_operator)

    def test_every_assignment_pair_is_right_associative(self):
        operators = sorted(operator_policy.STAGE0_ASSIGNMENT_OPERATORS)
        for left_operator, right_operator in combinations(operators, 2):
            expression = parse_expression(f"a {left_operator} b {right_operator} c")
            self.assertIsInstance(expression, Assign)
            self.assertEqual(expression.operator, left_operator)
            self.assertIsInstance(expression.value, Assign)
            self.assertEqual(expression.value.operator, right_operator)

    def test_prefix_and_postfix_rules_are_nested_in_their_declared_direction(self):
        for operator in operator_policy.STAGE0_UNARY_OPERATORS:
            token = operator
            expression = parse_expression(f"{token} {token} a")
            self.assertIsInstance(expression, Unary)
            self.assertEqual(expression.operator, token)
            self.assertIsInstance(expression.operand, Unary)
            self.assertEqual(expression.operand.operator, token)

        postfix_cases = {
            "call": ("f()()", Call),
            "index": ("a[0][1]", Index),
            "member": ("a.b.c", Member),
            "conversion": ("a -> int -> string", Conversion),
        }
        for source, node_type in postfix_cases.values():
            expression = parse_expression(source)
            self.assertIsInstance(expression, node_type)
            self.assertIsInstance(postfix_inner(expression), node_type)

    def test_policy_rejects_undeclared_power_precedence(self):
        self.assertNotIn("**", operator_policy.ARC_01_OPERATOR_PRECEDENCE)
        self.assertNotIn("**", operator_policy.ARC_01_SELECTED_OPERATORS)


def postfix_inner(expression):
    if isinstance(expression, (Index, Member, Conversion)):
        return expression.collection if isinstance(expression, Index) else expression.object if isinstance(expression, Member) else expression.expression
    return expression.callee


if __name__ == "__main__":
    unittest.main()
