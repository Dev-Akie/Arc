# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LEARNING = ROOT / "docs" / "learning"


class Task12DataStructuresTests(unittest.TestCase):
    TASK_DEFINITION = (
        "Study data structures: arrays, linked lists, stacks, queues, hash tables, trees, heaps, graphs, and tries."
    )

    def read_record(self) -> str:
        return (
            LEARNING / "task-012-data-structures.md"
        ).read_text(encoding="utf-8").lower()

    def test_task_012_record_covers_exact_definition_and_all_nine_structures(self):
        text = self.read_record()

        self.assertIn(self.TASK_DEFINITION.lower(), text)
        for structure in (
            "arrays",
            "linked lists",
            "stacks",
            "queues",
            "hash tables",
            "trees",
            "heaps",
            "graphs",
            "tries",
        ):
            with self.subTest(structure=structure):
                self.assertIn(structure, text)

        for concept in (
            "representation",
            "operations",
            "trade-offs",
            "relationships",
            "invariant",
            "contiguous",
            "node",
            "lifo",
            "fifo",
            "collision",
            "root",
            "heap property",
            "vertex",
            "edge",
            "prefix",
        ):
            with self.subTest(concept=concept):
                self.assertIn(concept, text)

    def test_task_012_record_has_worked_examples_and_diagrams(self):
        text = self.read_record()

        for example in (
            "worked example: array",
            "worked example: linked list",
            "worked example: stack",
            "worked example: queue",
            "worked example: hash table",
            "worked example: tree and heap",
            "worked example: graph",
            "worked example: trie",
            "autocomplete",
            "printer queue",
            "browser history",
        ):
            with self.subTest(example=example):
                self.assertIn(example, text)

        for diagram in (
            "array diagram",
            "linked-list diagram",
            "stack diagram",
            "queue diagram",
            "hash-table diagram",
            "tree diagram",
            "heap diagram",
            "graph diagram",
            "trie diagram",
        ):
            with self.subTest(diagram=diagram):
                self.assertIn(diagram, text)
        self.assertIn("```text", text)

    def test_task_012_record_has_misconceptions_checks_and_coverage_matrix(self):
        text = self.read_record()

        self.assertIn("common misconceptions", text)
        for misconception in (
            "an array and a linked list are interchangeable",
            "a hash table is always o(1)",
            "a heap is fully sorted",
            "a tree is automatically balanced",
            "bfs and dfs visit the same way",
            "a trie stores complete words only",
        ):
            with self.subTest(misconception=misconception):
                self.assertIn(misconception, text)

        self.assertIn("knowledge-check questions and answers", text)
        for answer in (
            "**answer:** contiguous storage",
            "**answer:** last in, first out",
            "**answer:** first in, first out",
            "**answer:** hash and equality",
            "**answer:** the root",
            "**answer:** the highest-priority element",
            "**answer:** adjacency list",
            "**answer:** a shared prefix",
        ):
            with self.subTest(answer=answer):
                self.assertIn(answer, text)
        self.assertIn("evidence coverage matrix", text)

    def test_task_012_record_has_bounded_evidence_and_preserves_boundaries(self):
        text = self.read_record()

        for evidence in (
            "**status:** `verified`",
            "python -m unittest tests.test_learning_task_12 -v",
            "python -m unittest tests.test_roadmap_audit -v",
            "python scripts/generate_task_audit.py",
            "python -m unittest discover -s tests -v",
            "exactly 770 records",
            "git diff --check",
            "bounded reproducible evidence",
            "temporary stage 0",
            "reference evaluator",
            "not compiler implementation",
            "tasks 13-16",
            "task 812 remains `completed_out_of_sequence`",
        ):
            with self.subTest(evidence=evidence):
                self.assertIn(evidence.lower(), text)

        self.assertNotIn("status: not_started", text)


if __name__ == "__main__":
    unittest.main()
