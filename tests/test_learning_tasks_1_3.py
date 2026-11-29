# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LEARNING = ROOT / "docs" / "learning"


def twos_complement_encode(value: int, width: int) -> int:
    return value if value >= 0 else (1 << width) + value


def twos_complement_decode(pattern: int, width: int) -> int:
    sign_bit = 1 << (width - 1)
    return pattern - (1 << width) if pattern & sign_bit else pattern


class FoundationalLearningTaskTests(unittest.TestCase):
    def test_task_001_record_and_worked_representations(self):
        text = (LEARNING / "task-001-binary-and-integer-representation.md").read_text(encoding="utf-8")

        self.assertIn("Learn binary, hexadecimal, bits, bytes, signed numbers, unsigned numbers,", text)
        self.assertIn("two's-complement representation", text)
        self.assertIn("45 decimal = 0b101101 = 0x2D", text)
        self.assertIn("0xB7", text)
        self.assertIn("11110011", text)
        self.assertIn("Verification questions and answers", text)

        self.assertEqual(int("101101", 2), 45)
        self.assertEqual(int("B7", 16), 183)
        self.assertEqual(twos_complement_encode(-13, 8), 0b11110011)
        self.assertEqual(twos_complement_decode(0b11110011, 8), -13)
        self.assertEqual(twos_complement_decode(0b11111111, 8), -1)
        self.assertEqual(twos_complement_decode(0b10000000, 8), -128)

    def test_task_002_record_covers_each_required_cpu_memory_component(self):
        text = (LEARNING / "task-002-cpu-and-memory-foundations.md").read_text(encoding="utf-8").lower()

        self.assertIn("learn how cpu registers", text)
        for term in ("registers", "arithmetic logic unit", "instruction set", "memory bus", "caches", "ram"):
            with self.subTest(term=term):
                self.assertIn(term, text)
        for concept in ("temporal locality", "spatial locality", "load", "add", "store"):
            with self.subTest(concept=concept):
                self.assertIn(concept, text)

    def test_task_003_record_distinguishes_all_required_artifacts(self):
        text = (LEARNING / "task-003-code-to-process-artifacts.md").read_text(encoding="utf-8").lower()

        self.assertIn("learn the difference between source code", text)
        for term in ("source code", "assembly", "machine code", "object file", "executable file", "library", "process"):
            with self.subTest(term=term):
                self.assertIn(term, text)
        self.assertIn("operating-system loader", text)
        self.assertIn("static library", text)
        self.assertIn("dynamic", text)
        self.assertIn("shared library", text)


if __name__ == "__main__":
    unittest.main()
