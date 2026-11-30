# SPDX-License-Identifier: Apache-2.0
"""Focused verification for Global Task 41's binding policy."""

from __future__ import annotations

import unittest
from pathlib import Path

from compiler.stage0.arc0.pipeline import compile_source, run_source


ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / "docs" / "task-041-binding-policy.md"
SPEC = ROOT / "spec" / "binding-policy.md"
TYPE_SPEC = ROOT / "spec" / "type-system.md"
GRAMMAR = ROOT / "spec" / "Arc.ebnf"


class Task41BindingPolicyTests(unittest.TestCase):
    def test_authoritative_record_and_spec_cover_each_task_requirement(self):
        self.assertTrue(RECORD.is_file())
        self.assertTrue(SPEC.is_file())
        record = RECORD.read_text(encoding="utf-8").lower()
        spec = SPEC.read_text(encoding="utf-8").lower()
        for text in (record, spec):
            self.assertIn("freeze variable declarations (`var`) and immutable bindings (`const`)", text)
            for topic in ("initialization", "reassignment", "shadowing", "same scope", "nested scope"):
                self.assertIn(topic, text)
        type_spec = TYPE_SPEC.read_text(encoding="utf-8").lower()
        self.assertIn("spec/binding-policy.md", type_spec)
        grammar = GRAMMAR.read_text(encoding="utf-8")
        self.assertIn('( "var" | "const" ) Identifier', grammar)
        self.assertIn('Type Identifier "=" Expression', grammar)

    def test_var_and_const_require_initializers_and_support_explicit_types(self):
        source = """
public int main() {
    var counter: int = 1;
    const increment: int = 2;
    counter = counter + increment;
    counter += 1;
    return counter;
};
"""
        result, execution, failure = run_source(source, "Bindings.Arc")
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.exit_code, 4)

        for source_text, code in (
            ("public int main() { var missing; return 0; };", "ARC210"),
            ("public int main() { int missing; return 0; };", "ARC214"),
        ):
            with self.subTest(code=code):
                rejected = compile_source(source_text, f"MissingInitializer{code}.Arc")
                self.assertFalse(rejected.ok)
                self.assertIn(code, {item.code for item in rejected.diagnostics.items})

    def test_const_reassignment_and_same_scope_duplicates_are_rejected(self):
        cases = {
            "const": ("public int main() { const answer = 1; answer = 2; return 0; };", "ARC345"),
            "duplicate": ("public int main() { var answer = 1; const answer = 2; return answer; };", "ARC320"),
        }
        for name, (source, code) in cases.items():
            with self.subTest(name=name):
                result = compile_source(source, f"BindingError{name.title()}.Arc")
                self.assertFalse(result.ok)
                self.assertIn(code, {item.code for item in result.diagnostics.items})

    def test_nested_shadowing_has_lexical_scope_and_initializer_uses_outer_binding(self):
        source = """
public int compute(int input) {
    var total = input;
    if (true) {
        var input = input + 1;
        const total = 5;
        total = 9;
    };
    total += input;
    return total;
};
public int main() {
    var result = compute(3);
    result = result + 1;
    return result;
};
"""
        rejected = compile_source(source, "Shadowing.Arc")
        self.assertFalse(rejected.ok)
        self.assertIn("ARC345", {item.code for item in rejected.diagnostics.items})

        valid_source = source.replace("        total = 9;\n", "        print(total);\n")
        valid_result, valid_execution, valid_failure = run_source(valid_source, "ShadowingValid.Arc")
        self.assertTrue(valid_result.ok, [item.message for item in valid_result.diagnostics.items])
        self.assertIsNone(valid_failure)
        self.assertEqual(valid_execution.output, "5\n")
        self.assertEqual(valid_execution.exit_code, 7)


if __name__ == "__main__":
    unittest.main()
