# SPDX-License-Identifier: Apache-2.0
"""Focused verification for Global Task 58 output and input policy."""

from __future__ import annotations

import unittest
from pathlib import Path

from compiler.stage0.arc0.pipeline import compile_source, run_source


ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / "docs" / "task-058-io-policy.md"
SPEC = ROOT / "spec" / "runtime-semantics.md"


class _BrokenOutput:
    def write(self, _text: str) -> None:
        raise OSError("closed output")

    def flush(self) -> None:
        raise OSError("closed output")


class Task58IOPolicyTests(unittest.TestCase):
    def test_authoritative_record_and_spec_cover_the_exact_requirement(self):
        self.assertTrue(RECORD.is_file())
        self.assertTrue(SPEC.is_file())
        required_definition = "freeze output and the smallest supported input api, including their error behavior."
        for path in (RECORD, SPEC):
            text = " ".join(path.read_text(encoding="utf-8").lower().split())
            self.assertIn(required_definition, text)
        record = " ".join(RECORD.read_text(encoding="utf-8").lower().split())
        for topic in (
            "print(value)",
            "input([string prompt])",
            "newline",
            "arc337",
            "arc338",
            "arc339",
            "arc441",
            "arc442",
            "not native compilation",
        ):
            self.assertIn(topic, record)

    def test_print_and_input_have_the_smallest_deterministic_valid_behavior(self):
        source = """
public int main() {
    print(true);
    print(7);
    string answer = input("name? ");
    print(answer);
    return answer.length;
};
"""
        prompts: list[str] = []

        def input_fn(prompt: str) -> str:
            prompts.append(prompt)
            return "Arc"

        result, execution, failure = run_source(
            source,
            "Task058Valid.Arc",
            input_fn=input_fn,
        )
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.output, "true\n7\nArc\n")
        self.assertEqual(execution.exit_code, 3)
        self.assertEqual(prompts, ["name? "])

    def test_compile_time_arity_and_prompt_type_errors_are_stable(self):
        cases = (
            ("public int main() { print(); return 0; };", "ARC337"),
            ("public int main() { print(1, 2); return 0; };", "ARC337"),
            ("public int main() { string x = input(1); return 0; };", "ARC339"),
            ("public int main() { string x = input(\"a\", \"b\"); return 0; };", "ARC338"),
        )
        for source, code in cases:
            with self.subTest(code=code):
                result = compile_source(source, f"Task058{code}.Arc")
                self.assertFalse(result.ok)
                self.assertIn(code, {item.code for item in result.diagnostics.items})

    def test_input_failures_and_non_string_providers_are_arc_runtime_errors(self):
        source = "public int main() { string answer = input(); return 0; };"

        def eof(_prompt: str) -> str:
            raise EOFError("end of input")

        result, execution, failure = run_source(source, "Task058EOF.Arc", input_fn=eof)
        self.assertTrue(result.ok)
        self.assertIsNone(execution)
        self.assertIsNotNone(failure)
        self.assertEqual(failure.code, "ARC441")
        self.assertEqual(failure.message, "input failed")

        result, execution, failure = run_source(
            source,
            "Task058ProviderType.Arc",
            input_fn=lambda _prompt: 7,
        )
        self.assertTrue(result.ok)
        self.assertIsNone(execution)
        self.assertIsNotNone(failure)
        self.assertEqual(failure.code, "ARC441")
        self.assertEqual(failure.message, "input provider returned a non-string value")

    def test_output_stream_failures_are_arc_runtime_errors(self):
        result, execution, failure = run_source(
            "public int main() { print(1); return 0; };",
            "Task058OutputFailure.Arc",
            output=_BrokenOutput(),
        )
        self.assertTrue(result.ok)
        self.assertIsNone(execution)
        self.assertIsNotNone(failure)
        self.assertEqual(failure.code, "ARC442")
        self.assertEqual(failure.message, "output failed")


if __name__ == "__main__":
    unittest.main()
