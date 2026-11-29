# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LEARNING = ROOT / "docs" / "learning"


class Task7LinkingAndExecutableInspectionTests(unittest.TestCase):
    TASK_DEFINITION = (
        "Learn the difference between static linking and dynamic linking, and "
        "inspect a native executable on the chosen host."
    )

    def read_record(self) -> str:
        return (
            LEARNING / "task-007-linking-and-executable-foundations.md"
        ).read_text(encoding="utf-8").lower()

    def test_task_007_record_covers_exact_definition_and_linking_topics(self):
        text = self.read_record()

        self.assertIn(self.TASK_DEFINITION.lower(), text)
        for topic in (
            "static linking",
            "dynamic linking",
            "relocatable object file",
            "symbol resolution",
            "static library",
            "dynamic library",
            "relocation",
            "loader",
        ):
            with self.subTest(topic=topic):
                self.assertIn(topic, text)

        for relationship in (
            "object files",
            "symbol table",
            "link time",
            "load time",
            "import table",
            "dependency",
        ):
            with self.subTest(relationship=relationship):
                self.assertIn(relationship, text)

    def test_task_007_record_has_tradeoffs_examples_and_diagrams(self):
        text = self.read_record()

        self.assertIn("trade-offs", text)
        self.assertIn("practical examples", text)
        self.assertIn("```text", text)
        for example in (
            "hello.o",
            "libmath.a",
            "libc.so.6",
            "gcc -static",
            "ldd",
            "readelf -d",
        ):
            with self.subTest(example=example):
                self.assertIn(example, text)

        self.assertIn("common mistakes and misconceptions", text)
        for misconception in (
            "static linking copies every byte of every library",
            "dynamic linking means there is no link step",
            "the loader compiles the program",
            "a dll is always statically linked",
        ):
            with self.subTest(misconception=misconception):
                self.assertIn(misconception, text)

    def test_task_007_record_has_answered_checks_and_coverage_evidence(self):
        text = self.read_record()

        self.assertIn("knowledge-check questions and answers", text)
        self.assertIn("evidence coverage matrix", text)
        for answer in (
            "**answer:** static linking",
            "**answer:** dynamic linking",
            "**answer:** the linker",
            "**answer:** the loader",
            "**answer:** a relocation",
        ):
            with self.subTest(answer=answer):
                self.assertIn(answer, text)

    def test_task_007_record_preserves_honest_windows_inspection_boundary(self):
        text = self.read_record()

        for evidence in (
            "status: verified",
            "chosen host",
            "windows is the chosen host",
            "satisfies task 7",
            "c:\\windows\\system32\\where.exe",
            "pe32+",
            "machine=0x8664",
            "x86-64/amd64",
            "import_directory_rva",
            "msvcrt.dll",
            "kernel32.dll",
            "linux/elf",
            "not linux/elf evidence",
            "not installed",
            "future tasks 17/18",
        ):
            with self.subTest(evidence=evidence):
                self.assertIn(evidence, text)

        self.assertNotIn("status: partially_implemented", text)
        self.assertIn("not an x86-64 linux elf executable", text)
        self.assertIn("not evidence that arc can produce a native executable", text)


if __name__ == "__main__":
    unittest.main()
