# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class ToolchainConfigTests(unittest.TestCase):
    def test_toolchain_lock_discloses_bootstrap_and_unavailable_native_tools(self):
        lock = json.loads((ROOT / "docs" / "toolchain-lock.json").read_text(encoding="utf-8"))
        self.assertEqual(lock["schema"], "arc-toolchain-lock-v1")
        self.assertEqual(lock["bootstrap"]["language"], "Python")
        self.assertEqual(lock["bootstrap"]["version"], "3.13.17")
        self.assertEqual(lock["native_backend"]["status"], "not_available_on_current_host")
        self.assertTrue(lock["native_backend"]["required_for_tasks"])

    def test_target_config_keeps_host_and_native_target_distinct(self):
        target = json.loads((ROOT / "docs" / "target-config.json").read_text(encoding="utf-8"))
        self.assertEqual(target["schema"], "arc-target-config-v1")
        self.assertEqual(target["host"]["os"], "windows")
        self.assertEqual(target["first_native_target"]["architecture"], "x86_64")
        self.assertEqual(target["first_native_target"]["os"], "linux")
        self.assertEqual(target["first_native_target"]["abi"], "System V AMD64")
        self.assertFalse(target["first_native_target"]["available"])
        self.assertEqual(
            target["first_native_target"]["selection_source"],
            "Arc.md Part XL and decisions/0002-first-target.md",
        )


if __name__ == "__main__":
    unittest.main()
