# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LEARNING = ROOT / "docs" / "learning"


class Task14AlgorithmicTechniquesTests(unittest.TestCase):
    TASK_DEFINITION = (
        "Study sorting, searching, graph traversal, shortest paths, dynamic programming, "
        "greedy methods, and amortized analysis."
    )

    def read_record(self) -> str:
        return (
            LEARNING / "task-014-algorithmic-techniques.md"
        ).read_text(encoding="utf-8").lower()

    def test_task_014_record_covers_exact_definition_and_all_required_topics(self):
        text = self.read_record()

        self.assertIn(self.TASK_DEFINITION.lower(), text)
        for topic in (
            "sorting",
            "searching",
            "graph traversal",
            "shortest paths",
            "dynamic programming",
            "greedy methods",
            "amortized analysis",
            "invariant",
            "correctness",
            "complexity",
        ):
            with self.subTest(topic=topic):
                self.assertIn(topic, text)

    def test_task_014_record_compares_relationships_and_has_worked_examples(self):
        text = self.read_record()

        for relationship in (
            "comparison sorting",
            "stable sorting",
            "divide and conquer",
            "breadth-first search",
            "depth-first search",
            "dijkstra",
            "bellman-ford",
            "dynamic programming and greedy",
            "optimal substructure",
            "overlapping subproblems",
            "potential method",
            "worst-case",
            "average-case",
        ):
            with self.subTest(relationship=relationship):
                self.assertIn(relationship, text)

        for example in (
            "worked example: insertion sort",
            "worked example: binary search",
            "worked example: breadth-first search",
            "worked example: dijkstra",
            "worked example: 0/1 knapsack",
            "worked example: interval scheduling",
            "worked example: dynamic array append",
        ):
            with self.subTest(example=example):
                self.assertIn(example, text)

        self.assertIn("relationships among the techniques", text)
        self.assertIn("```text", text)

    def test_task_014_record_has_misconceptions_checks_and_coverage_matrix(self):
        text = self.read_record()

        self.assertIn("common misconceptions", text)
        for misconception in (
            "binary search works on an unsorted array",
            "bfs always gives a shortest weighted path",
            "dijkstra handles negative edge weights",
            "dynamic programming is just recursion",
            "greedy choices are always globally optimal",
            "amortized means every operation is fast",
        ):
            with self.subTest(misconception=misconception):
                self.assertIn(misconception, text)

        self.assertIn("knowledge-check questions and answers", text)
        for answer in (
            "**answer:** a valid ordering",
            "**answer:** breadth-first search",
            "**answer:** nonnegative edge weights",
            "**answer:** overlapping subproblems and optimal substructure",
            "**answer:** an exchange argument",
            "**answer:** a potential function",
        ):
            with self.subTest(answer=answer):
                self.assertIn(answer, text)
        self.assertIn("evidence coverage matrix", text)

    def test_task_014_record_has_bounded_evidence_and_preserves_boundaries(self):
        text = self.read_record()

        for evidence in (
            "**status:** `verified`",
            "python -m unittest tests.test_learning_task_14 -v",
            "python -m unittest tests.test_roadmap_audit -v",
            "python scripts/generate_task_audit.py",
            "python -m unittest discover -s tests -v",
            "git diff --check",
            "bounded reproducible evidence",
            "temporary stage 0",
            "reference evaluator",
            "not compiler implementation",
            "tasks 15-16",
            "task 812 remains `completed_out_of_sequence`",
        ):
            with self.subTest(evidence=evidence):
                self.assertIn(evidence.lower(), text)

        self.assertNotIn("status: not_started", text)


if __name__ == "__main__":
    unittest.main()
