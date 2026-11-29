# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LEARNING = ROOT / "docs" / "learning"


class Task13AlgorithmAnalysisTests(unittest.TestCase):
    TASK_DEFINITION = (
        "Study algorithm analysis, Big-O, Big-Theta, Big-Omega, time complexity, and space complexity."
    )

    def read_record(self) -> str:
        return (
            LEARNING / "task-013-algorithm-analysis-complexity.md"
        ).read_text(encoding="utf-8").lower()

    def test_task_013_record_covers_exact_definition_and_all_required_topics(self):
        text = self.read_record()

        self.assertIn(self.TASK_DEFINITION.lower(), text)
        for topic in (
            "algorithm analysis",
            "big-o",
            "big-theta",
            "big-omega",
            "time complexity",
            "space complexity",
            "input size",
            "growth rate",
            "upper bound",
            "tight bound",
            "lower bound",
        ):
            with self.subTest(topic=topic):
                self.assertIn(topic, text)

    def test_task_013_record_compares_relationships_and_works_examples(self):
        text = self.read_record()

        for relationship in (
            "big-o is an upper bound",
            "big-theta is a tight bound",
            "big-omega is a lower bound",
            "time and space complexity",
            "best-case",
            "average-case",
            "worst-case",
            "constant",
            "logarithmic",
            "linear",
            "linearithmic",
            "quadratic",
            "exponential",
        ):
            with self.subTest(relationship=relationship):
                self.assertIn(relationship, text)

        for example in (
            "worked example: linear scan",
            "worked example: nested loops",
            "worked example: binary search",
            "worked example: recursive algorithm",
            "worked example: auxiliary space",
        ):
            with self.subTest(example=example):
                self.assertIn(example, text)

        self.assertIn("relationships among the concepts", text)
        self.assertIn("```text", text)

    def test_task_013_record_has_misconceptions_checks_and_coverage_matrix(self):
        text = self.read_record()

        self.assertIn("common misconceptions", text)
        for misconception in (
            "big-o is the exact running time",
            "big-theta means the algorithm is fast",
            "big-o ignores constants completely",
            "worst-case means what happens on every input",
            "space complexity counts only the input",
        ):
            with self.subTest(misconception=misconception):
                self.assertIn(misconception, text)

        self.assertIn("knowledge-check questions and answers", text)
        for answer in (
            "**answer:** the size of the input",
            "**answer:** an asymptotic upper bound",
            "**answer:** a tight asymptotic bound",
            "**answer:** an asymptotic lower bound",
            "**answer:** the dominant growth term",
            "**answer:** auxiliary space",
        ):
            with self.subTest(answer=answer):
                self.assertIn(answer, text)
        self.assertIn("evidence coverage matrix", text)

    def test_task_013_record_has_bounded_evidence_and_preserves_boundaries(self):
        text = self.read_record()

        for evidence in (
            "**status:** `verified`",
            "python -m unittest tests.test_learning_task_13 -v",
            "python -m unittest tests.test_roadmap_audit -v",
            "python scripts/generate_task_audit.py",
            "python -m unittest discover -s tests -v",
            "git diff --check",
            "bounded reproducible evidence",
            "temporary stage 0",
            "reference evaluator",
            "not compiler implementation",
            "tasks 14-16",
            "task 812 remains `completed_out_of_sequence`",
        ):
            with self.subTest(evidence=evidence):
                self.assertIn(evidence.lower(), text)

        self.assertNotIn("status: not_started", text)


if __name__ == "__main__":
    unittest.main()
