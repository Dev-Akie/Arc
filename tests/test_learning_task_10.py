# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LEARNING = ROOT / "docs" / "learning"


class Task10BinaryModularBitwiseOverflowTests(unittest.TestCase):
    TASK_DEFINITION = (
        "Study binary arithmetic, modular arithmetic, bitwise operations, and "
        "integer overflow."
    )

    def read_record(self) -> str:
        return (
            LEARNING / "task-010-binary-modular-bitwise-overflow.md"
        ).read_text(encoding="utf-8").lower()

    def test_task_010_record_covers_exact_definition_and_all_topics(self):
        text = self.read_record()

        self.assertIn(self.TASK_DEFINITION.lower(), text)
        for topic in (
            "binary arithmetic",
            "modular arithmetic",
            "bitwise operations",
            "integer overflow",
        ):
            with self.subTest(topic=topic):
                self.assertIn(topic, text)

        for relationship in (
            "place value",
            "carry",
            "base 2",
            "congruence",
            "modulus",
            "remainder",
            "residue class",
            "and",
            "or",
            "xor",
            "not",
            "left shift",
            "right shift",
            "mask",
            "fixed-width",
            "two's complement",
            "checked arithmetic",
            "wrapping arithmetic",
            "saturating arithmetic",
        ):
            with self.subTest(relationship=relationship):
                self.assertIn(relationship, text)

    def test_task_010_record_has_worked_calculations_and_relationships(self):
        text = self.read_record()

        for calculation in (
            "1011₂ + 0110₂ = 10001₂",
            "1101₂ - 0110₂ = 0111₂",
            "13 mod 5 = 3",
            "29 ≡ 5 (mod 12)",
            "1100 AND 1010 = 1000",
            "1100 OR 1010 = 1110",
            "1100 XOR 1010 = 0110",
            "8 << 2 = 32",
            "32 >> 3 = 4",
            "127 + 1 = -128",
            "2⁶³ − 1 + 1",
        ):
            with self.subTest(calculation=calculation):
                self.assertIn(calculation.lower(), text)

        for relationship in (
            "binary arithmetic is positional arithmetic",
            "modular arithmetic groups integers",
            "bitwise operations act on representation bits",
            "overflow is a range failure",
            "bitwise and is not logical and",
            "modular arithmetic explains wrapping",
        ):
            with self.subTest(relationship=relationship):
                self.assertIn(relationship, text)

        self.assertIn("```text", text)
        self.assertIn("binary-carry diagram", text)
        self.assertIn("bit-mask diagram", text)
        self.assertIn("overflow-boundary diagram", text)

    def test_task_010_record_has_misconceptions_checks_and_matrix(self):
        text = self.read_record()

        self.assertIn("common mistakes and misconceptions", text)
        for misconception in (
            "bitwise and logical and are the same",
            "modulo is always the same as a programming-language remainder",
            "left shift is always multiplication by two",
            "only addition can overflow",
            "unsigned overflow is automatically an error",
            "overflow means the mathematical result is wrong",
        ):
            with self.subTest(misconception=misconception):
                self.assertIn(misconception, text)

        self.assertIn("knowledge-check questions and answers", text)
        for answer in (
            "**answer:** 17",
            "**answer:** 3",
            "**answer:** 1000₂",
            "**answer:** 32",
            "**answer:** a range error",
            "**answer:** checked arithmetic",
        ):
            with self.subTest(answer=answer):
                self.assertIn(answer.lower(), text)
        self.assertIn("evidence coverage matrix", text)

    def test_task_010_record_has_bounded_evidence_and_honest_boundaries(self):
        text = self.read_record()

        for evidence in (
            "**status:** `verified`",
            "python -m unittest tests.test_learning_task_10 -v",
            "python -m unittest tests.test_roadmap_audit -v",
            "python scripts/generate_task_audit.py",
            "exactly 770 records",
            "git diff --check",
            "bounded reproducible evidence",
            "temporary stage 0",
            "reference evaluator",
            "not compiler implementation",
            "task 11 remains `not_started`",
            "task 812 remains `completed_out_of_sequence`",
        ):
            with self.subTest(evidence=evidence):
                self.assertIn(evidence.lower(), text)

        self.assertNotIn("status: not_started", text)


if __name__ == "__main__":
    unittest.main()
