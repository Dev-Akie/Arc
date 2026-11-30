# SPDX-License-Identifier: Apache-2.0
"""Focused verification for Global Task 42's type annotation policy."""

from __future__ import annotations

import unittest
from pathlib import Path

from compiler.stage0.arc0.pipeline import compile_source, run_source


ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / "docs" / "task-042-type-annotation-policy.md"
SPEC = ROOT / "spec" / "type-annotation-policy.md"
TYPE_SPEC = ROOT / "spec" / "type-system.md"
GRAMMAR = ROOT / "spec" / "Arc.ebnf"


class Task42TypeAnnotationPolicyTests(unittest.TestCase):
    def test_authoritative_record_spec_and_grammar_cover_the_frozen_rules(self):
        self.assertTrue(RECORD.is_file())
        self.assertTrue(SPEC.is_file())
        for path in (RECORD, SPEC):
            text = path.read_text(encoding="utf-8").lower()
            normalized = " ".join(text.split())
            self.assertIn(
                "freeze explicit type annotations and the limited type-inference rules available in 0.1",
                normalized,
            )
            for topic in (
                "explicit type",
                "annotation",
                "limited type inference",
                "local",
                "initializer",
                "empty array",
                "no numeric widening",
                "parameter",
                "return",
            ):
                self.assertIn(topic, text)
        type_spec = TYPE_SPEC.read_text(encoding="utf-8").lower()
        self.assertIn("spec/type-annotation-policy.md", type_spec)
        grammar = GRAMMAR.read_text(encoding="utf-8")
        self.assertIn('( "var" | "const" ) Identifier [ ":" Type ]', grammar)
        self.assertIn('Type Identifier "=" Expression', grammar)

    def test_explicit_annotations_and_limited_local_inference_are_accepted(self):
        source = """
int identity(i64 value) {
    return value;
};
public int main() {
    var count: i64 = 1;
    const ratio: f64 = 2.5;
    var numbers = [1, 2];
    var empty: int[] = [];
    int total = identity(count) + numbers[0];
    print(ratio);
    return total;
};
"""
        result, execution, failure = run_source(source, "TypeAnnotations.Arc")
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.output, "2.5\n")
        self.assertEqual(execution.exit_code, 2)

    def test_inference_is_initializer_driven_and_rejects_implicit_widening(self):
        source = """
public int main() {
    var answer = 1;
    answer = 2.0;
    return answer;
};
"""
        result = compile_source(source, "NoWidening.Arc")
        self.assertFalse(result.ok)
        self.assertIn("ARC332", {item.code for item in result.diagnostics.items})

    def test_missing_context_or_missing_function_annotations_are_rejected(self):
        cases = {
            "empty-array": ("public int main() { var values = []; return 0; };", "ARC325"),
            "missing-parameter-type": ("public int main(value) { return 0; };", "ARC252"),
            "missing-return-type": ("public main() { return 0; };", "ARC252"),
            "wrong-explicit-type": ("public int main() { var answer: float = 1; return 0; };", "ARC318"),
        }
        for name, (source, code) in cases.items():
            with self.subTest(name=name):
                result = compile_source(source, f"TypeAnnotationError{name.title()}.Arc")
                self.assertFalse(result.ok)
                self.assertIn(code, {item.code for item in result.diagnostics.items})


if __name__ == "__main__":
    unittest.main()
