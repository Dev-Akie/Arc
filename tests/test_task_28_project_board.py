# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import json
import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class Task28ProjectBoardTests(unittest.TestCase):
    def setUp(self) -> None:
        self.board_path = ROOT / "docs" / "project-board.json"
        self.markdown_path = ROOT / "docs" / "project-board.md"

    def test_authoritative_definition_is_preserved(self):
        arc = (ROOT / "Arc.md").read_text(encoding="utf-8")
        self.assertIn(
            "28. Create a project board with all phases and task IDs from this roadmap; "
            "do not track the whole project as one issue.",
            arc,
        )

    def test_task_record_preserves_scope_and_boundary(self):
        record = ROOT / "docs" / "task-028-project-board.md"
        self.assertTrue(record.is_file())
        text = record.read_text(encoding="utf-8").lower()
        for phrase in (
            "28. create a project board",
            "64 roadmap phases",
            "860 task ids",
            "separate card",
            "repository-controlled",
            "no external github projects board",
            "status after verification: `verified`",
        ):
            self.assertIn(phrase, text, phrase)

    def test_board_contains_every_phase_and_global_task_id(self):
        self.assertTrue(self.board_path.is_file())
        board = json.loads(self.board_path.read_text(encoding="utf-8"))
        self.assertEqual(board["schema"], "arc-project-board-v1")
        self.assertEqual(board["source"], "Arc.md")
        self.assertEqual(board["board_scope"], "repository-controlled")
        self.assertFalse(board["external_hosted_board_claim"])
        self.assertEqual(board["phase_count"], 64)
        self.assertEqual(board["task_count"], 860)
        self.assertEqual(len(board["phases"]), 64)

        tasks = [task for phase in board["phases"] for task in phase["tasks"]]
        self.assertEqual([task["id"] for task in tasks], list(range(1, 861)))
        self.assertTrue(all(task["definition"].strip() for task in tasks))
        for phase in board["phases"]:
            self.assertGreater(phase["task_count"], 0)
            self.assertEqual(phase["task_count"], len(phase["tasks"]))
            self.assertEqual(phase["task_start"], phase["tasks"][0]["id"])
            self.assertEqual(phase["task_end"], phase["tasks"][-1]["id"])

    def test_board_definitions_match_authoritative_records(self):
        board = json.loads(self.board_path.read_text(encoding="utf-8"))
        audit = json.loads((ROOT / "docs" / "task-audit-1-770.json").read_text(encoding="utf-8"))
        audited = {record["task"]: record["definition"] for record in audit["records"]}
        arc = (ROOT / "Arc.md").read_text(encoding="utf-8")

        tasks = [task for phase in board["phases"] for task in phase["tasks"]]
        for task in tasks:
            with self.subTest(task=task["id"]):
                if task["id"] <= 770:
                    self.assertEqual(task["definition"], audited[task["id"]])
                else:
                    matches = re.findall(
                        rf"(?m)^{task['id']}\.\s+(.+)$",
                        arc,
                    )
                    self.assertEqual(matches, [task["definition"]])

    def test_board_markdown_exposes_phase_lanes_and_task_cards(self):
        self.assertTrue(self.markdown_path.is_file())
        text = self.markdown_path.read_text(encoding="utf-8")
        self.assertIn("# Arc project board", text)
        self.assertIn("all 64 roadmap phases", text)
        self.assertIn("No external hosted project board is claimed", text)
        self.assertEqual(len(re.findall(r"^## Phase [A-Z]+ —", text, re.MULTILINE)), 64)
        self.assertEqual(len(re.findall(r"^### Task \d+: ", text, re.MULTILINE)), 860)
        self.assertIn("### Task 1: ", text)
        self.assertIn("### Task 860: ", text)


if __name__ == "__main__":
    unittest.main()
