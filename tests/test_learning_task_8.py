# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LEARNING = ROOT / "docs" / "learning"


class Task8TerminalFilesystemProcessFoundationsTests(unittest.TestCase):
    TASK_DEFINITION = (
        "Learn basic terminal use, filesystem paths, permissions, processes, "
        "and shell pipelines."
    )

    def read_record(self) -> str:
        return (
            LEARNING / "task-008-terminal-filesystem-process-foundations.md"
        ).read_text(encoding="utf-8").lower()

    def test_task_008_record_covers_exact_definition_and_all_required_topics(self):
        text = self.read_record()

        self.assertIn(self.TASK_DEFINITION.lower(), text)
        for topic in (
            "terminal use",
            "filesystem paths",
            "permissions",
            "processes",
            "shell pipelines",
        ):
            with self.subTest(topic=topic):
                self.assertIn(topic, text)

        for relationship in (
            "current working directory",
            "absolute path",
            "relative path",
            "parent directory",
            "process id",
            "standard input",
            "standard output",
            "standard error",
            "pipe",
            "producer",
            "consumer",
        ):
            with self.subTest(relationship=relationship):
                self.assertIn(relationship, text)

    def test_task_008_record_has_windows_posix_examples_and_comparisons(self):
        text = self.read_record()

        for example in (
            "get-location",
            "set-location",
            "get-childitem",
            "resolve-path",
            "get-acl",
            "get-process",
            "stop-process",
            "get-content",
            "select-string",
            "get-childitem -recurse | where-object",
            "pwd",
            "cd",
            "ls",
            "chmod",
            "ps",
            "kill",
            "cat",
            "grep",
            "find",
        ):
            with self.subTest(example=example):
                self.assertIn(example, text)

        for comparison in (
            "windows/powershell",
            "posix",
            "powershell objects",
            "newline-delimited text",
            "windows acl",
            "mode bits",
        ):
            with self.subTest(comparison=comparison):
                self.assertIn(comparison, text)

    def test_task_008_record_has_diagrams_mistakes_checks_and_matrix(self):
        text = self.read_record()

        self.assertIn("```text", text)
        self.assertIn("terminal-to-process diagram", text)
        self.assertIn("pipeline diagram", text)
        self.assertIn("common mistakes and misconceptions", text)
        for misconception in (
            "a relative path always starts at the script's directory",
            "read permission means a file can be executed",
            "a process is the same thing as a program file",
            "a pipe stores output permanently",
            "sudo is a windows command",
        ):
            with self.subTest(misconception=misconception):
                self.assertIn(misconception, text)

        self.assertIn("knowledge-check questions and answers", text)
        for answer in (
            "**answer:** the current working directory",
            "**answer:** an access-control decision",
            "**answer:** a running process",
            "**answer:** the pipe connects",
            "**answer:** powershell passes objects",
        ):
            with self.subTest(answer=answer):
                self.assertIn(answer, text)
        self.assertIn("evidence coverage matrix", text)

    def test_task_008_record_has_reproducible_evidence_and_honest_limits(self):
        text = self.read_record()

        for evidence in (
            "status: verified",
            "actual reproducible command/test evidence",
            "python -m unittest tests.test_learning_task_8 -v",
            "python -m unittest tests.test_roadmap_audit -v",
            "get-location",
            "get-process",
            "get-acl",
            "linux tools were not verified",
            "current host is windows",
            "not claim",
            "task 9",
        ):
            with self.subTest(evidence=evidence):
                self.assertIn(evidence, text)

        self.assertNotIn("status: not_started", text)


if __name__ == "__main__":
    unittest.main()
