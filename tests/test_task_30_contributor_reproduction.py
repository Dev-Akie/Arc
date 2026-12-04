# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
TASK_DEFINITION = (
    "Verify that a new contributor can clone the repository and reproduce all currently available checks "
    "without hidden local files."
)


def run(command: list[str], cwd: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(command, cwd=cwd, text=True, capture_output=True, check=False)


class Task30ContributorReproductionTests(unittest.TestCase):
    def test_authoritative_definition_and_record_are_exact(self):
        self.assertIn(f"30. {TASK_DEFINITION}", (ROOT / "Arc.md").read_text(encoding="utf-8"))
        record = ROOT / "docs" / "task-030-contributor-reproduction.md"
        self.assertTrue(record.is_file())
        text = record.read_text(encoding="utf-8")
        self.assertIn(TASK_DEFINITION, text)
        self.assertIn("https://github.com/Dev-Akie/Arc.git", text)
        report = ROOT / "docs" / "task-030-contributor-reproduction-report.json"
        if report.is_file():
            self.assertIn("Status: `verified`", text)
        else:
            self.assertIn("Current status: `implemented_not_verified`", text)

    def test_public_gate_declares_clone_modes_and_all_check_categories(self):
        gate = ROOT / "scripts" / "check_contributor_reproduction.py"
        self.assertTrue(gate.is_file())
        text = gate.read_text(encoding="utf-8")
        for marker in (
            "--source",
            "--remote",
            "git clone",
            "check_documentation_links.py",
            "build_stage0.py",
            "validate_toolchain_lock.py",
            "generate_task_audit.py",
            "check_reproducible_stage0.py",
            "check_clean_checkout_stage0.py",
            "generate_project_board.py",
            "tests.test_task_87_token_enum",
            "tests.test_task_88_whitespace_newlines",
            "tests.test_task_89_comments",
            "tests.test_task_90_identifiers_keywords",
            "tests.test_task_91_numeric_literals",
            "tests.test_task_92_string_literals",
            "tests.test_task_93_punctuation",
            "tests.test_task_94_operator_tokens",
            "tests.test_task_95_token_spans",
            "tests.test_task_96_token_snapshots",
            "tests.test_task_97_lexical_positive",
            "tests.test_task_98_lexical_negative",
            "tests.test_task_99_lexer_fuzz",
            "tests.test_task_101_tokenization_determinism",
            "tests.test_task_102_ast_node_types",
            "tests.test_task_103_ast_spans_and_ownership",
            "tests.test_task_104_primary_expressions",
            "tests.test_task_105_unary_expressions",
            "tests.test_task_106_binary_expressions",
            "tests.test_task_107_assignments",
            "tests.test_task_108_function_calls",
            "tests.test_task_109_variable_declarations",
            "tests.test_task_110_function_declarations",
            "tests.test_task_111_blocks_and_terminators",
            "tests.test_task_112_conditionals",
            "tests.test_task_113_switch_parsing",
            "tests.test_task_114_loop_parsing",
            "tests.test_task_115_control_transfer_parsing",
            "tests.test_task_116_parser_error_recovery",
            "docs/task-116-parser-error-recovery.md",
            "docs/task-116-parser-error-recovery.json",
            "decisions/0058-task-116-parser-error-recovery.md",
            "tests/test_task_116_parser_error_recovery.py",
            "tests.test_task_117_ast_debug_output",
            "docs/task-117-ast-debug-output.md",
            "docs/task-117-ast-debug-output.json",
            "decisions/0059-task-117-ast-debug-output.md",
            "tests/test_task_117_ast_debug_output.py",
            "clean_tree_after_checks",
        ):
            self.assertIn(marker, text)

    @unittest.skipIf(
        os.environ.get("ARC_CONTRIBUTOR_GATE") == "1"
        or os.environ.get("ARC_REPRODUCIBLE_CHECK") == "1",
        "the contributor gate owns its nested clean-clone invocation",
    )
    def test_gate_reproduces_from_a_clean_git_clone(self):
        with tempfile.TemporaryDirectory(prefix="arc-task30-source-") as temporary:
            source = Path(temporary) / "source"
            shutil.copytree(
                ROOT,
                source,
                ignore=shutil.ignore_patterns(".git", "__pycache__", "*.pyc"),
            )
            initialized = run(["git", "init", "-b", "main"], source)
            self.assertEqual(initialized.returncode, 0, initialized.stderr)
            self.assertEqual(run(["git", "config", "user.name", "Arc Task 30 Test"], source).returncode, 0)
            self.assertEqual(run(["git", "config", "user.email", "task30@example.invalid"], source).returncode, 0)
            self.assertEqual(run(["git", "add", "--all"], source).returncode, 0)
            committed = run(["git", "commit", "-m", "test: create task 30 source clone"], source)
            self.assertEqual(committed.returncode, 0, committed.stderr)

            environment = os.environ.copy()
            environment["ARC_CONTRIBUTOR_GATE"] = "1"
            result = subprocess.run(
                [sys.executable, str(ROOT / "scripts" / "check_contributor_reproduction.py"), "--source", str(source)],
                cwd=ROOT,
                env=environment,
                text=True,
                capture_output=True,
                check=False,
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            report = json.loads(result.stdout)
            self.assertEqual(report["clone_mode"], "local_git_clone")
            self.assertTrue(report["clean_git_clone"])
            self.assertTrue(report["clean_tree_after_checks"])
            self.assertTrue(report["all_checks_passed"])


if __name__ == "__main__":
    unittest.main()
