# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import json
import os
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LOCK_PATH = ROOT / "docs" / "toolchain-lock.json"
RECORD_PATH = ROOT / "docs" / "task-018-toolchain-and-bootstrap-tools.md"


class Task18ToolchainLockTests(unittest.TestCase):
    def test_authoritative_definition_is_preserved(self):
        arc = (ROOT / "Arc.md").read_text(encoding="utf-8")
        self.assertIn(
            "18. Install and pin the selected host compiler/toolchain, assembler, "
            "linker, debugger, build utilities, and test tools used only for bootstrapping.",
            arc,
        )

    def test_record_and_lock_exist_with_required_evidence(self):
        self.assertTrue(RECORD_PATH.is_file())
        record = RECORD_PATH.read_text(encoding="utf-8")
        for phrase in (
            "Task 18",
            "Python 3.13.17",
            "LLVM 23.1.6",
            "CMake 4.4.4",
            "Ninja 1.13.2",
            "x86-64 Linux/ELF",
            "WSL reports Linux is not installed",
            "temporary Stage 0",
            "reference evaluator",
            "self-hosting",
        ):
            self.assertIn(phrase, record)

        self.assertTrue(LOCK_PATH.is_file())
        lock = json.loads(LOCK_PATH.read_text(encoding="utf-8"))
        self.assertEqual(lock["schema"], "arc-toolchain-lock-v1")
        self.assertEqual(lock["bootstrap"]["version"], "3.13.17")
        self.assertEqual(
            lock["bootstrap"]["executable_path"],
            r"C:\Users\Administrator\AppData\Local\Programs\Python\Python313\python.exe",
        )

        required_roles = {
            "compiler/toolchain",
            "assembler",
            "linker",
            "debugger",
            "build utilities",
            "test tools",
        }
        host_tools = lock["host_tools"]
        self.assertTrue(host_tools)
        self.assertTrue(required_roles <= {tool["role"] for tool in host_tools})

        by_name = {tool["name"]: tool for tool in host_tools}
        self.assertEqual(by_name["clang"]["version"], "23.1.6")
        self.assertEqual(
            by_name["clang"]["executable_path"],
            r"C:\Program Files\LLVM\bin\clang.exe",
        )
        self.assertEqual(by_name["clang-integrated-assembler"]["version"], "23.1.6")
        self.assertEqual(by_name["ld.lld"]["version"], "23.1.6")
        self.assertEqual(by_name["lldb"]["version"], "23.1.6")
        self.assertEqual(by_name["cmake"]["version"], "4.4.4")
        self.assertEqual(by_name["ninja"]["version"], "1.13.2")
        self.assertEqual(by_name["python-unittest"]["version"], "3.13.17")

    def test_host_tools_do_not_claim_a_complete_native_target(self):
        lock = json.loads(LOCK_PATH.read_text(encoding="utf-8"))
        target = lock["first_native_target"]
        self.assertEqual(target["architecture"], "x86_64")
        self.assertEqual(target["os"], "linux")
        self.assertEqual(target["object_format"], "ELF")
        self.assertFalse(target["available"])
        self.assertFalse(target["complete_environment"])
        self.assertIn("WSL", target["missing_environment"][0])
        self.assertTrue(lock["host_tools_are_not_target_evidence"])
        self.assertEqual(
            lock["native_backend"]["status"],
            "not_available_on_current_host",
        )

    @unittest.skipUnless(
        os.name == "nt",
        "pinned host executables are verified on the selected Windows bootstrap host",
    )
    def test_pinned_host_executables_exist(self):
        lock = json.loads(LOCK_PATH.read_text(encoding="utf-8"))
        paths = [lock["bootstrap"]["executable_path"]]
        paths.extend(tool["executable_path"] for tool in lock["host_tools"])
        for path in sorted(set(paths)):
            self.assertTrue(Path(path).is_file(), path)


if __name__ == "__main__":
    unittest.main()
