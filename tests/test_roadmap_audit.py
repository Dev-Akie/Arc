from __future__ import annotations

import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class RoadmapAuditTests(unittest.TestCase):
    def test_individual_tasks_1_to_770_are_present_with_exact_definitions(self):
        document = json.loads((ROOT / "docs" / "task-audit-1-770.json").read_text(encoding="utf-8"))

        self.assertEqual(document["schema"], "arc-global-task-audit-v2")
        self.assertEqual(document["task_count"], 770)
        records = document["records"]
        self.assertEqual([record["task"] for record in records], list(range(1, 771)))
        self.assertEqual(
            records[0]["definition"],
            "Learn binary, hexadecimal, bits, bytes, signed numbers, unsigned numbers, and two's-complement representation.",
        )
        self.assertEqual(records[-1]["task"], 770)
        for record in records:
            self.assertTrue(record["definition"])
            self.assertTrue(record["spec_source"].startswith("Arc.md:"))
            self.assertIn(record["status"], document["status_vocabulary"])
            self.assertTrue(record["evidence"])

    def test_part_xl_audit_preserves_the_out_of_sequence_cfg_status(self):
        text = (ROOT / "docs" / "task-audit-771-812.md").read_text(encoding="utf-8")

        self.assertIn("| 784 | Pin compiler, linker, backend, and build-tool versions. | `partially_implemented`", text)
        self.assertIn("| 791 | Implement the canonical source-file loader and encoding validation. | `implemented_not_verified`", text)
        self.assertIn("| 812 | Implement MIR construction with explicit control-flow blocks and terminators. | `completed_out_of_sequence`", text)
        self.assertIn("does not satisfy, supersede, or justify skipping", text)


if __name__ == "__main__":
    unittest.main()
