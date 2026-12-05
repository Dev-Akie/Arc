# SPDX-License-Identifier: Apache-2.0

"""Complete, data-driven Phase G semantic fixture coverage for Global Task 146."""

from __future__ import annotations

import json
import os
import unittest
from collections import Counter
from pathlib import Path

from compiler.stage0.arc0.ast import ReturnStmt
from compiler.stage0.arc0.diagnostics import DiagnosticSeverity
from compiler.stage0.arc0.pipeline import compile_source, run_source
from compiler.stage0.arc0.semantics import Checker


ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "docs" / "task-146-semantic-fixtures.json"
TASK_DEFINITION = "Add semantic positive and negative fixtures for every rule."
PHASE_G_TASKS = set(range(133, 146))
REQUIRED_RULE_IDS = {
    "G133_lexical_scope_and_shadowing",
    "G134_module_function_registration",
    "G134_separate_value_and_function_namespaces",
    "G135_duplicate_declarations",
    "G136_unknown_names_and_functions",
    "G137_declaration_before_use",
    "G138_var_const_mutability",
    "G139_parameter_binding_and_arity",
    "G140_nonvoid_return_paths",
    "G141_definite_initialization",
    "G142_unreachable_warnings",
    "G142_invalid_control_flow",
    "G143_loop_only_transfers",
    "G144_return_context_and_type",
    "G145_switch_default_order",
    "G145_switch_duplicate_literals",
    "G145_switch_type_and_guard",
}
REQUIRED_ERROR_CODES = {
    "ARC208",
    "ARC230",
    "ARC252",
    "ARC303",
    "ARC332",
    "ARC262",
    "ARC302",
    "ARC307",
    "ARC308",
    "ARC310",
    "ARC311",
    "ARC312",
    "ARC313",
    "ARC314",
    "ARC316",
    "ARC320",
    "ARC324",
    "ARC340",
    "ARC341",
    "ARC342",
    "ARC344",
    "ARC345",
    "ARC348",
    "ARC353",
}


