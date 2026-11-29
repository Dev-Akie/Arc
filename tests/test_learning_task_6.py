# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LEARNING = ROOT / "docs" / "learning"


class Task6OperatingSystemFoundationsTests(unittest.TestCase):
    TASK_DEFINITION = (
        "Learn the role of an operating system, kernel, system calls, loaders, "
        "linkers, and runtime libraries."
    )

    def read_record(self) -> str:
        return (
            LEARNING / "task-006-operating-system-and-runtime-foundations.md"
        ).read_text(encoding="utf-8").lower()

    def test_task_006_record_covers_exact_definition_and_all_required_topics(self):
        text = self.read_record()

        self.assertIn(self.TASK_DEFINITION.lower(), text)
        for topic in (
            "operating system",
            "kernel",
            "system calls",
            "loaders",
            "linkers",
            "runtime libraries",
        ):
            with self.subTest(topic=topic):
                self.assertIn(topic, text)

        for relationship in (
            "user mode",
            "kernel mode",
            "system call boundary",
            "process isolation",
            "object file",
            "symbol resolution",
            "relocation",
            "entry point",
            "dynamic library",
            "standard library",
        ):
            with self.subTest(relationship=relationship):
                self.assertIn(relationship, text)

    def test_task_006_record_has_diagrams_examples_and_misconceptions(self):
        text = self.read_record()

        self.assertIn("program-to-process path", text)
        self.assertIn("```text", text)
        for example in (
            "openat",
            "read(0",
            "write(1",
            "hello.o",
            "ld",
            "libc",
            "relocation",
        ):
            with self.subTest(example=example):
                self.assertIn(example, text)

        self.assertIn("common mistakes and misconceptions", text)
        for misconception in (
            "the operating system is just the user interface",
            "a system call is an ordinary function call",
            "the linker runs every time the program starts",
            "a runtime library is the kernel",
        ):
            with self.subTest(misconception=misconception):
                self.assertIn(misconception, text)

    def test_task_006_record_has_answered_checks_and_coverage_evidence(self):
        text = self.read_record()

        self.assertIn("knowledge-check questions and answers", text)
        self.assertIn("evidence coverage matrix", text)
        for answer in (
            "**answer:** the operating system",
            "**answer:** a system call",
            "**answer:** a linker combines",
            "**answer:** a loader prepares",
            "**answer:** runtime libraries",
        ):
            with self.subTest(answer=answer):
                self.assertIn(answer, text)


if __name__ == "__main__":
    unittest.main()
