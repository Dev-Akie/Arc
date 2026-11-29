# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LEARNING = ROOT / "docs" / "learning"


class Task9LogicSetsRelationsFunctionsProofsTests(unittest.TestCase):
    TASK_DEFINITION = (
        "Study propositional logic, truth tables, predicates, sets, relations, "
        "functions, and basic proof techniques."
    )

    def read_record(self) -> str:
        return (
            LEARNING / "task-009-logic-sets-relations-functions-proofs.md"
        ).read_text(encoding="utf-8").lower()

    def test_task_009_record_covers_exact_definition_and_seven_topics(self):
        text = self.read_record()

        self.assertIn(self.TASK_DEFINITION.lower(), text)
        for topic in (
            "propositional logic",
            "truth tables",
            "predicates",
            "sets",
            "relations",
            "functions",
            "basic proof techniques",
        ):
            with self.subTest(topic=topic):
                self.assertIn(topic, text)

        for relationship in (
            "proposition",
            "truth value",
            "logical connective",
            "predicate",
            "quantifier",
            "membership",
            "subset",
            "cartesian product",
            "binary relation",
            "equivalence relation",
            "partial order",
            "domain",
            "codomain",
            "range",
            "injective",
            "surjective",
            "bijective",
        ):
            with self.subTest(relationship=relationship):
                self.assertIn(relationship, text)

    def test_task_009_record_has_truth_tables_diagrams_and_worked_examples(self):
        text = self.read_record()

        self.assertGreaterEqual(text.count("| p | q |"), 2)
        for truth_table_item in (
            "not p",
            "p and q",
            "p or q",
            "p -> q",
            "p <-> q",
            "tautology",
            "contradiction",
        ):
            with self.subTest(truth_table_item=truth_table_item):
                self.assertIn(truth_table_item, text)

        self.assertIn("```text", text)
        for diagram in (
            "set diagram",
            "relation diagram",
            "function diagram",
        ):
            with self.subTest(diagram=diagram):
                self.assertIn(diagram, text)

        for example in (
            "worked example: logic",
            "worked example: sets",
            "worked example: relations",
            "worked example: functions",
            "worked example: proof",
            "sum of two odd integers is even",
            "whose square is odd",
            "same remainder modulo 3",
        ):
            with self.subTest(example=example):
                self.assertIn(example, text)

    def test_task_009_record_has_mistakes_answered_checks_and_matrix(self):
        text = self.read_record()

        self.assertIn("common mistakes and misconceptions", text)
        for misconception in (
            "same truth value",
            "a predicate is automatically a proposition before variables are bound",
            "a relation is always a function",
            "surjective means every codomain element has exactly one preimage",
            "one example proves a universal statement",
        ):
            with self.subTest(misconception=misconception):
                self.assertIn(misconception, text)

        self.assertIn("knowledge-check questions and answers", text)
        for answer in (
            "**answer:** false",
            "**answer:** a subset of a cartesian product",
            "**answer:** a bijection",
            "**answer:** the contrapositive",
            "**answer:** a counterexample",
        ):
            with self.subTest(answer=answer):
                self.assertIn(answer, text)
        self.assertIn("evidence coverage matrix", text)

    def test_task_009_record_has_bounded_reproducible_evidence_and_limits(self):
        text = self.read_record()

        for evidence in (
            "**status:** `verified`",
            "python -m unittest tests.test_learning_task_9 -v",
            "python -m unittest tests.test_roadmap_audit -v",
            "python scripts/generate_task_audit.py",
            "exactly 770 records",
            "git diff --check",
            "bounded",
            "not compiler implementation",
            "temporary stage 0",
            "reference evaluator",
            "self-hosting",
            "task 10 remains",
        ):
            with self.subTest(evidence=evidence):
                self.assertIn(evidence, text)

        self.assertNotIn("status: not_started", text)


if __name__ == "__main__":
    unittest.main()