class Task146SemanticFixtureTests(unittest.TestCase):
    def load_manifest(self):
        self.assertTrue(MANIFEST.is_file(), f"missing Task146 fixture inventory: {MANIFEST}")
        return json.loads(MANIFEST.read_text(encoding="utf-8"))

    def test_authoritative_definition_and_phase_g_scope_are_exact(self):
        roadmap = (ROOT / "Arc.md").read_text(encoding="utf-8")
        manifest = self.load_manifest()
        self.assertIn(f"146. {TASK_DEFINITION}", roadmap)
        self.assertEqual(manifest["task"], 146)
        self.assertEqual(manifest["definition"], TASK_DEFINITION)
        self.assertIn(manifest["status"], {
            "implemented_not_verified", "partially_implemented", "verified"
        })
        self.assertTrue(all(manifest["requirements"].values()))
        self.assertEqual(manifest["scope"]["phase"], "Phase G — Name resolution and semantic analysis")
        self.assertEqual(set(manifest["scope"]["roadmap_task_ids"]), PHASE_G_TASKS)
        for item in manifest["scope"]["official_tasks"]:
            self.assertIn(f"{item['task']}. {item['definition']}", roadmap)

    def test_rule_inventory_covers_every_phase_g_task_with_both_polarities(self):
        manifest = self.load_manifest()
        rules = manifest["rules"]
        rule_ids = {rule["id"] for rule in rules}
        covered_tasks = {task for rule in rules for task in rule["tasks"]}
        self.assertEqual(rule_ids, REQUIRED_RULE_IDS)
        self.assertEqual(covered_tasks, PHASE_G_TASKS)
        for rule in rules:
            with self.subTest(rule=rule["id"]):
                self.assertTrue(rule["positive"], "each rule needs a positive fixture")
                self.assertTrue(rule["negative"], "each rule needs a negative fixture")
                for fixture in (*rule["positive"], *rule["negative"]):
                    path = fixture["path"]
                    self.assertTrue(path.startswith("fixtures/task146/"), path)
                    self.assertTrue(path.endswith(".Arc"), path)
                    self.assertTrue((ROOT / path).is_file(), path)
        present_errors = {
            code
            for rule in rules
            for fixture in rule["negative"]
            for code in fixture["errors"]
        }
        self.assertEqual(present_errors, REQUIRED_ERROR_CODES)
        self.assertEqual(manifest["tests"]["rule_count"], len(rules))
        self.assertEqual(manifest["tests"]["fixture_count"], len({
            fixture["path"]
            for rule in rules
            for fixture in (*rule["positive"], *rule["negative"])
        }))

    def test_positive_fixtures_compile_and_match_the_reference_evaluator(self):
        manifest = self.load_manifest()
        for rule in manifest["rules"]:
            for fixture in rule["positive"]:
                with self.subTest(rule=rule["id"], path=fixture["path"]):
                    path = ROOT / fixture["path"]
                    source = path.read_text(encoding="utf-8")
                    result = compile_source(source, fixture["path"])
                    self.assertTrue(result.ok, [d.message for d in result.diagnostics.items])
                    warnings = [
                        d.code for d in result.diagnostics.items
                        if d.severity == DiagnosticSeverity.WARNING
                    ]
                    self.assertEqual(Counter(warnings), Counter(fixture.get("warnings", [])))
                    result, execution, failure = run_source(source, fixture["path"])
                    self.assertTrue(result.ok, [d.message for d in result.diagnostics.items])
                    self.assertIsNone(failure)
                    self.assertEqual(execution.exit_code, fixture["exit_code"])

    def test_negative_fixtures_fail_at_the_declared_parse_or_semantic_rule(self):
        manifest = self.load_manifest()
        for rule in manifest["rules"]:
            for fixture in rule["negative"]:
                with self.subTest(rule=rule["id"], path=fixture["path"]):
                    path = ROOT / fixture["path"]
                    result = compile_source(path.read_text(encoding="utf-8"), fixture["path"])
                    self.assertFalse(result.ok)
                    errors = [
                        d.code for d in result.diagnostics.items
                        if d.severity == DiagnosticSeverity.ERROR
                    ]
                    warnings = [
                        d.code for d in result.diagnostics.items
                        if d.severity == DiagnosticSeverity.WARNING
                    ]
                    self.assertEqual(Counter(errors), Counter(fixture["errors"]))
                    self.assertEqual(Counter(warnings), Counter(fixture.get("warnings", [])))
                    if fixture.get("stage") == "semantic":
                        self.assertTrue(all(code.startswith("ARC3") for code in errors), errors)

    def test_unrepresentable_return_context_guard_is_checked_directly(self):
        manifest = self.load_manifest()
        checker_only = manifest["checker_only_rules"]
        self.assertEqual(
            checker_only,
            [{
                "task": 144,
                "rule": "return without active function context",
                "diagnostic": "ARC309",
                "test": "test_unrepresentable_return_context_guard_is_checked_directly",
                "reason": "Arc source grammar rejects module-level return as ARC252 before semantic analysis.",
            }],
        )
        checker = Checker()
        checker.check_statement(ReturnStmt(None, None), checker.global_scope)
        self.assertEqual([d.code for d in checker.diagnostics.items], ["ARC309"])

    def test_generated_audit_and_board_match_task_manifest(self):
        manifest = self.load_manifest()
        audit = json.loads((ROOT / "docs" / "task-audit-1-770.json").read_text(encoding="utf-8"))
        board = json.loads((ROOT / "docs" / "project-board.json").read_text(encoding="utf-8"))
        audit_task = next(item for item in audit["records"] if item["task"] == 146)
        board_task = next(task for phase in board["phases"] for task in phase["tasks"] if task["id"] == 146)
        self.assertEqual(audit_task["definition"], TASK_DEFINITION)
        self.assertEqual(board_task["definition"], TASK_DEFINITION)
        self.assertEqual(audit_task["status"], board_task["status"])
        if os.environ.get("ARC_AUDIT_GENERATION") != "1":
            self.assertEqual(audit_task["status"], manifest["status"])


if __name__ == "__main__":
    unittest.main()
