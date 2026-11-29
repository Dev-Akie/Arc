# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LEARNING = ROOT / "docs" / "learning"


class Task5ProcessFoundationsTests(unittest.TestCase):
    TASK_DEFINITION = (
        "Learn process startup, environment variables, arguments, standard input, "
        "standard output, standard error, and exit codes."
    )

    def read_record(self) -> str:
        return (LEARNING / "task-005-process-foundations.md").read_text(encoding="utf-8").lower()

    def test_task_005_record_covers_exact_definition_and_all_topics(self):
        text = self.read_record()

        self.assertIn(self.TASK_DEFINITION.lower(), text)
        for topic in (
            "process startup",
            "environment variables",
            "arguments",
            "standard input",
            "standard output",
            "standard error",
            "exit codes",
        ):
            with self.subTest(topic=topic):
                self.assertIn(topic, text)

        for relationship in (
            "operating system loader",
            "entry point",
            "argv",
            "stdin",
            "stdout",
            "stderr",
            "exit status",
            "parent process",
        ):
            with self.subTest(relationship=relationship):
                self.assertIn(relationship, text)

    def test_task_005_record_has_startup_stream_and_exit_examples(self):
        text = self.read_record()

        self.assertIn("process startup sequence", text)
        self.assertIn("```text", text)
        for example in (
            "argv[0]",
            "arc_mode",
            "echo input.txt",
            "42",
            "redirection",
            "pipeline",
        ):
            with self.subTest(example=example):
                self.assertIn(example, text)

        self.assertIn("common mistakes and misconceptions", text)
        self.assertIn("environment variables are a secure secret store", text)
        self.assertIn("stdout and stderr are interchangeable", text)

    def test_task_005_record_has_answered_checks_and_coverage_evidence(self):
        text = self.read_record()

        self.assertIn("knowledge-check questions and answers", text)
        self.assertIn("evidence coverage matrix", text)
        for answer in (
            "**answer:** the operating system",
            "**answer:** environment variables",
            "**answer:** stdin is the input stream",
            "**answer:** an exit code is",
        ):
            with self.subTest(answer=answer):
                self.assertIn(answer, text)


if __name__ == "__main__":
    unittest.main()
