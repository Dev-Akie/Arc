# SPDX-License-Identifier: Apache-2.0

"""Deterministic property-based checks for Task147 scope invariants."""

from __future__ import annotations

import json
import os
import random
import unittest
from pathlib import Path

from compiler.stage0.arc0.pipeline import compile_source, run_source
from compiler.stage0.arc0.semantics import BOOL, FLOAT, INT, STRING, Scope, Symbol, _visible_symbols


ROOT = Path(__file__).resolve().parents[1]
TASK_DEFINITION = "Add property-based tests for scope and symbol-table invariants."
RECORD = ROOT / "docs" / "task-147-scope-properties.md"
MANIFEST = ROOT / "docs" / "task-147-scope-properties.json"


def _property_symbol(name: str, rng: random.Random) -> Symbol:
    return Symbol(name, rng.choice((BOOL, FLOAT, INT, STRING)), bool(rng.getrandbits(1)))


class Task147ScopePropertyTests(unittest.TestCase):
    def test_authoritative_definition_and_property_evidence_exist(self):
        roadmap = (ROOT / "Arc.md").read_text(encoding="utf-8")
        self.assertIn(f"147. {TASK_DEFINITION}", roadmap)
        for path in (RECORD, MANIFEST):
            self.assertTrue(path.is_file(), f"missing Task147 evidence: {path}")

        record = " ".join(RECORD.read_text(encoding="utf-8").split()).lower()
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        self.assertIn(TASK_DEFINITION.lower(), record)
        self.assertEqual(manifest["task"], 147)
        self.assertEqual(manifest["definition"], TASK_DEFINITION)
        self.assertIn(manifest["status"], {"implemented_not_verified", "verified"})
        self.assertTrue(all(manifest["requirements"].values()))

    def test_generated_operation_sequences_match_reference_scope_model(self):
        names = tuple(f"slot_{index:02}" for index in range(24))
        for seed in range(48):
            rng = random.Random(seed)
            root_scope = Scope()
            scopes = [root_scope]
            model = [{}]

            for step in range(96):
                operation = rng.choice(("declare", "declare", "lookup", "enter", "exit"))
                if operation == "enter" and len(scopes) < 8:
                    scopes.append(Scope(scopes[-1]))
                    model.append({})
                elif operation == "exit" and len(scopes) > 1:
                    scopes.pop()
                    model.pop()
                elif operation == "declare":
                    name = rng.choice(names)
                    symbol = _property_symbol(name, rng)
                    previous = model[-1].get(name)
                    inserted = scopes[-1].declare(symbol)
                    self.assertEqual(inserted, previous is None, (seed, step, name))
                    if previous is None:
                        model[-1][name] = symbol
                    else:
                        self.assertIs(scopes[-1].values[name], previous, (seed, step, name))
                else:
                    name = rng.choice(names)
                    expected = next((layer[name] for layer in reversed(model) if name in layer), None)
                    self.assertIs(scopes[-1].lookup(name), expected, (seed, step, name))

                for name in names:
                    expected = next((layer[name] for layer in reversed(model) if name in layer), None)
                    self.assertIs(scopes[-1].lookup(name), expected, (seed, step, name))

                visible = {}
                for layer in reversed(model):
                    for name, symbol in layer.items():
                        visible.setdefault(name, symbol)
                self.assertEqual(_visible_symbols(scopes[-1]), visible, (seed, step))
                self.assertEqual(scopes[-1].values, model[-1], (seed, step))

    def test_generated_scope_chains_preserve_parent_shadow_and_sibling_isolation(self):
        names = tuple(f"binding_{index:02}" for index in range(20))
        for seed in range(64, 128):
            rng = random.Random(seed)
            root = Scope()
            chain = [root]
            model = [{}]
            depth = rng.randint(2, 10)
            for _ in range(depth - 1):
                child = Scope(chain[-1])
                chain.append(child)
                model.append({})

            for index, scope in enumerate(chain):
                for _ in range(rng.randint(1, 8)):
                    name = rng.choice(names)
                    symbol = _property_symbol(name, rng)
                    prior = model[index].get(name)
                    self.assertEqual(scope.declare(symbol), prior is None, (seed, index, name))
                    if prior is None:
                        model[index][name] = symbol
                    else:
                        self.assertIs(scope.values[name], prior, (seed, index, name))

            leaf = chain[-1]
            expected_visible = {}
            for layer in reversed(model):
                for name, symbol in layer.items():
                    expected_visible.setdefault(name, symbol)
            self.assertEqual(_visible_symbols(leaf), expected_visible, seed)
            for name in names:
                self.assertIs(leaf.lookup(name), expected_visible.get(name), (seed, name))

            sibling = Scope(chain[-2])
            sibling_model = model[:-1]
            expected_sibling_visible = {}
            for layer in reversed(sibling_model):
                for name, symbol in layer.items():
                    expected_sibling_visible.setdefault(name, symbol)
            sibling_only = f"sibling_{seed}"
            sibling_symbol = Symbol(sibling_only, INT, True)
            self.assertTrue(sibling.declare(sibling_symbol), seed)
            self.assertIsNone(leaf.lookup(sibling_only), seed)
            self.assertIsNone(chain[-2].lookup(sibling_only), seed)
            self.assertIs(sibling.lookup(sibling_only), sibling_symbol, seed)
            for name in names:
                self.assertIs(sibling.lookup(name), expected_sibling_visible.get(name), (seed, name))

    def test_generated_value_and_function_names_share_no_symbol_table(self):
        rng = random.Random(147)
        for case in range(48):
            suffix = "".join(rng.choice("abcdefghijklmnopqrstuvwxyz") for _ in range(8))
            name = f"shared_{case}_{suffix}"
            variable = rng.randint(0, 20)
            function_result = rng.randint(0, 20)
            source = (
                f"private int {name}() {{ return {function_result}; }};\n"
                "public int main() {\n"
                f"    var {name} = {variable};\n"
                f"    return {name} + {name}();\n"
                "};\n"
            )
            checked = compile_source(source, f"Task147Namespace{case}.Arc")
            self.assertTrue(checked.ok, [item.message for item in checked.diagnostics.items])
            result, execution, failure = run_source(source, f"Task147Namespace{case}.Arc")
            self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
            self.assertIsNone(failure)
            self.assertEqual(execution.exit_code, variable + function_result, (case, name))

    def test_generated_audit_and_board_match_task_manifest(self):
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        audit = json.loads((ROOT / "docs" / "task-audit-1-770.json").read_text(encoding="utf-8"))
        board = json.loads((ROOT / "docs" / "project-board.json").read_text(encoding="utf-8"))
        audit_task = next(item for item in audit["records"] if item["task"] == 147)
        board_task = next(task for phase in board["phases"] for task in phase["tasks"] if task["id"] == 147)
        self.assertEqual(audit_task["definition"], TASK_DEFINITION)
        self.assertEqual(board_task["definition"], TASK_DEFINITION)
        self.assertEqual(audit_task["status"], board_task["status"])
        if os.environ.get("ARC_AUDIT_GENERATION") != "1":
            self.assertEqual(audit_task["status"], manifest["status"])


if __name__ == "__main__":
    unittest.main()
