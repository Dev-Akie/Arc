# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class Task21AuditStatusTests(unittest.TestCase):
    def test_generated_audit_marks_task_21_verified(self) -> None:
        audit = json.loads(
            (ROOT / "docs" / "task-audit-1-770.json").read_text(encoding="utf-8")
        )
        record = next(item for item in audit["records"] if item["task"] == 21)
        self.assertEqual(record["status"], "verified")
        self.assertIn("decisions/0005-license-status.md", record["evidence"])
        self.assertIn("LICENSE", record["evidence"])
        self.assertIn("NOTICE", record["evidence"])
        self.assertEqual(record["limitation"], "")


if __name__ == "__main__":
    unittest.main()
