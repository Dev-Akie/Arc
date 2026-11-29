# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import json
import unittest
from pathlib import Path

from scripts.validate_toolchain_lock import validate_toolchain_lock


ROOT = Path(__file__).resolve().parents[1]


class ToolchainLockValidatorTests(unittest.TestCase):
    def test_declared_bootstrap_lock_is_valid_but_reports_native_blocker(self):
        lock = json.loads((ROOT / "docs" / "toolchain-lock.json").read_text(encoding="utf-8"))

        report = validate_toolchain_lock(lock)

        self.assertTrue(report["lock_valid"])
        self.assertEqual(report["bootstrap"]["version"], "3.13.17")
        self.assertEqual(report["host_tools"]["status"], "pinned")
        self.assertGreaterEqual(report["host_tools"]["count"], 6)
        self.assertEqual(report["native"]["status"], "blocked")
        self.assertEqual(
            report["native"]["reason"],
            "The current Windows host has no verified x86-64 Linux/ELF assembler-linker path.",
        )

    def test_validator_rejects_a_missing_bootstrap_pin(self):
        lock = {
            "schema": "arc-toolchain-lock-v1",
            "bootstrap": {"language": "Python", "version": None},
            "native_backend": {"status": "not_available_on_current_host"},
        }

        report = validate_toolchain_lock(lock)

        self.assertFalse(report["lock_valid"])
        self.assertIn("bootstrap.version", report["errors"])


if __name__ == "__main__":
    unittest.main()
