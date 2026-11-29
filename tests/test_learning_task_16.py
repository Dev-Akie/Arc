# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LEARNING = ROOT / "docs" / "learning"


class Task16FloatingPointTests(unittest.TestCase):
    TASK_DEFINITION = (
        "Study floating-point representation, rounding, precision, NaN, infinities, "
        "and numerical error."
    )

    def read_record(self) -> str:
        return (
            LEARNING / "task-016-floating-point-and-numerical-error.md"
        ).read_text(encoding="utf-8").lower()

    def test_task_016_record_covers_exact_definition_and_all_required_topics(self):
        text = self.read_record()

        self.assertIn(self.TASK_DEFINITION.lower(), text)
        for topic in (
            "floating-point representation",
            "rounding",
            "precision",
            "nan",
            "infinities",
            "numerical error",
            "sign bit",
            "exponent",
            "significand",
            "subnormal",
            "ulp",
            "overflow",
            "underflow",
        ):
            with self.subTest(topic=topic):
                self.assertIn(topic, text)

    def test_task_016_record_compares_relationships_and_has_worked_examples(self):
        text = self.read_record()

        for relationship in (
            "exact real number versus representable floating-point number",
            "round to nearest, ties to even",
            "absolute error and relative error",
            "precision versus accuracy",
            "overflow versus underflow",
            "nan and infinities",
            "catastrophic cancellation",
            "conditioning and stability",
            "associativity",
            "guard digits",
        ):
            with self.subTest(relationship=relationship):
                self.assertIn(relationship, text)

        for example in (
            "worked example: 0.1",
            "worked example: rounding",
            "worked example: catastrophic cancellation",
            "worked example: summation",
            "worked example: infinity and nan",
        ):
            with self.subTest(example=example):
                self.assertIn(example, text)

        self.assertIn("relationships among the concepts", text)
        self.assertIn("```text", text)
        self.assertIn("bit layout", text)

    def test_task_016_record_has_misconceptions_checks_and_coverage_matrix(self):
        text = self.read_record()

        self.assertIn("common misconceptions", text)
        for misconception in (
            "0.1 is represented exactly in binary floating point",
            "more decimal digits always mean more accuracy",
            "rounding error is the same as a bug",
            "nan is equal to itself",
            "infinity is just a very large finite number",
            "floating-point addition is associative",
            "a small relative error is always harmless",
        ):
            with self.subTest(misconception=misconception):
                self.assertIn(misconception, text)

        self.assertIn("knowledge-check questions and answers", text)
        for answer in (
            "**answer:** a finite encoding with a sign, exponent, and significand",
            "**answer:** round to nearest, ties to even",
            "**answer:** a not-a-number value",
            "**answer:** a value beyond the largest finite magnitude",
            "**answer:** absolute error divided by the magnitude of the exact value",
            "**answer:** cancellation of nearly equal leading digits",
        ):
            with self.subTest(answer=answer):
                self.assertIn(answer, text)
        self.assertIn("evidence coverage matrix", text)

    def test_task_016_record_has_bounded_evidence_and_preserves_boundaries(self):
        text = self.read_record()

        for evidence in (
            "**status:** `verified`",
            "python -m unittest tests.test_learning_task_16 -v",
            "bounded reproducible evidence",
            "temporary stage 0",
            "reference evaluator",
            "not compiler implementation",
            "native x86-64 linux/elf compilation is not claimed",
            "arc self-hosting is not claimed",
            "task 812 remains `completed_out_of_sequence`",
            "task 17 is outside this record and is not started",
            "git diff --check",
        ):
            with self.subTest(evidence=evidence):
                self.assertIn(evidence.lower(), text)

        self.assertNotIn("status: not_started", text)


if __name__ == "__main__":
    unittest.main()
