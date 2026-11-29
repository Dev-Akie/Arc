# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LEARNING = ROOT / "docs" / "learning"


class Task11FunctionsRecursionInductionInvariantsTerminationTests(unittest.TestCase):
    TASK_DEFINITION = (
        "Study functions, recursion, induction, invariants, and termination arguments."
    )

    def read_record(self) -> str:
        return (
            LEARNING / "task-011-functions-recursion-induction-invariants-termination.md"
        ).read_text(encoding="utf-8").lower()

    def test_task_011_record_covers_exact_definition_and_all_five_topics(self):
        text = self.read_record()

        self.assertIn(self.TASK_DEFINITION.lower(), text)
        for topic in (
            "functions",
            "recursion",
            "induction",
            "invariants",
            "termination arguments",
        ):
            with self.subTest(topic=topic):
                self.assertIn(topic, text)

        for relationship in (
            "domain",
            "codomain",
            "composition",
            "base case",
            "inductive hypothesis",
            "inductive step",
            "loop invariant",
            "variant function",
            "well-founded",
            "precondition",
            "postcondition",
        ):
            with self.subTest(relationship=relationship):
                self.assertIn(relationship, text)

    def test_task_011_record_has_worked_examples_proofs_and_diagrams(self):
        text = self.read_record()

        for example in (
            "worked example: functions",
            "worked example: recursion",
            "worked proof: induction",
            "worked example: loop invariant",
            "worked proof: termination",
            "factorial",
            "sum of the first n integers",
            "binary search",
        ):
            with self.subTest(example=example):
                self.assertIn(example, text)

        for diagram in (
            "function diagram",
            "recursive-call diagram",
            "induction domino diagram",
            "loop-invariant diagram",
            "termination diagram",
        ):
            with self.subTest(diagram=diagram):
                self.assertIn(diagram, text)
        self.assertIn("```text", text)

    def test_task_011_record_has_misconceptions_answered_checks_and_matrix(self):
        text = self.read_record()

        self.assertIn("common misconceptions", text)
        for misconception in (
            "every recursive function terminates",
            "induction is just checking a few examples",
            "an invariant must be true only at the end",
            "a function is the same as any piece of code with a name",
            "a decreasing-looking variable proves termination",
        ):
            with self.subTest(misconception=misconception):
                self.assertIn(misconception, text)

        self.assertIn("knowledge-check questions and answers", text)
        for answer in (
            "**answer:** the codomain",
            "**answer:** the inductive hypothesis",
            "**answer:** before and after every loop iteration",
            "**answer:** a well-founded measure",
            "**answer:** no, a counterexample is enough",
        ):
            with self.subTest(answer=answer):
                self.assertIn(answer, text)
        self.assertIn("evidence coverage matrix", text)

    def test_task_011_record_has_bounded_evidence_and_preserves_boundaries(self):
        text = self.read_record()

        for evidence in (
            "**status:** `verified`",
            "python -m unittest tests.test_learning_task_11 -v",
            "python -m unittest tests.test_roadmap_audit -v",
            "python scripts/generate_task_audit.py",
            "exactly 770 records",
            "git diff --check",
            "bounded reproducible evidence",
            "temporary stage 0",
            "reference evaluator",
            "not compiler implementation",
            "tasks 12-16",
            "task 812 remains `completed_out_of_sequence`",
        ):
            with self.subTest(evidence=evidence):
                self.assertIn(evidence.lower(), text)

        self.assertNotIn("status: not_started", text)


if __name__ == "__main__":
    unittest.main()
