# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LEARNING = ROOT / "docs" / "learning"


class Task4MemoryFoundationsTests(unittest.TestCase):
    TASK_DEFINITION = (
        "Learn stack memory, heap memory, virtual memory, address spaces, "
        "pages, alignment, and memory protection."
    )

    def read_record(self) -> str:
        return (LEARNING / "task-004-memory-foundations.md").read_text(encoding="utf-8").lower()

    def test_task_004_record_covers_the_exact_definition_and_all_topics(self):
        text = self.read_record()

        self.assertIn(self.TASK_DEFINITION.lower(), text)
        for topic in (
            "stack memory",
            "heap memory",
            "virtual memory",
            "address spaces",
            "memory pages",
            "memory alignment",
            "memory protection",
        ):
            with self.subTest(topic=topic):
                self.assertIn(topic, text)

        for relationship in (
            "stack versus heap",
            "virtual address",
            "page table",
            "physical frame",
            "page fault",
            "guard page",
        ):
            with self.subTest(relationship=relationship):
                self.assertIn(relationship, text)

    def test_task_004_record_has_diagram_examples_and_misconceptions(self):
        text = self.read_record()

        self.assertIn("process virtual address space", text)
        self.assertIn("```text", text)
        for example in (
            "recursive calls",
            "dynamic array",
            "0x1004",
            "read-write",
            "non-executable",
        ):
            with self.subTest(example=example):
                self.assertIn(example, text)
        self.assertIn("common mistakes and misconceptions", text)
        self.assertIn("the stack always grows downward", text)
        self.assertIn("heap is physically one contiguous region", text)

    def test_task_004_record_has_answered_checks_and_coverage_evidence(self):
        text = self.read_record()

        self.assertIn("knowledge-check questions and answers", text)
        self.assertIn("evidence coverage matrix", text)
        for answer in (
            "**answer:** stack storage is normally reclaimed",
            "**answer:** it translates a virtual page number",
            "**answer:** alignment means the address",
            "**answer:** its protection flags",
        ):
            with self.subTest(answer=answer):
                self.assertIn(answer, text)


if __name__ == "__main__":
    unittest.main()
