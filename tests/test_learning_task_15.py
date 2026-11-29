# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LEARNING = ROOT / "docs" / "learning"


class Task15ConcurrencyBasicsTests(unittest.TestCase):
    TASK_DEFINITION = (
        "Study concurrency basics: race conditions, atomicity, mutual exclusion, "
        "deadlocks, starvation, and data races."
    )

    def read_record(self) -> str:
        return (
            LEARNING / "task-015-concurrency-basics.md"
        ).read_text(encoding="utf-8").lower()

    def test_task_015_record_covers_exact_definition_and_all_required_topics(self):
        text = self.read_record()

        self.assertIn(self.TASK_DEFINITION.lower(), text)
        for topic in (
            "race conditions",
            "atomicity",
            "mutual exclusion",
            "deadlocks",
            "starvation",
            "data races",
            "critical section",
            "happens-before",
            "safety",
            "liveness",
        ):
            with self.subTest(topic=topic):
                self.assertIn(topic, text)

    def test_task_015_record_compares_relationships_and_has_worked_examples(self):
        text = self.read_record()

        for relationship in (
            "race condition versus data race",
            "atomicity and mutual exclusion",
            "deadlock and starvation",
            "mutual exclusion is not deadlock freedom",
            "safety and liveness",
            "locks and message passing",
            "memory ordering",
        ):
            with self.subTest(relationship=relationship):
                self.assertIn(relationship, text)

        for example in (
            "worked example: lost update",
            "worked example: lock-protected counter",
            "worked example: deadlock",
            "worked example: starvation",
            "worked example: message passing",
        ):
            with self.subTest(example=example):
                self.assertIn(example, text)

        self.assertIn("relationships among the concepts", text)
        self.assertIn("```text", text)
        self.assertIn("interleaving", text)

    def test_task_015_record_has_misconceptions_checks_and_coverage_matrix(self):
        text = self.read_record()

        self.assertIn("common misconceptions", text)
        for misconception in (
            "a race condition is always a data race",
            "atomic means thread-safe",
            "a lock prevents deadlock",
            "deadlock and starvation are the same",
            "volatile makes compound operations atomic",
            "more threads always improve performance",
        ):
            with self.subTest(misconception=misconception):
                self.assertIn(misconception, text)

        self.assertIn("knowledge-check questions and answers", text)
        for answer in (
            "**answer:** an execution whose result depends on timing",
            "**answer:** indivisible with respect to the chosen observation",
            "**answer:** mutual exclusion for a critical section",
            "**answer:** a cycle of waits for resources or events",
            "**answer:** indefinite postponement",
            "**answer:** conflicting unsynchronized memory accesses",
        ):
            with self.subTest(answer=answer):
                self.assertIn(answer, text)
        self.assertIn("evidence coverage matrix", text)

    def test_task_015_record_has_bounded_evidence_and_preserves_boundaries(self):
        text = self.read_record()

        for evidence in (
            "**status:** `verified`",
            "python -m unittest tests.test_learning_task_15 -v",
            "bounded reproducible evidence",
            "temporary stage 0",
            "reference evaluator",
            "not compiler implementation",
            "native x86-64 linux/elf compilation is not claimed",
            "task 812 remains `completed_out_of_sequence`",
            "task 16 is outside this record and is not started",
            "git diff --check",
        ):
            with self.subTest(evidence=evidence):
                self.assertIn(evidence.lower(), text)

        self.assertNotIn("status: not_started", text)


if __name__ == "__main__":
    unittest.main()
