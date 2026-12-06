# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SPEC = ROOT / "Arc.md"
OUTPUT = ROOT / "docs" / "task-audit-1-770.json"
TASK_11_RECORD = ROOT / "docs" / "learning" / "task-011-functions-recursion-induction-invariants-termination.md"
TASK_12_RECORD = ROOT / "docs" / "learning" / "task-012-data-structures.md"
TASK_13_RECORD = ROOT / "docs" / "learning" / "task-013-algorithm-analysis-complexity.md"
TASK_14_RECORD = ROOT / "docs" / "learning" / "task-014-algorithmic-techniques.md"
TASK_15_RECORD = ROOT / "docs" / "learning" / "task-015-concurrency-basics.md"
TASK_16_RECORD = ROOT / "docs" / "learning" / "task-016-floating-point-and-numerical-error.md"
TASK_17_RECORD = ROOT / "docs" / "task-017-host-and-target-selection.md"
TASK_18_RECORD = ROOT / "docs" / "task-018-toolchain-and-bootstrap-tools.md"
TASK_21_DECISION = ROOT / "decisions" / "0005-license-status.md"
TASK_21_LICENSE = ROOT / "LICENSE"
TASK_21_NOTICE = ROOT / "NOTICE"
TASK_22_DOCUMENTS = (
    ROOT / "CONTRIBUTING.md",
    ROOT / "CODE_OF_CONDUCT.md",
    ROOT / "SECURITY.md",
    ROOT / "SUPPORT.md",
    ROOT / "CHANGELOG.md",
)
TASK_23_DIRECTORIES = (
    "decisions",
    "spec",
    "compiler",
    "compiler/stage0",
    "compiler/frontend",
    "compiler/ast",
    "compiler/semantic",
    "compiler/ir",
    "compiler/backend",
    "compiler/linker",
    "runtime",
    "runtime/core",
    "runtime/memory",
    "runtime/platform",
    "stdlib",
    "stdlib/Core",
    "tools",
    "tools/arc-cli",
    "tools/formatter",
    "tools/test-runner",
    "tests",
    "tests/lexer",
    "tests/parser",
    "tests/compile-pass",
    "tests/compile-fail",
    "tests/runtime",
    "tests/integration",
    "tests/fuzz",
    "examples",
    "examples/hello",
    "docs",
    "scripts",
    "release",
)
TASK_26_RECORD = ROOT / "docs" / "task-026-ci-skeleton.md"
TASK_27_RECORD = ROOT / "docs" / "task-027-architecture-decisions.md"
TASK_28_BOARD_JSON = ROOT / "docs" / "project-board.json"
TASK_28_BOARD_MARKDOWN = ROOT / "docs" / "project-board.md"
TASK_28_RECORD = ROOT / "docs" / "task-028-project-board.md"
TASK_29_LOG = ROOT / "docs" / "roadmap-deviation-log.md"
TASK_29_RECORD = ROOT / "docs" / "task-029-decision-log.md"
TASK_30_GATE = ROOT / "scripts" / "check_contributor_reproduction.py"
TASK_30_RECORD = ROOT / "docs" / "task-030-contributor-reproduction.md"
TASK_30_REPORT = ROOT / "docs" / "task-030-contributor-reproduction-report.json"
TASK_32_RECORD = ROOT / "docs" / "task-032-source-encoding-and-newline-policy.md"
TASK_33_RECORD = ROOT / "docs" / "task-033-whitespace-comments-and-documentation.md"
TASK_35_RECORD = ROOT / "docs" / "task-035-identifier-policy.md"
TASK_36_RECORD = ROOT / "docs" / "task-036-string-and-unicode-policy.md"
TASK_37_RECORD = ROOT / "docs" / "task-037-numeric-literal-policy.md"
TASK_38_RECORD = ROOT / "docs" / "task-038-main-entry-and-exit-contract.md"
TASK_39_RECORD = ROOT / "docs" / "task-039-primitive-type-policy.md"
TASK_40_RECORD = ROOT / "docs" / "task-040-type-membership-decisions.md"
TASK_41_RECORD = ROOT / "docs" / "task-041-binding-policy.md"
TASK_42_RECORD = ROOT / "docs" / "task-042-type-annotation-policy.md"
TASK_43_RECORD = ROOT / "docs" / "task-043-operator-policy.md"
TASK_44_RECORD = ROOT / "docs" / "task-044-precedence-policy.md"
TASK_45_RECORD = ROOT / "docs" / "task-045-evaluation-order-policy.md"
TASK_47_RECORD = ROOT / "docs" / "task-047-numeric-semantics-policy.md"
TASK_48_RECORD = ROOT / "docs" / "task-048-floating-point-policy.md"
TASK_49_RECORD = ROOT / "docs" / "task-049-assignment-initialization-policy.md"
TASK_50_RECORD = ROOT / "docs" / "task-050-scope-visibility-policy.md"
TASK_51_RECORD = ROOT / "docs" / "task-051-block-syntax-policy.md"
TASK_51_SPEC = ROOT / "spec" / "block-policy.md"
TASK_52_RECORD = ROOT / "docs" / "task-052-conditional-policy.md"
TASK_52_SPEC = ROOT / "spec" / "control-flow-policy.md"
TASK_53_RECORD = ROOT / "docs" / "task-053-switch-policy.md"
TASK_54_RECORD = ROOT / "docs" / "task-054-loop-policy.md"
TASK_55_RECORD = ROOT / "docs" / "task-055-function-policy.md"
TASK_57_RECORD = ROOT / "docs" / "task-057-recursion-policy.md"
TASK_58_RECORD = ROOT / "docs" / "task-058-io-policy.md"
TASK_59_RECORD = ROOT / "docs" / "task-059-error-reporting-policy.md"
TASK_60_RECORD = ROOT / "docs" / "task-060-source-module-policy.md"
TASK_61_RECORD = ROOT / "docs" / "task-061-grammar.md"
TASK_62_RECORD = ROOT / "spec" / "lexical-rules.md"
TASK_63_RECORD = ROOT / "spec" / "type-system.md"
TASK_64_RECORD = ROOT / "docs" / "task-064-evaluation-order.md"
TASK_65_RECORD = ROOT / "docs" / "task-065-numeric-semantics.md"
TASK_66_RECORD = ROOT / "docs" / "task-066-runtime-semantics.md"
TASK_67_RECORD = ROOT / "docs" / "task-067-valid-fixtures.md"
TASK_68_RECORD = ROOT / "docs" / "task-068-invalid-fixtures.md"
TASK_69_RECORD = ROOT / "docs" / "task-069-precedence-associativity.md"
TASK_70_RECORD = ROOT / "docs" / "task-070-nested-fixtures.md"
TASK_71_RECORD = ROOT / "docs" / "task-071-language-decisions.md"
TASK_72_RECORD = ROOT / "docs" / "task-072-grammar-determinism.md"
TASK_73_RECORD = ROOT / "docs" / "task-073-edition-freeze.md"
TASK_74_RECORD = ROOT / "docs" / "task-074-bootstrap-choice.md"
TASK_75_RECORD = ROOT / "docs" / "task-075-stage0-toolchain.md"
TASK_76_RECORD = ROOT / "docs" / "task-076-stage0-arc-boundary.md"
TASK_77_RECORD = ROOT / "docs" / "task-077-stage0-project.md"
TASK_78_RECORD = ROOT / "docs" / "task-078-cli-arguments.md"
TASK_79_RECORD = ROOT / "docs" / "task-079-source-file-loading.md"
TASK_80_RECORD = ROOT / "docs" / "task-080-source-mapping.md"
TASK_81_RECORD = ROOT / "docs" / "task-081-diagnostics.md"
TASK_82_RECORD = ROOT / "docs" / "task-082-compiler-results.md"
TASK_83_RECORD = ROOT / "docs" / "task-083-compiler-config.md"
TASK_84_RECORD = ROOT / "docs" / "task-084-build-logs.md"
TASK_85_RECORD = ROOT / "docs" / "task-085-frontend-tests.md"
TASK_86_RECORD = ROOT / "docs" / "task-086-clean-checkout-build.md"
TASK_87_RECORD = ROOT / "docs" / "task-087-token-enum.md"
TASK_88_RECORD = ROOT / "docs" / "task-088-whitespace-newlines.md"
TASK_89_RECORD = ROOT / "docs" / "task-089-comments.md"
TASK_90_RECORD = ROOT / "docs" / "task-090-identifiers-keywords.md"
TASK_91_RECORD = ROOT / "docs" / "task-091-numeric-literals.md"
TASK_92_RECORD = ROOT / "docs" / "task-092-string-literals.md"
TASK_93_RECORD = ROOT / "docs" / "task-093-punctuation.md"
TASK_94_RECORD = ROOT / "docs" / "task-094-operator-tokens.md"
TASK_95_RECORD = ROOT / "docs" / "task-095-token-spans.md"
TASK_96_RECORD = ROOT / "docs" / "task-096-token-stream-snapshots.md"
TASK_97_RECORD = ROOT / "docs" / "task-097-lexical-positive-tests.md"
TASK_98_RECORD = ROOT / "docs" / "task-098-lexical-negative-tests.md"
TASK_99_RECORD = ROOT / "docs" / "task-099-lexer-fuzz.md"
TASK_101_RECORD = ROOT / "docs" / "task-101-tokenization-determinism.md"
TASK_102_RECORD = ROOT / "docs" / "task-102-ast-node-types.md"
TASK_103_RECORD = ROOT / "docs" / "task-103-ast-spans-and-ownership.md"
TASK_104_RECORD = ROOT / "docs" / "task-104-primary-expressions.md"
TASK_105_RECORD = ROOT / "docs" / "task-105-unary-expressions.md"
TASK_106_RECORD = ROOT / "docs" / "task-106-binary-expressions.md"
TASK_107_RECORD = ROOT / "docs" / "task-107-assignments.md"
TASK_108_RECORD = ROOT / "docs" / "task-108-function-calls.md"
TASK_109_RECORD = ROOT / "docs" / "task-109-variable-declarations.md"
TASK_110_RECORD = ROOT / "docs" / "task-110-function-declarations.md"


def verify_task_11_focused_tests() -> None:
    """Require the public Task 11 artifact test before publishing verification."""
    if not TASK_11_RECORD.is_file():
        raise RuntimeError(f"missing Task 11 learning record: {TASK_11_RECORD}")

    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_learning_task_11", "-q"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 11 cannot be marked verified until its focused tests pass\n"
            + details
        )


def verify_task_12_focused_tests() -> None:
    """Require the public Task 12 artifact test before publishing verification."""
    if not TASK_12_RECORD.is_file():
        raise RuntimeError(f"missing Task 12 learning record: {TASK_12_RECORD}")

    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_learning_task_12", "-q"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 12 cannot be marked verified until its focused tests pass\n"
            + details
        )


def verify_task_13_focused_tests() -> None:
    """Require the public Task 13 artifact test before publishing verification."""
    if not TASK_13_RECORD.is_file():
        raise RuntimeError(f"missing Task 13 learning record: {TASK_13_RECORD}")

    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_learning_task_13", "-q"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 13 cannot be marked verified until its focused tests pass\n"
            + details
        )


def verify_task_14_focused_tests() -> None:
    """Require the public Task 14 artifact test before publishing verification."""
    if not TASK_14_RECORD.is_file():
        raise RuntimeError(f"missing Task 14 learning record: {TASK_14_RECORD}")

    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_learning_task_14", "-q"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 14 cannot be marked verified until its focused tests pass\n"
            + details
        )


def verify_task_15_focused_tests() -> None:
    """Require the public Task 15 artifact test before publishing verification."""
    if not TASK_15_RECORD.is_file():
        raise RuntimeError(f"missing Task 15 learning record: {TASK_15_RECORD}")

    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_learning_task_15", "-q"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 15 cannot be marked verified until its focused tests pass\n"
            + details
        )


def verify_task_16_focused_tests() -> None:
    """Require the public Task 16 artifact test before publishing verification."""
    if not TASK_16_RECORD.is_file():
        raise RuntimeError(f"missing Task 16 learning record: {TASK_16_RECORD}")

    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_learning_task_16", "-q"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 16 cannot be marked verified until its focused tests pass\n"
            + details
        )


def verify_task_17_focused_tests() -> None:
    """Require the public Task 17 selection artifact test before verification."""
    if not TASK_17_RECORD.is_file():
        raise RuntimeError(f"missing Task 17 host/target record: {TASK_17_RECORD}")

    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_17_host_target_selection", "-q"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 17 cannot be marked verified until its focused tests pass\n"
            + details
        )


def verify_task_18_focused_tests() -> None:
    """Require the public Task 18 toolchain-lock tests before verification."""
    if not TASK_18_RECORD.is_file():
        raise RuntimeError(f"missing Task 18 toolchain record: {TASK_18_RECORD}")

    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_18_toolchain_lock", "-q"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 18 cannot be marked verified until its focused tests pass\n"
            + details
        )


def verify_task_21_focused_tests() -> None:
    """Require the adopted-license artifact tests before publishing verification."""
    for path in (TASK_21_DECISION, TASK_21_LICENSE, TASK_21_NOTICE):
        if not path.is_file():
            raise RuntimeError(f"missing Task 21 licensing artifact: {path}")

    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_21_license_comparison", "-q"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 21 cannot be marked verified until its focused artifact tests pass\n"
            + details
        )


def verify_task_22_focused_tests() -> None:
    """Require all five governance/support documents and their focused tests."""
    missing = [path for path in TASK_22_DOCUMENTS if not path.is_file()]
    if missing:
        raise RuntimeError(
            "Task 22 cannot be marked verified while documents are missing: "
            + ", ".join(str(path) for path in missing)
        )

    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_22_governance_docs", "-q"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 22 cannot be marked verified until its focused documentation tests pass\n"
            + details
        )


def verify_task_23_focused_tests() -> None:
    """Require the complete Section 196 structure and README test."""
    missing = []
    for relative in TASK_23_DIRECTORIES:
        directory = ROOT / relative
        if not directory.is_dir():
            missing.append(relative)
        elif not (directory / "README.md").is_file():
            missing.append(f"{relative}/README.md")
    if missing:
        raise RuntimeError(
            "Task 23 cannot be marked verified while Section 196 paths are missing: "
            + ", ".join(missing)
        )

    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_23_repository_structure", "-q"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 23 cannot be marked verified until its focused structure tests pass\n"
            + details
        )


def verify_task_25_focused_tests() -> None:
    """Require the repository-controlled Task 25 artifacts to be tested."""
    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_25_governance_configuration", "-q"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 25 local governance artifacts cannot be recorded until their focused tests pass\n"
            + details
        )


def verify_task_26_focused_tests() -> None:
    """Require the corrected workflow evidence and focused Task 26 tests."""
    if not TASK_26_RECORD.is_file():
        raise RuntimeError(f"missing Task 26 CI record: {TASK_26_RECORD}")

    text = TASK_26_RECORD.read_text(encoding="utf-8").lower()
    for phrase in ("current status: `verified`", "46253632805", "stage0"):
        if phrase not in text:
            raise RuntimeError(
                "Task 26 cannot be marked verified until its record contains "
                f"{phrase!r}"
            )

    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_26_ci_skeleton", "-q"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 26 cannot be marked verified until its focused tests pass\n"
            + details
        )


def verify_task_27_focused_tests() -> None:
    """Require the six Task 27 decision scopes and their public tests."""
    if not TASK_27_RECORD.is_file():
        raise RuntimeError(f"missing Task 27 architecture record: {TASK_27_RECORD}")

    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_27_architecture_decisions", "-q"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 27 cannot be recorded until its focused architecture tests pass\n"
            + details
        )


def verify_task_28_focused_tests() -> None:
    """Require the complete repository-controlled roadmap board and its tests."""
    for path in (TASK_28_RECORD, TASK_28_BOARD_JSON, TASK_28_BOARD_MARKDOWN):
        if not path.is_file():
            raise RuntimeError(f"missing Task 28 project-board artifact: {path}")

    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_28_project_board", "-q"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 28 cannot be recorded until its focused project-board tests pass\n"
            + details
        )


def verify_task_29_focused_tests() -> None:
    """Require the canonical deviation log and its public tests."""
    for path in (TASK_29_LOG, TASK_29_RECORD):
        if not path.is_file():
            raise RuntimeError(f"missing Task 29 decision-log artifact: {path}")

    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_29_decision_log", "-q"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 29 cannot be recorded until its focused decision-log tests pass\n"
            + details
        )


def verify_task_30_focused_tests() -> None:
    """Require the clean-clone contributor gate and its public artifact tests."""
    for path in (TASK_30_GATE, TASK_30_RECORD):
        if not path.is_file():
            raise RuntimeError(f"missing Task 30 contributor-reproduction artifact: {path}")

    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_30_contributor_reproduction", "-q"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 30 cannot be recorded until its focused contributor-reproduction tests pass\n"
            + details
        )


def verify_task_32_focused_tests() -> None:
    """Require the frozen source-policy artifact and its public tests."""
    if not TASK_32_RECORD.is_file():
        raise RuntimeError(f"missing Task 32 source-policy record: {TASK_32_RECORD}")

    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "unittest",
            "tests.test_task_32_source_policy",
            "tests.test_source_loader",
            "-q",
        ],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 32 cannot be recorded until its source-policy tests pass\n"
            + details
        )


def verify_task_33_focused_tests() -> None:
    """Require the frozen whitespace/comment policy and its public tests."""
    if not TASK_33_RECORD.is_file():
        raise RuntimeError(f"missing Task 33 lexical-policy record: {TASK_33_RECORD}")

    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "unittest",
            "tests.test_task_33_lexical_policy",
            "tests.test_compiler",
            "-q",
        ],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 33 cannot be recorded until its lexical-policy tests pass\n"
            + details
        )


def verify_task_35_focused_tests() -> None:
    """Require the frozen identifier/keyword policy and its public tests."""
    if not TASK_35_RECORD.is_file():
        raise RuntimeError(f"missing Task 35 identifier-policy record: {TASK_35_RECORD}")

    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "unittest",
            "tests.test_task_35_identifier_policy",
            "tests.test_compiler",
            "-q",
        ],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 35 cannot be recorded until its identifier-policy tests pass\n"
            + details
        )


def verify_task_36_focused_tests() -> None:
    """Require the frozen string/Unicode policy and its implementation tests."""
    if not TASK_36_RECORD.is_file():
        raise RuntimeError(f"missing Task 36 string-policy record: {TASK_36_RECORD}")

    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "unittest",
            "tests.test_task_36_string_policy",
            "tests.test_compiler",
            "tests.test_ir",
            "-q",
        ],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 36 cannot be marked verified until its string/Unicode tests pass\n"
            + details
        )


def verify_task_37_focused_tests() -> None:
    """Require the frozen numeric-literal policy and implementation tests."""
    if not TASK_37_RECORD.is_file():
        raise RuntimeError(f"missing Task 37 numeric-policy record: {TASK_37_RECORD}")

    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "unittest",
            "tests.test_task_37_numeric_policy",
            "tests.test_compiler",
            "tests.test_ir",
            "-q",
        ],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 37 cannot be marked verified until its numeric-policy tests pass\n"
            + details
        )


def verify_task_38_focused_tests() -> None:
    """Require the exact main signature and process-status contract tests."""
    if not TASK_38_RECORD.is_file():
        raise RuntimeError(f"missing Task 38 main-contract record: {TASK_38_RECORD}")

    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "unittest",
            "tests.test_task_38_main_contract",
            "tests.test_compiler",
            "tests.test_cli",
            "-q",
        ],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 38 cannot be marked verified until its main-contract tests pass\n"
            + details
        )


def verify_task_39_focused_tests() -> None:
    """Require the frozen primitive inventory and front-end type checks."""
    if not TASK_39_RECORD.is_file():
        raise RuntimeError(f"missing Task 39 primitive-type record: {TASK_39_RECORD}")

    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "unittest",
            "tests.test_task_39_primitive_types",
            "tests.test_compiler",
            "tests.test_ir",
            "-q",
        ],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 39 cannot be marked verified until its primitive-type tests pass\n"
            + details
        )


def verify_task_40_focused_tests() -> None:
    """Require the explicit type-membership decisions and boundary tests."""
    if not TASK_40_RECORD.is_file():
        raise RuntimeError(f"missing Task 40 type-membership record: {TASK_40_RECORD}")

    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "unittest",
            "tests.test_task_40_type_membership",
            "tests.test_compiler",
            "tests.test_ir",
            "-q",
        ],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 40 cannot be marked verified until its type-membership tests pass\n"
            + details
        )


def verify_task_41_focused_tests() -> None:
    """Require the frozen binding policy and executable binding tests."""
    if not TASK_41_RECORD.is_file():
        raise RuntimeError(f"missing Task 41 binding-policy record: {TASK_41_RECORD}")

    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "unittest",
            "tests.test_task_41_binding_policy",
            "tests.test_compiler",
            "tests.test_ir",
            "-q",
        ],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 41 cannot be marked verified until its binding-policy tests pass\n"
            + details
        )


def verify_task_42_focused_tests() -> None:
    """Require the frozen annotation/inference policy and executable tests."""
    if not TASK_42_RECORD.is_file():
        raise RuntimeError(f"missing Task 42 type-annotation record: {TASK_42_RECORD}")

    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "unittest",
            "tests.test_task_42_type_annotation_policy",
            "tests.test_compiler",
            "tests.test_ir",
            "-q",
        ],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 42 cannot be marked verified until its annotation/inference tests pass\n"
            + details
        )


def verify_task_43_focused_tests() -> None:
    """Require the frozen operator policy and executable operator tests."""
    if not TASK_43_RECORD.is_file():
        raise RuntimeError(f"missing Task 43 operator-policy record: {TASK_43_RECORD}")

    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "unittest",
            "tests.test_task_43_operator_policy",
            "tests.test_compiler",
            "tests.test_ir",
            "-q",
        ],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 43 cannot be marked verified until its operator-policy tests pass\n"
            + details
        )


def verify_task_44_focused_tests() -> None:
    """Require the complete precedence table and parser-alignment tests."""
    if not TASK_44_RECORD.is_file():
        raise RuntimeError(f"missing Task 44 precedence-policy record: {TASK_44_RECORD}")

    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "unittest",
            "tests.test_task_44_precedence_policy",
            "tests.test_compiler",
            "tests.test_ir",
            "-q",
        ],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 44 cannot be marked verified until its precedence-policy tests pass\n"
            + details
        )


def verify_task_45_focused_tests() -> None:
    """Require the exact evaluation-order record and observable order tests."""
    if not TASK_45_RECORD.is_file():
        raise RuntimeError(f"missing Task 45 evaluation-order record: {TASK_45_RECORD}")

    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "unittest",
            "tests.test_task_45_evaluation_order",
            "tests.test_compiler",
            "tests.test_ir",
            "-q",
        ],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 45 cannot be marked verified until its evaluation-order tests pass\n"
            + details
        )


def verify_task_47_focused_tests() -> None:
    """Require the exact integer arithmetic policy and executable edge tests."""
    if not TASK_47_RECORD.is_file():
        raise RuntimeError(f"missing Task 47 numeric-semantics record: {TASK_47_RECORD}")

    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "unittest",
            "tests.test_task_47_numeric_semantics",
            "tests.test_compiler",
            "tests.test_ir",
            "-q",
        ],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 47 cannot be marked verified until its integer-semantics tests pass\n"
            + details
        )


def verify_task_48_focused_tests() -> None:
    """Require the frozen floating-point policy and executable edge tests."""
    if not TASK_48_RECORD.is_file():
        raise RuntimeError(f"missing Task 48 floating-point record: {TASK_48_RECORD}")

    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "unittest",
            "tests.test_task_48_floating_semantics",
            "tests.test_compiler",
            "tests.test_ir",
            "-q",
        ],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 48 cannot be marked verified until its floating-point tests pass\n"
            + details
        )


def verify_task_49_focused_tests() -> None:
    """Require the assignment/lvalue policy and initialization edge tests."""
    if not TASK_49_RECORD.is_file():
        raise RuntimeError(f"missing Task 49 assignment record: {TASK_49_RECORD}")

    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "unittest",
            "tests.test_task_49_assignment_initialization",
            "tests.test_compiler",
            "tests.test_ir",
            "-q",
        ],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 49 cannot be marked verified until its assignment and initialization tests pass\n"
            + details
        )


def verify_task_50_focused_tests() -> None:
    """Require the scope/visibility policy and lookup-order edge tests."""
    if not TASK_50_RECORD.is_file():
        raise RuntimeError(f"missing Task 50 scope record: {TASK_50_RECORD}")

    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "unittest",
            "tests.test_task_50_scope_visibility",
            "tests.test_compiler",
            "tests.test_ir",
            "-q",
        ],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 50 cannot be marked verified until its scope and name-resolution tests pass\n"
            + details
        )


def verify_task_51_focused_tests() -> None:
    """Require the block-syntax policy and nested-block edge tests."""
    for path in (TASK_51_RECORD, TASK_51_SPEC):
        if not path.is_file():
            raise RuntimeError(f"missing Task 51 block artifact: {path}")

    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "unittest",
            "tests.test_task_51_block_syntax",
            "tests.test_compiler",
            "tests.test_ir",
            "-q",
        ],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 51 cannot be marked verified until its block-syntax and nested-block tests pass\n"
            + details
        )


def verify_task_52_focused_tests() -> None:
    """Require the conditional policy and branch-boundary edge tests."""
    for path in (TASK_52_RECORD, TASK_52_SPEC):
        if not path.is_file():
            raise RuntimeError(f"missing Task 52 conditional artifact: {path}")

    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "unittest",
            "tests.test_task_52_conditionals",
            "tests.test_compiler",
            "tests.test_ir",
            "-q",
        ],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 52 cannot be marked verified until its conditional tests pass\n"
            + details
        )


def verify_task_53_focused_tests() -> None:
    """Require the switch policy and matching/fall-through edge tests."""
    if not TASK_53_RECORD.is_file():
        raise RuntimeError(f"missing Task 53 switch record: {TASK_53_RECORD}")

    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "unittest",
            "tests.test_task_53_switch_policy",
            "tests.test_compiler",
            "tests.test_ir",
            "-q",
        ],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 53 cannot be marked verified until its switch tests pass\n"
            + details
        )


def verify_task_54_focused_tests() -> None:
    """Require the loop policy and exact-boundary edge tests."""
    if not TASK_54_RECORD.is_file():
        raise RuntimeError(f"missing Task 54 loop record: {TASK_54_RECORD}")

    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "unittest",
            "tests.test_task_54_loops",
            "tests.test_compiler",
            "tests.test_ir",
            "-q",
        ],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 54 cannot be marked verified until its loop tests pass\n"
            + details
        )


def verify_task_55_focused_tests() -> None:
    """Require the function policy and declaration/call/return edge tests."""
    if not TASK_55_RECORD.is_file():
        raise RuntimeError(f"missing Task 55 function record: {TASK_55_RECORD}")

    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "unittest",
            "tests.test_task_55_functions",
            "tests.test_compiler",
            "tests.test_ir",
            "-q",
        ],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 55 cannot be marked verified until its function tests pass\n"
            + details
        )


def verify_task_57_focused_tests() -> None:
    """Require the recursion and bounded stack-exhaustion evidence tests."""
    if not TASK_57_RECORD.is_file():
        raise RuntimeError(f"missing Task 57 recursion record: {TASK_57_RECORD}")

    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_57_recursion_policy", "-q"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 57 cannot be marked verified until its recursion tests pass\n"
            + details
        )


def verify_task_58_focused_tests() -> None:
    """Require the frozen output/input policy and evaluator error tests."""
    if not TASK_58_RECORD.is_file():
        raise RuntimeError(f"missing Task 58 I/O record: {TASK_58_RECORD}")

    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "unittest",
            "tests.test_task_58_io_policy",
            "tests.test_compiler",
            "tests.test_ir",
            "-q",
        ],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 58 cannot be marked verified until its I/O tests pass\n"
            + details
        )


def verify_task_59_focused_tests() -> None:
    """Require the compile/runtime distinction and CLI reporting tests."""
    if not TASK_59_RECORD.is_file():
        raise RuntimeError(f"missing Task 59 error-reporting record: {TASK_59_RECORD}")

    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "unittest",
            "tests.test_task_59_error_reporting",
            "tests.test_cli",
            "tests.test_source_loader",
            "tests.test_task_38_main_contract",
            "-q",
        ],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 59 cannot be marked verified until its error-reporting tests pass\n"
            + details
        )


def verify_task_60_focused_tests() -> None:
    """Require the one-source-unit and multi-path rejection evidence."""
    if not TASK_60_RECORD.is_file():
        raise RuntimeError(f"missing Task 60 source-module record: {TASK_60_RECORD}")

    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "unittest",
            "tests.test_task_60_source_module_policy",
            "tests.test_cli",
            "tests.test_source_loader",
            "-q",
        ],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 60 cannot be marked verified until its source-module tests pass\n"
            + details
        )


def verify_task_61_focused_tests() -> None:
    """Require the complete Arc 0.1 grammar and parser regression evidence."""
    if not TASK_61_RECORD.is_file():
        raise RuntimeError(f"missing Task 61 grammar record: {TASK_61_RECORD}")

    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "unittest",
            "tests.test_task_61_grammar",
            "tests.test_compiler",
            "tests.test_ir",
            "-q",
        ],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 61 cannot be marked verified until its grammar/parser tests pass\n"
            + details
        )


def verify_task_62_focused_tests() -> None:
    """Require the complete lexical token artifact and lexer policy regressions."""
    if not TASK_62_RECORD.is_file():
        raise RuntimeError(f"missing Task 62 lexical-rules artifact: {TASK_62_RECORD}")

    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "unittest",
            "tests.test_task_62_lexical_rules",
            "tests.test_task_33_lexical_policy",
            "tests.test_task_35_identifier_policy",
            "tests.test_task_37_numeric_policy",
            "-q",
        ],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 62 cannot be marked verified until its lexical tests pass\n"
            + details
        )


def verify_task_63_focused_tests() -> None:
    """Require the complete type-system artifact and semantic regressions."""
    if not TASK_63_RECORD.is_file():
        raise RuntimeError(f"missing Task 63 type-system artifact: {TASK_63_RECORD}")

    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "unittest",
            "tests.test_task_63_type_system",
            "tests.test_task_39_primitive_types",
            "tests.test_task_40_type_membership",
            "tests.test_task_42_type_annotation_policy",
            "tests.test_task_47_numeric_semantics",
            "tests.test_task_48_floating_semantics",
            "-q",
        ],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 63 cannot be marked verified until its type-system tests pass\n"
            + details
        )


def verify_task_64_focused_tests() -> None:
    """Require the complete precedence/sequencing artifact and behavior tests."""
    if not TASK_64_RECORD.is_file():
        raise RuntimeError(f"missing Task 64 evaluation-order record: {TASK_64_RECORD}")

    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "unittest",
            "tests.test_task_64_evaluation_order",
            "tests.test_task_44_precedence_policy",
            "tests.test_task_45_evaluation_order",
            "tests.test_compiler",
            "tests.test_ir",
            "-q",
        ],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 64 cannot be marked verified until its evaluation-order tests pass\n"
            + details
        )


def verify_task_65_focused_tests() -> None:
    """Require the consolidated fixed-width and floating-point numeric gate."""
    if not TASK_65_RECORD.is_file():
        raise RuntimeError(f"missing Task 65 numeric-semantics record: {TASK_65_RECORD}")

    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "unittest",
            "tests.test_task_65_numeric_semantics",
            "tests.test_task_47_numeric_semantics",
            "tests.test_task_48_floating_semantics",
            "tests.test_task_39_primitive_types",
            "tests.test_task_63_type_system",
            "tests.test_compiler",
            "tests.test_ir",
            "-q",
        ],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 65 cannot be marked verified until its numeric-semantics tests pass\n"
            + details
        )


def verify_task_66_focused_tests() -> None:
    """Require the consolidated startup/output/status/failure runtime gate."""
    if not TASK_66_RECORD.is_file():
        raise RuntimeError(f"missing Task 66 runtime-semantics record: {TASK_66_RECORD}")

    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "unittest",
            "tests.test_task_66_runtime_semantics",
            "tests.test_task_38_main_contract",
            "tests.test_task_57_recursion_policy",
            "tests.test_task_58_io_policy",
            "tests.test_task_59_error_reporting",
            "tests.test_cli",
            "tests.test_compiler",
            "tests.test_ir",
            "-q",
        ],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 66 cannot be marked verified until its runtime-semantics tests pass\n"
            + details
        )


def verify_task_67_focused_tests() -> None:
    """Require the complete valid-fixture inventory and grammar coverage gate."""
    if not TASK_67_RECORD.is_file():
        raise RuntimeError(f"missing Task 67 valid-fixtures record: {TASK_67_RECORD}")

    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "unittest",
            "tests.test_task_67_valid_fixtures",
            "tests.test_task_61_grammar",
            "tests.test_compiler",
            "-q",
        ],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 67 cannot be marked verified until its valid-fixture tests pass\n"
            + details
        )


def verify_task_68_focused_tests() -> None:
    """Require the exact negative-fixture diagnostic and span gate."""
    if not TASK_68_RECORD.is_file():
        raise RuntimeError(f"missing Task 68 invalid-fixtures record: {TASK_68_RECORD}")

    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "unittest",
            "tests.test_task_68_invalid_fixtures",
            "tests.test_task_33_lexical_policy",
            "tests.test_compiler",
            "-q",
        ],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 68 cannot be marked verified until its invalid-fixture tests pass\n"
            + details
        )


def task_68_record_is_verified() -> bool:
    """Require the evidence record to be promoted only after final gates."""
    try:
        text = TASK_68_RECORD.read_text(encoding="utf-8")
    except OSError:
        return False
    return "Status: verified" in text


def verify_task_69_focused_tests() -> None:
    """Require the complete precedence/associativity matrix gate."""
    if not TASK_69_RECORD.is_file():
        raise RuntimeError(f"missing Task 69 precedence-associativity record: {TASK_69_RECORD}")

    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "unittest",
            "tests.test_task_69_precedence_associativity",
            "tests.test_task_44_precedence_policy",
            "tests.test_task_64_evaluation_order",
            "-q",
        ],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 69 cannot be promoted until its precedence/associativity tests pass\n"
            + details
        )


def task_69_record_is_verified() -> bool:
    """Require the evidence record to be promoted only after final gates."""
    try:
        text = TASK_69_RECORD.read_text(encoding="utf-8")
    except OSError:
        return False
    return "Status: verified" in text


def verify_task_70_focused_tests() -> None:
    """Require every nested Task 70 fixture to compile, run, and lower."""
    if not TASK_70_RECORD.is_file():
        raise RuntimeError(f"missing Task 70 nested-fixtures record: {TASK_70_RECORD}")

    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_70_nested_fixtures", "-q"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 70 cannot be promoted until its nested-fixture tests pass\n"
            + details
        )


def task_70_record_is_verified() -> bool:
    """Require the evidence record to be promoted only after final gates."""
    try:
        text = TASK_70_RECORD.read_text(encoding="utf-8")
    except OSError:
        return False
    return "Status: verified" in text


def verify_task_71_focused_tests() -> None:
    """Require the complete Task 71 decision-ledger coverage test."""
    if not TASK_71_RECORD.is_file():
        raise RuntimeError(f"missing Task 71 language-decision record: {TASK_71_RECORD}")

    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_71_language_decisions", "-q"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 71 cannot be promoted until its language-decision tests pass\n"
            + details
        )


def task_71_record_is_verified() -> bool:
    """Require the Task 71 record to be promoted only after final gates."""
    try:
        text = TASK_71_RECORD.read_text(encoding="utf-8")
    except OSError:
        return False
    return "Status: verified" in text


def verify_task_72_focused_tests() -> None:
    """Require the grammar review and parser determinism gate."""
    if not TASK_72_RECORD.is_file():
        raise RuntimeError(f"missing Task 72 grammar-determinism record: {TASK_72_RECORD}")

    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_72_grammar_determinism", "-q"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 72 cannot be promoted until its grammar-determinism tests pass\n"
            + details
        )


def task_72_record_is_verified() -> bool:
    """Require the Task 72 review record to be explicitly promoted."""
    try:
        text = TASK_72_RECORD.read_text(encoding="utf-8")
    except OSError:
        return False
    return "Status: verified" in text


def verify_task_73_focused_tests() -> None:
    """Require the Arc 0.1 edition-freeze manifest and rejection gate."""
    if not TASK_73_RECORD.is_file():
        raise RuntimeError(f"missing Task 73 edition-freeze record: {TASK_73_RECORD}")

    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_73_edition_freeze", "-q"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 73 cannot be promoted until its edition-freeze tests pass\n"
            + details
        )


def task_73_record_is_verified() -> bool:
    """Require the Task 73 freeze record to be explicitly promoted."""
    try:
        text = TASK_73_RECORD.read_text(encoding="utf-8")
    except OSError:
        return False
    return any(line.strip() == "Status: verified" for line in text.splitlines())


def verify_task_74_focused_tests() -> None:
    """Require the explicit bootstrap-choice decision and boundary tests."""
    if not TASK_74_RECORD.is_file():
        raise RuntimeError(f"missing Task 74 bootstrap-choice record: {TASK_74_RECORD}")

    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_74_bootstrap_choice", "-q"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 74 cannot be promoted until its bootstrap-choice tests pass\n"
            + details
        )


def task_74_record_is_verified() -> bool:
    """Require the Task 74 bootstrap-choice record to be explicitly promoted."""
    try:
        text = TASK_74_RECORD.read_text(encoding="utf-8")
    except OSError:
        return False
    return any(line.strip() == "Status: verified" for line in text.splitlines())


def verify_task_75_focused_tests() -> None:
    """Require the pinned Stage 0 toolchain record and procedure tests."""
    if not TASK_75_RECORD.is_file():
        raise RuntimeError(f"missing Task 75 Stage 0 toolchain record: {TASK_75_RECORD}")

    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_75_toolchain_pin", "-q"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 75 cannot be promoted until its Stage 0 toolchain tests pass\n"
            + details
        )


def task_75_record_is_verified() -> bool:
    """Require the Task 75 toolchain record to be explicitly promoted."""
    try:
        text = TASK_75_RECORD.read_text(encoding="utf-8")
    except OSError:
        return False
    return any(line.strip() == "Status: verified" for line in text.splitlines())


def verify_task_76_focused_tests() -> None:
    """Require the Stage 0/Arc boundary record and prohibition tests."""
    if not TASK_76_RECORD.is_file():
        raise RuntimeError(f"missing Task 76 Stage 0/Arc boundary record: {TASK_76_RECORD}")

    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_76_stage0_arc_boundary", "-q"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 76 cannot be promoted until its Stage 0/Arc boundary tests pass\n"
            + details
        )


def task_76_record_is_verified() -> bool:
    """Require the Task 76 boundary record to be explicitly promoted."""
    try:
        text = TASK_76_RECORD.read_text(encoding="utf-8")
    except OSError:
        return False
    return any(line.strip() == "Status: verified" for line in text.splitlines())


def verify_task_77_focused_tests() -> None:
    """Require the Stage 0 project/build-script artifact tests."""
    if not TASK_77_RECORD.is_file():
        raise RuntimeError(f"missing Task 77 Stage 0 project record: {TASK_77_RECORD}")

    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_77_stage0_project", "-q"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 77 cannot be promoted until its Stage 0 project tests pass\n"
            + details
        )


def task_77_record_is_verified() -> bool:
    """Require the Task 77 project record to be explicitly promoted."""
    try:
        text = TASK_77_RECORD.read_text(encoding="utf-8")
    except OSError:
        return False
    return any(line.strip() == "Status: verified" for line in text.splitlines())


def verify_task_78_focused_tests() -> None:
    """Require the public CLI argument-contract tests."""
    if not TASK_78_RECORD.is_file():
        raise RuntimeError(f"missing Task 78 CLI argument record: {TASK_78_RECORD}")

    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_78_cli_arguments", "-q"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 78 cannot be promoted until its CLI argument tests pass\n"
            + details
        )


def task_78_record_is_verified() -> bool:
    """Require the Task 78 CLI record to be explicitly promoted."""
    try:
        text = TASK_78_RECORD.read_text(encoding="utf-8")
    except OSError:
        return False
    return any(line.strip() == "Status: verified" for line in text.splitlines())


def verify_task_79_focused_tests() -> None:
    """Require the public source-file-loading acceptance tests."""
    if not TASK_79_RECORD.is_file():
        raise RuntimeError(f"missing Task 79 source-file-loading record: {TASK_79_RECORD}")

    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_79_source_file_loading", "-q"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 79 cannot be promoted until its source-file-loading tests pass\n"
            + details
        )


def task_79_record_is_verified() -> bool:
    """Require the Task 79 source-file-loading record to be promoted explicitly."""
    try:
        text = TASK_79_RECORD.read_text(encoding="utf-8")
    except OSError:
        return False
    return any(line.strip() == "Status: verified" for line in text.splitlines())


def verify_task_80_focused_tests() -> None:
    """Require the public source-mapping acceptance tests."""
    if not TASK_80_RECORD.is_file():
        raise RuntimeError(f"missing Task 80 source-mapping record: {TASK_80_RECORD}")

    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_80_source_mapping", "-q"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 80 cannot be promoted until its source-mapping tests pass\n"
            + details
        )


def task_80_record_is_verified() -> bool:
    """Require the Task 80 source-mapping record to be promoted explicitly."""
    try:
        text = TASK_80_RECORD.read_text(encoding="utf-8")
    except OSError:
        return False
    return any(line.strip() == "Status: verified" for line in text.splitlines())


def verify_task_81_focused_tests() -> None:
    """Require the public diagnostic-contract acceptance tests."""
    if not TASK_81_RECORD.is_file():
        raise RuntimeError(f"missing Task 81 diagnostics record: {TASK_81_RECORD}")

    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_81_diagnostics", "-q"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 81 cannot be promoted until its diagnostic tests pass\n"
            + details
        )


def task_81_record_is_verified() -> bool:
    """Require the Task 81 diagnostic record to be promoted explicitly."""
    try:
        text = TASK_81_RECORD.read_text(encoding="utf-8")
    except OSError:
        return False
    return any(line.strip() == "Status: verified" for line in text.splitlines())


def verify_task_82_focused_tests() -> None:
    """Require the public compiler-result/error acceptance tests."""
    if not TASK_82_RECORD.is_file():
        raise RuntimeError(f"missing Task 82 compiler-result record: {TASK_82_RECORD}")

    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_82_compiler_results", "-q"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 82 cannot be promoted until its compiler-result tests pass\n"
            + details
        )


def task_82_record_is_verified() -> bool:
    """Require the Task 82 compiler-result record to be promoted explicitly."""
    try:
        text = TASK_82_RECORD.read_text(encoding="utf-8")
    except OSError:
        return False
    return any(line.strip() == "Status: verified" for line in text.splitlines())


def verify_task_83_focused_tests() -> None:
    """Require the public compiler-configuration acceptance tests."""
    if not TASK_83_RECORD.is_file():
        raise RuntimeError(f"missing Task 83 compiler-configuration record: {TASK_83_RECORD}")

    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_83_compiler_config", "-q"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 83 cannot be promoted until its compiler-configuration tests pass\n"
            + details
        )


def task_83_record_is_verified() -> bool:
    """Require the Task 83 compiler-configuration record to be promoted explicitly."""
    try:
        text = TASK_83_RECORD.read_text(encoding="utf-8")
    except OSError:
        return False
    return any(line.strip() == "Status: verified" for line in text.splitlines())


def verify_task_84_focused_tests() -> None:
    """Require the public deterministic-build-log acceptance tests."""
    if not TASK_84_RECORD.is_file():
        raise RuntimeError(f"missing Task 84 build-log record: {TASK_84_RECORD}")

    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_84_build_logs", "-q"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 84 cannot be promoted until its deterministic-build-log tests pass\n"
            + details
        )


def task_84_record_is_verified() -> bool:
    """Require the Task 84 record to be promoted explicitly."""
    try:
        text = TASK_84_RECORD.read_text(encoding="utf-8")
    except OSError:
        return False
    return any(line.strip() == "Status: verified" for line in text.splitlines())


def verify_task_85_focused_tests() -> None:
    """Require the public front-end unit-test acceptance suite."""
    if not TASK_85_RECORD.is_file():
        raise RuntimeError(f"missing Task 85 front-end test record: {TASK_85_RECORD}")

    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_85_frontend_tests", "-q"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 85 cannot be promoted until its front-end test suite passes\n"
            + details
        )


def task_85_record_is_verified() -> bool:
    """Require the Task 85 record to be promoted explicitly."""
    try:
        text = TASK_85_RECORD.read_text(encoding="utf-8")
    except OSError:
        return False
    return any(line.strip() == "Status: verified" for line in text.splitlines())


def verify_task_86_focused_tests() -> None:
    """Require the Task 86 clean-checkout build acceptance test."""
    if not TASK_86_RECORD.is_file():
        raise RuntimeError(f"missing Task 86 clean-checkout record: {TASK_86_RECORD}")

    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_86_clean_checkout", "-q"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 86 cannot be promoted until its clean-checkout build test passes\n"
            + details
        )


def task_86_record_is_verified() -> bool:
    """Require the Task 86 record to be promoted explicitly."""
    try:
        text = TASK_86_RECORD.read_text(encoding="utf-8")
    except OSError:
        return False
    return any(line.strip() == "Status: verified" for line in text.splitlines())


def verify_task_87_focused_tests() -> None:
    """Require the Task 87 complete-token-enum acceptance test."""
    if not TASK_87_RECORD.is_file():
        raise RuntimeError(f"missing Task 87 token-enum record: {TASK_87_RECORD}")

    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_87_token_enum", "-q"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 87 cannot be promoted until its token-enum contract passes\n"
            + details
        )


def task_87_record_is_verified() -> bool:
    """Require the Task 87 record to be promoted explicitly."""
    try:
        text = TASK_87_RECORD.read_text(encoding="utf-8")
    except OSError:
        return False
    return any(line.strip() == "Status: verified" for line in text.splitlines())


def verify_task_88_focused_tests() -> None:
    """Require the Task 88 whitespace/newline acceptance test."""
    if not TASK_88_RECORD.is_file():
        raise RuntimeError(f"missing Task 88 whitespace/newline record: {TASK_88_RECORD}")

    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_88_whitespace_newlines", "-q"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 88 cannot be promoted until its whitespace/newline contract passes\n"
            + details
        )


def task_88_record_is_verified() -> bool:
    """Require the Task 88 record to be promoted explicitly."""
    try:
        text = TASK_88_RECORD.read_text(encoding="utf-8")
    except OSError:
        return False
    return any(line.strip() == "Status: verified" for line in text.splitlines())


def verify_task_89_focused_tests() -> None:
    """Require the Task 89 single-line/block-comment acceptance test."""
    if not TASK_89_RECORD.is_file():
        raise RuntimeError(f"missing Task 89 comment-scanning record: {TASK_89_RECORD}")

    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_89_comments", "-q"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 89 cannot be promoted until its comment-scanning contract passes\n"
            + details
        )


def task_89_record_is_verified() -> bool:
    """Require the Task 89 record to be promoted explicitly."""
    try:
        text = TASK_89_RECORD.read_text(encoding="utf-8")
    except OSError:
        return False
    return any(line.strip() == "Status: verified" for line in text.splitlines())


def verify_task_90_focused_tests() -> None:
    """Require the Task 90 identifier/keyword acceptance test."""
    if not TASK_90_RECORD.is_file():
        raise RuntimeError(f"missing Task 90 identifier/keyword record: {TASK_90_RECORD}")

    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_90_identifiers_keywords", "-q"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 90 cannot be promoted until its identifier/keyword contract passes\n"
            + details
        )


def task_90_record_is_verified() -> bool:
    """Require the Task 90 record to be promoted explicitly."""
    try:
        text = TASK_90_RECORD.read_text(encoding="utf-8")
    except OSError:
        return False
    return any(line.strip() == "Status: verified" for line in text.splitlines())


def verify_task_91_focused_tests() -> None:
    """Require the Task 91 numeric-literal acceptance test."""
    if not TASK_91_RECORD.is_file():
        raise RuntimeError(f"missing Task 91 numeric-literal record: {TASK_91_RECORD}")

    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_91_numeric_literals", "-q"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 91 cannot be promoted until its numeric-literal contract passes\n"
            + details
        )


def task_91_record_is_verified() -> bool:
    """Require the Task 91 record to be promoted explicitly."""
    try:
        text = TASK_91_RECORD.read_text(encoding="utf-8")
    except OSError:
        return False
    return any(line.strip() == "Status: verified" for line in text.splitlines())


def verify_task_92_focused_tests() -> None:
    """Require the Task 92 string-literal acceptance test."""
    if not TASK_92_RECORD.is_file():
        raise RuntimeError(f"missing Task 92 string-literal record: {TASK_92_RECORD}")

    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_92_string_literals", "-q"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 92 cannot be promoted until its string-literal contract passes\n"
            + details
        )


def task_92_record_is_verified() -> bool:
    """Require the Task 92 record to be promoted explicitly."""
    try:
        text = TASK_92_RECORD.read_text(encoding="utf-8")
    except OSError:
        return False
    return any(line.strip() == "Status: verified" for line in text.splitlines())


def verify_task_93_focused_tests() -> None:
    """Require the Task 93 punctuation acceptance test."""
    if not TASK_93_RECORD.is_file():
        raise RuntimeError(f"missing Task 93 punctuation record: {TASK_93_RECORD}")

    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_93_punctuation", "-q"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 93 cannot be promoted until its punctuation contract passes\n"
            + details
        )


def task_93_record_is_verified() -> bool:
    """Require the Task 93 record to be promoted explicitly."""
    try:
        text = TASK_93_RECORD.read_text(encoding="utf-8")
    except OSError:
        return False
    return any(line.strip() == "Status: verified" for line in text.splitlines())


def verify_task_94_focused_tests() -> None:
    """Require the Task 94 operator-token acceptance test."""
    if not TASK_94_RECORD.is_file():
        raise RuntimeError(f"missing Task 94 operator-token record: {TASK_94_RECORD}")

    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_94_operator_tokens", "-q"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 94 cannot be promoted until its operator-token contract passes\n"
            + details
        )


def task_94_record_is_verified() -> bool:
    """Require the Task 94 record to be promoted explicitly."""
    try:
        text = TASK_94_RECORD.read_text(encoding="utf-8")
    except OSError:
        return False
    return any(line.strip() == "Status: verified" for line in text.splitlines())


def verify_task_95_focused_tests() -> None:
    """Require the Task 95 token-span acceptance test."""
    if not TASK_95_RECORD.is_file():
        raise RuntimeError(f"missing Task 95 token-span record: {TASK_95_RECORD}")

    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_95_token_spans", "-q"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 95 cannot be promoted until its token-span contract passes\n"
            + details
        )


def task_95_record_is_verified() -> bool:
    """Require the Task 95 record to be promoted explicitly."""
    try:
        text = TASK_95_RECORD.read_text(encoding="utf-8")
    except OSError:
        return False
    return any(line.strip() == "Status: verified" for line in text.splitlines())


def verify_task_96_focused_tests() -> None:
    """Require the Task 96 token-snapshot acceptance test."""
    if not TASK_96_RECORD.is_file():
        raise RuntimeError(f"missing Task 96 token-snapshot record: {TASK_96_RECORD}")

    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_96_token_snapshots", "-q"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 96 cannot be promoted until its token-snapshot contract passes\n"
            + details
        )


def task_96_record_is_verified() -> bool:
    """Require the Task 96 record to be promoted explicitly."""
    try:
        text = TASK_96_RECORD.read_text(encoding="utf-8")
    except OSError:
        return False
    return any(line.strip() == "Status: verified" for line in text.splitlines())


def verify_task_97_focused_tests() -> None:
    """Require the Task 97 positive lexical corpus acceptance test."""
    if not TASK_97_RECORD.is_file():
        raise RuntimeError(f"missing Task 97 positive lexical record: {TASK_97_RECORD}")

    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_97_lexical_positive", "-q"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 97 cannot be promoted until its positive lexical corpus passes\n"
            + details
        )


def task_97_record_is_verified() -> bool:
    """Require the Task 97 record to be promoted explicitly."""
    try:
        text = TASK_97_RECORD.read_text(encoding="utf-8")
    except OSError:
        return False
    return any(line.strip() == "Status: verified" for line in text.splitlines())


def verify_task_98_focused_tests() -> None:
    """Require the Task 98 negative lexical corpus acceptance test."""
    if not TASK_98_RECORD.is_file():
        raise RuntimeError(f"missing Task 98 negative lexical record: {TASK_98_RECORD}")

    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_98_lexical_negative", "-q"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 98 cannot be promoted until its negative lexical corpus passes\n"
            + details
        )


def task_98_record_is_verified() -> bool:
    """Require the Task 98 record to be promoted explicitly."""
    try:
        text = TASK_98_RECORD.read_text(encoding="utf-8")
    except OSError:
        return False
    return any(line.strip() == "Status: verified" for line in text.splitlines())


def verify_task_99_focused_tests() -> None:
    """Require the bounded lexer-fuzz acceptance test."""
    if not TASK_99_RECORD.is_file():
        raise RuntimeError(f"missing Task 99 lexer-fuzz record: {TASK_99_RECORD}")

    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_99_lexer_fuzz", "-q"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 99 cannot be promoted until its bounded lexer-fuzz contract passes\n"
            + details
        )


def task_99_record_is_verified() -> bool:
    """Require the Task 99 record to be promoted explicitly."""
    try:
        text = TASK_99_RECORD.read_text(encoding="utf-8")
    except OSError:
        return False
    return any(line.strip() == "Status: verified" for line in text.splitlines())


def verify_task_101_focused_tests() -> None:
    """Require the complete fixture-corpus determinism contract."""
    if not TASK_101_RECORD.is_file():
        raise RuntimeError(f"missing Task 101 tokenization-determinism record: {TASK_101_RECORD}")

    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_101_tokenization_determinism", "-q"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 101 cannot be promoted until its fixture-corpus determinism contract passes\n"
            + details
        )


def task_101_record_is_verified() -> bool:
    """Require the Task 101 record to be promoted explicitly."""
    try:
        text = TASK_101_RECORD.read_text(encoding="utf-8")
    except OSError:
        return False
    return any(line.strip() == "Status: verified" for line in text.splitlines())


def verify_task_102_focused_tests() -> None:
    """Require the public Task 102 AST taxonomy contract."""
    if not TASK_102_RECORD.is_file():
        raise RuntimeError(f"missing Task 102 AST node-type record: {TASK_102_RECORD}")

    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_102_ast_node_types", "-q"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 102 cannot be promoted until its AST node-type contract passes\n"
            + details
        )


def task_102_record_is_verified() -> bool:
    """Require the Task 102 record to be promoted explicitly."""
    try:
        text = TASK_102_RECORD.read_text(encoding="utf-8")
    except OSError:
        return False
    return any(line.strip() == "Status: verified" for line in text.splitlines())


def verify_task_103_focused_tests() -> None:
    """Require the public Task 103 AST span/ownership contract."""
    if not TASK_103_RECORD.is_file():
        raise RuntimeError(f"missing Task 103 AST span/ownership record: {TASK_103_RECORD}")

    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_103_ast_spans_and_ownership", "-q"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 103 cannot be promoted until its AST span/ownership contract passes\n"
            + details
        )


def task_103_record_is_verified() -> bool:
    """Require the Task 103 record to be promoted explicitly."""
    try:
        text = TASK_103_RECORD.read_text(encoding="utf-8")
    except OSError:
        return False
    return any(line.strip() == "Status: verified" for line in text.splitlines())


def verify_task_104_focused_tests() -> None:
    """Require the public Task 104 primary-expression contract."""
    if not TASK_104_RECORD.is_file():
        raise RuntimeError(f"missing Task 104 primary-expression record: {TASK_104_RECORD}")

    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_104_primary_expressions", "-q"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 104 cannot be promoted until its primary-expression contract passes\n"
            + details
        )


def task_104_record_is_verified() -> bool:
    """Require the Task 104 record to be promoted explicitly."""
    try:
        text = TASK_104_RECORD.read_text(encoding="utf-8")
    except OSError:
        return False
    return any(line.strip() == "Status: verified" for line in text.splitlines())


def verify_task_105_focused_tests() -> None:
    """Require the public Task 105 unary-expression contract."""
    if not TASK_105_RECORD.is_file():
        raise RuntimeError(f"missing Task 105 unary-expression record: {TASK_105_RECORD}")

    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_105_unary_expressions", "-q"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 105 cannot be promoted until its unary-expression contract passes\n"
            + details
        )


def task_105_record_is_verified() -> bool:
    """Require the Task 105 record to be promoted explicitly."""
    try:
        text = TASK_105_RECORD.read_text(encoding="utf-8")
    except OSError:
        return False
    return any(line.strip() == "Status: verified" for line in text.splitlines())


def verify_task_106_focused_tests() -> None:
    """Require the public Task 106 binary-expression contract."""
    if not TASK_106_RECORD.is_file():
        raise RuntimeError(f"missing Task 106 binary-expression record: {TASK_106_RECORD}")

    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_106_binary_expressions", "-q"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 106 cannot be promoted until its binary-expression contract passes\n"
            + details
        )


def task_106_record_is_verified() -> bool:
    """Require the Task 106 record to be promoted explicitly."""
    try:
        text = TASK_106_RECORD.read_text(encoding="utf-8")
    except OSError:
        return False
    return any(line.strip() == "Status: verified" for line in text.splitlines())


def verify_task_107_focused_tests() -> None:
    """Require the public Task 107 assignment-parsing contract."""
    if not TASK_107_RECORD.is_file():
        raise RuntimeError(f"missing Task 107 assignment record: {TASK_107_RECORD}")

    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_107_assignments", "-q"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 107 cannot be promoted until its assignment-parsing contract passes\n"
            + details
        )


def task_107_record_is_verified() -> bool:
    """Require the Task 107 Markdown and JSON evidence to be promoted explicitly."""
    try:
        text = TASK_107_RECORD.read_text(encoding="utf-8")
        manifest = json.loads((ROOT / "docs" / "task-107-assignments.json").read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return False
    return (
        any(line.strip() == "Status: verified" for line in text.splitlines())
        and manifest.get("status") == "verified"
    )


def verify_task_108_focused_tests() -> None:
    """Require the public Task 108 call-expression contract."""
    if not TASK_108_RECORD.is_file():
        raise RuntimeError(f"missing Task 108 function-call record: {TASK_108_RECORD}")

    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_108_function_calls", "-q"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 108 cannot be promoted until its function-call parsing contract passes\n"
            + details
        )


def task_108_record_is_verified() -> bool:
    """Require Task 108's Markdown and JSON evidence to be promoted explicitly."""
    try:
        text = TASK_108_RECORD.read_text(encoding="utf-8")
        manifest = json.loads((ROOT / "docs" / "task-108-function-calls.json").read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return False
    return (
        any(line.strip() == "Status: verified" for line in text.splitlines())
        and manifest.get("status") == "verified"
        and "148/148 passed" in manifest.get("verification", {}).get("public_clone_gate", "")
        and bool(manifest.get("verification", {}).get("implementation_evidence_commit"))
        and "149/149 passed" in manifest.get("verification", {}).get("verified_state_clone_gate", "")
        and manifest.get("verification", {}).get("verified_state_commit") == "0b14d7be71cc2129b9681958fc973bd6ea4292d8"
    )


def verify_task_109_focused_tests() -> None:
    """Require the public Task 109 variable/constant parsing contract."""
    if not TASK_109_RECORD.is_file():
        raise RuntimeError(f"missing Task 109 variable-declaration record: {TASK_109_RECORD}")

    environment = os.environ.copy()
    environment["ARC_AUDIT_GENERATION"] = "1"
    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_109_variable_declarations", "-q"],
        cwd=ROOT,
        env=environment,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 109 cannot be promoted until its variable-declaration parsing contract passes\n"
            + details
        )


def task_109_record_is_verified() -> bool:
    """Require Task 109's explicit verified record and passed clone evidence."""
    try:
        text = TASK_109_RECORD.read_text(encoding="utf-8")
        manifest = json.loads((ROOT / "docs" / "task-109-variable-declarations.json").read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return False
    verification = manifest.get("verification", {})
    return (
        any(line.strip() == "Status: verified" for line in text.splitlines())
        and manifest.get("status") == "verified"
        and "150/150 passed" in verification.get("public_clone_gate", "")
        and verification.get("implementation_evidence_commit", "")
        in verification.get("public_clone_gate", "")
        and "150/150 passed" in verification.get("evidence_sync_clone_gate", "")
        and verification.get("evidence_sync_commit", "")
        in verification.get("evidence_sync_clone_gate", "")
    )


def verify_task_110_focused_tests() -> None:
    """Require the public Task 110 function-declaration parser contract."""
    if not TASK_110_RECORD.is_file():
        raise RuntimeError(f"missing Task 110 function-declaration record: {TASK_110_RECORD}")

    environment = os.environ.copy()
    environment["ARC_AUDIT_GENERATION"] = "1"
    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_110_function_declarations", "-q"],
        cwd=ROOT,
        env=environment,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(
            "Task 110 cannot be promoted until its function-declaration parsing contract passes\n"
            + details
        )


def task_110_record_is_verified() -> bool:
    """Require promoted Task 110 records backed by two passing public clones."""
    try:
        text = TASK_110_RECORD.read_text(encoding="utf-8")
        manifest = json.loads((ROOT / "docs" / "task-110-function-declarations.json").read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return False
    verification = manifest.get("verification", {})
    return (
        any(line.strip() == "Status: `verified`" for line in text.splitlines())
        and manifest.get("status") == "verified"
        and verification.get("implementation_commit", "")
        in verification.get("public_clone_gate", "")
        and all(
            marker in verification.get("public_clone_gate", "")
            for marker in ("remote_git_clone", "clean_git_clone=true", "all_checks_passed=true", "clean_tree_after_checks=true")
        )
        and verification.get("evidence_sync_commit", "")
        in verification.get("evidence_sync_clone_gate", "")
        and all(
            marker in verification.get("evidence_sync_clone_gate", "")
            for marker in ("remote_git_clone", "clean_git_clone=true", "all_checks_passed=true", "clean_tree_after_checks=true")
        )
    )


def verify_task_111_focused_tests() -> None:
    """Require the Task 111 block and terminator contract before classifying it."""
    record = ROOT / "docs" / "task-111-blocks-and-terminators.md"
    test_file = ROOT / "tests" / "test_task_111_blocks_and_terminators.py"
    if not record.is_file() or not test_file.is_file():
        raise RuntimeError("Task 111 cannot be classified without its task record and focused tests")

    environment = os.environ.copy()
    environment["ARC_AUDIT_GENERATION"] = "1"
    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_111_blocks_and_terminators", "-q"],
        cwd=ROOT,
        env=environment,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError("Task 111 focused block/terminator contract failed\n" + details)


def task_111_record_is_verified() -> bool:
    """Require focused evidence and a clean public clone before promotion."""
    record_path = ROOT / "docs" / "task-111-blocks-and-terminators.md"
    manifest_path = ROOT / "docs" / "task-111-blocks-and-terminators.json"
    try:
        record = record_path.read_text(encoding="utf-8")
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return False
    verification = manifest.get("verification", {})
    report_path = ROOT / verification.get("public_clone_report", "")
    try:
        report = json.loads(report_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return False
    clone_markers = (
        "remote_git_clone",
        "clean_git_clone=true",
        "all_checks_passed=true",
        "clean_tree_after_checks=true",
    )
    implementation_commit = verification.get("implementation_commit", "")
    public_clone = verification.get("public_clone_gate", "")
    named_checks = {item.get("name"): item for item in report.get("checks", [])}
    return (
        manifest.get("definition") == "Implement blocks and expression/statement termination rules."
        and manifest.get("status") == "verified"
        and manifest.get("tests", {}).get("focused_tests") == 10
        and any(line.strip() == "Status: `verified`" for line in record.splitlines())
        and implementation_commit in public_clone
        and all(marker in public_clone for marker in clone_markers)
        and report.get("schema") == "arc-contributor-reproduction-report-v1"
        and report.get("revision") == implementation_commit
        and report.get("clone_mode") == "remote_git_clone"
        and report.get("clean_git_clone") is True
        and report.get("all_checks_passed") is True
        and report.get("clean_tree_after_checks") is True
        and report.get("hidden_local_files") == []
        and named_checks.get("block and statement terminator contract", {}).get("passed") is True
        and named_checks.get("complete test suite", {}).get("passed") is True
        and "passed" in verification.get("focused", "")
        and "passed" in verification.get("full_suite", "")
        and "passed" in verification.get("git_diff_check", "")
    )


def verify_task_112_focused_tests() -> None:
    """Require the Task 112 parser contract before classifying its record."""
    required = (
        ROOT / "docs" / "task-112-conditional-parsing.md",
        ROOT / "docs" / "task-112-conditional-parsing.json",
        ROOT / "decisions" / "0054-task-112-conditional-parsing.md",
        ROOT / "tests" / "test_task_112_conditionals.py",
    )
    if not all(path.is_file() for path in required):
        raise RuntimeError("Task 112 cannot be classified without its task record, decision, and focused tests")

    environment = os.environ.copy()
    environment["ARC_AUDIT_GENERATION"] = "1"
    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_112_conditionals", "-q"],
        cwd=ROOT,
        env=environment,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError("Task 112 conditional parser contract failed\n" + details)


def task_112_record_is_verified() -> bool:
    """Require focused evidence and an independently verified public clone."""
    record_path = ROOT / "docs" / "task-112-conditional-parsing.md"
    manifest_path = ROOT / "docs" / "task-112-conditional-parsing.json"
    try:
        record = record_path.read_text(encoding="utf-8")
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return False
    verification = manifest.get("verification", {})
    relative_report = verification.get("public_clone_report")
    if not isinstance(relative_report, str) or not relative_report:
        return False
    try:
        report = json.loads((ROOT / relative_report).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return False
    implementation_commit = verification.get("implementation_commit", "")
    public_clone = verification.get("public_clone_gate", "")
    named_checks = {
        item.get("name"): item
        for item in report.get("checks", [])
        if isinstance(item, dict)
    }
    required_clone_markers = (
        "remote_git_clone",
        "clean_git_clone=true",
        "all_checks_passed=true",
        "clean_tree_after_checks=true",
    )
    return (
        manifest.get("definition") == "Implement `if`, `else if`, and `else` parsing, including nested conditionals."
        and manifest.get("status") == "verified"
        and manifest.get("tests", {}).get("focused_tests") == 13
        and any(line.strip() == "**Status:** `verified`" for line in record.splitlines())
        and bool(implementation_commit)
        and implementation_commit in public_clone
        and all(marker in public_clone for marker in required_clone_markers)
        and report.get("schema") == "arc-contributor-reproduction-report-v1"
        and report.get("revision") == implementation_commit
        and report.get("clone_mode") == "remote_git_clone"
        and report.get("clean_git_clone") is True
        and report.get("all_checks_passed") is True
        and report.get("clean_tree_after_checks") is True
        and report.get("hidden_local_files") == []
        and named_checks.get("conditional parser contract", {}).get("passed") is True
        and named_checks.get("complete test suite", {}).get("passed") is True
        and "13 tests passed" in verification.get("focused", "")
        and "passed" in verification.get("full_suite", "")
        and "passed" in verification.get("git_diff_check", "")
    )


def verify_task_113_focused_tests() -> None:
    """Require the Task 113 switch parser contract before classifying its record."""
    required = (
        ROOT / "docs" / "task-113-switch-parsing.md",
        ROOT / "docs" / "task-113-switch-parsing.json",
        ROOT / "decisions" / "0055-task-113-switch-parsing.md",
        ROOT / "tests" / "test_task_113_switch_parsing.py",
    )
    if not all(path.is_file() for path in required):
        raise RuntimeError("Task 113 cannot be classified without its task record, decision, and focused tests")

    environment = os.environ.copy()
    environment["ARC_AUDIT_GENERATION"] = "1"
    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_113_switch_parsing", "-q"],
        cwd=ROOT,
        env=environment,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError("Task 113 switch parser contract failed\n" + details)


def task_113_record_is_verified() -> bool:
    """Require focused evidence and an independently verified public clone."""
    record_path = ROOT / "docs" / "task-113-switch-parsing.md"
    manifest_path = ROOT / "docs" / "task-113-switch-parsing.json"
    try:
        record = record_path.read_text(encoding="utf-8")
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return False
    verification = manifest.get("verification", {})
    relative_report = verification.get("public_clone_report")
    if not isinstance(relative_report, str) or not relative_report:
        return False
    try:
        report = json.loads((ROOT / relative_report).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return False
    implementation_commit = verification.get("implementation_commit", "")
    public_clone = verification.get("public_clone_gate", "")
    named_checks = {
        item.get("name"): item
        for item in report.get("checks", [])
        if isinstance(item, dict)
    }
    required_clone_markers = (
        "remote_git_clone",
        "clean_git_clone=true",
        "all_checks_passed=true",
        "clean_tree_after_checks=true",
    )
    return (
        manifest.get("definition") == "Implement `switch`, `option`, and `default` parsing."
        and manifest.get("status") == "verified"
        and manifest.get("tests", {}).get("focused_tests") == 10
        and any(line.strip() == "**Current status:** `verified`" for line in record.splitlines())
        and bool(implementation_commit)
        and implementation_commit in public_clone
        and all(marker in public_clone for marker in required_clone_markers)
        and report.get("schema") == "arc-contributor-reproduction-report-v1"
        and report.get("revision") == implementation_commit
        and report.get("clone_mode") == "remote_git_clone"
        and report.get("clean_git_clone") is True
        and report.get("all_checks_passed") is True
        and report.get("clean_tree_after_checks") is True
        and report.get("hidden_local_files") == []
        and named_checks.get("switch parser contract", {}).get("passed") is True
        and named_checks.get("complete test suite", {}).get("passed") is True
        and "10 tests passed" in verification.get("focused", "")
        and "passed" in verification.get("full_suite", "")
        and "passed" in verification.get("git_diff_check", "")
    )


def verify_task_114_focused_tests() -> None:
    """Require the Task 114 loop parser contract before classifying its record."""
    required = (
        ROOT / "docs" / "task-114-loop-parsing.md",
        ROOT / "docs" / "task-114-loop-parsing.json",
        ROOT / "decisions" / "0056-task-114-loop-parsing.md",
        ROOT / "tests" / "test_task_114_loop_parsing.py",
    )
    if not all(path.is_file() for path in required):
        raise RuntimeError("Task 114 cannot be classified without its task record, decision, and focused tests")

    environment = os.environ.copy()
    environment["ARC_AUDIT_GENERATION"] = "1"
    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_114_loop_parsing", "-q"],
        cwd=ROOT,
        env=environment,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError("Task 114 loop parser contract failed\n" + details)


def task_114_record_is_verified() -> bool:
    """Require focused evidence and an independently verified public clone."""
    record_path = ROOT / "docs" / "task-114-loop-parsing.md"
    manifest_path = ROOT / "docs" / "task-114-loop-parsing.json"
    try:
        record = record_path.read_text(encoding="utf-8")
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return False
    verification = manifest.get("verification", {})
    relative_report = verification.get("public_clone_report")
    if not isinstance(relative_report, str) or not relative_report:
        return False
    try:
        report = json.loads((ROOT / relative_report).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return False
    implementation_commit = verification.get("implementation_commit", "")
    public_clone = verification.get("public_clone_gate", "")
    named_checks = {
        item.get("name"): item
        for item in report.get("checks", [])
        if isinstance(item, dict)
    }
    required_clone_markers = (
        "remote_git_clone",
        "clean_git_clone=true",
        "all_checks_passed=true",
        "clean_tree_after_checks=true",
    )
    return (
        manifest.get("definition") == "Implement `repeat` counting, `repeat each`, `while`, and `do while` parsing."
        and manifest.get("status") == "verified"
        and manifest.get("tests", {}).get("focused_tests") == 10
        and any(line.strip() == "**Current status:** `verified`" for line in record.splitlines())
        and bool(implementation_commit)
        and implementation_commit in public_clone
        and all(marker in public_clone for marker in required_clone_markers)
        and report.get("schema") == "arc-contributor-reproduction-report-v1"
        and report.get("revision") == implementation_commit
        and report.get("clone_mode") == "remote_git_clone"
        and report.get("clean_git_clone") is True
        and report.get("all_checks_passed") is True
        and report.get("clean_tree_after_checks") is True
        and report.get("hidden_local_files") == []
        and named_checks.get("loop parser contract", {}).get("passed") is True
        and named_checks.get("complete test suite", {}).get("passed") is True
        and "10 tests passed" in verification.get("focused", "")
        and "passed" in verification.get("full_suite", "")
        and "passed" in verification.get("git_diff_check", "")
    )


def verify_task_115_focused_tests() -> None:
    """Require the Task 115 control-transfer parser contract before classifying it."""
    required = (
        ROOT / "docs" / "task-115-control-transfer-parsing.md",
        ROOT / "docs" / "task-115-control-transfer-parsing.json",
        ROOT / "decisions" / "0057-task-115-control-transfer-parsing.md",
        ROOT / "tests" / "test_task_115_control_transfer_parsing.py",
    )
    if not all(path.is_file() for path in required):
        raise RuntimeError("Task 115 cannot be classified without its task record, decision, and focused tests")

    environment = os.environ.copy()
    environment["ARC_AUDIT_GENERATION"] = "1"
    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_115_control_transfer_parsing", "-q"],
        cwd=ROOT,
        env=environment,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError("Task 115 control-transfer parser contract failed\n" + details)


def task_115_record_is_verified() -> bool:
    """Require focused evidence and an independently verified public clone."""
    record_path = ROOT / "docs" / "task-115-control-transfer-parsing.md"
    manifest_path = ROOT / "docs" / "task-115-control-transfer-parsing.json"
    try:
        record = record_path.read_text(encoding="utf-8")
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return False
    verification = manifest.get("verification", {})
    relative_report = verification.get("public_clone_report")
    if not isinstance(relative_report, str) or not relative_report:
        return False
    try:
        report = json.loads((ROOT / relative_report).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return False
    implementation_commit = verification.get("implementation_commit", "")
    public_clone = verification.get("public_clone_gate", "")
    named_checks = {
        item.get("name"): item
        for item in report.get("checks", [])
        if isinstance(item, dict)
    }
    return (
        manifest.get("definition") == "Implement `break`, `continue`, and `return` parsing."
        and manifest.get("status") == "verified"
        and manifest.get("tests", {}).get("focused_tests") == 10
        and any(line.strip() == "**Current status:** `verified`" for line in record.splitlines())
        and bool(implementation_commit)
        and implementation_commit in public_clone
        and "remote_git_clone" in public_clone
        and "clean_git_clone=true" in public_clone
        and "all_checks_passed=true" in public_clone
        and "clean_tree_after_checks=true" in public_clone
        and report.get("schema") == "arc-contributor-reproduction-report-v1"
        and report.get("revision") == implementation_commit
        and report.get("clone_mode") == "remote_git_clone"
        and report.get("clean_git_clone") is True
        and report.get("all_checks_passed") is True
        and report.get("clean_tree_after_checks") is True
        and report.get("hidden_local_files") == []
        and named_checks.get("control transfer parser contract", {}).get("passed") is True
        and named_checks.get("complete test suite", {}).get("passed") is True
        and "10 tests passed" in verification.get("focused", "")
        and "passed" in verification.get("full_suite", "")
        and "passed" in verification.get("git_diff_check", "")
    )


def verify_task_116_focused_tests() -> None:
    """Require Task 116 evidence and its focused recovery/termination tests."""
    required = (
        ROOT / "docs" / "task-116-parser-error-recovery.md",
        ROOT / "docs" / "task-116-parser-error-recovery.json",
        ROOT / "decisions" / "0058-task-116-parser-error-recovery.md",
        ROOT / "tests" / "test_task_116_parser_error_recovery.py",
    )
    if not all(path.is_file() for path in required):
        raise RuntimeError("Task 116 requires its evidence, decision, and focused test artifacts")
    environment = os.environ.copy()
    environment["ARC_AUDIT_GENERATION"] = "1"
    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_116_parser_error_recovery", "-q"],
        cwd=ROOT,
        env=environment,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError("Task 116 parser error recovery contract failed\n" + details)


def task_116_record_is_verified() -> bool:
    """Require complete local evidence and an independent public clean clone."""
    record_path = ROOT / "docs" / "task-116-parser-error-recovery.md"
    manifest_path = ROOT / "docs" / "task-116-parser-error-recovery.json"
    try:
        record = record_path.read_text(encoding="utf-8")
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return False
    verification = manifest.get("verification", {})
    relative_report = verification.get("public_clone_report")
    if not isinstance(relative_report, str) or not relative_report:
        return False
    try:
        report = json.loads((ROOT / relative_report).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return False
    implementation_commit = verification.get("implementation_commit", "")
    public_clone = verification.get("public_clone_gate", "")
    named_checks = {
        item.get("name"): item
        for item in report.get("checks", [])
        if isinstance(item, dict)
    }
    return (
        manifest.get("task") == 116
        and manifest.get("definition") == "Implement syntax error recovery at semicolons and block boundaries without infinite loops."
        and manifest.get("status") == "verified"
        and manifest.get("tests", {}).get("focused_tests") == 10
        and any(line.strip() == "**Current status:** `verified`" for line in record.splitlines())
        and bool(implementation_commit)
        and implementation_commit in public_clone
        and "remote_git_clone" in public_clone
        and "all_checks_passed=true" in public_clone
        and "clean_tree_after_checks=true" in public_clone
        and report.get("schema") == "arc-contributor-reproduction-report-v1"
        and report.get("revision") == implementation_commit
        and report.get("clone_mode") == "remote_git_clone"
        and report.get("clean_git_clone") is True
        and report.get("all_checks_passed") is True
        and report.get("clean_tree_after_checks") is True
        and report.get("hidden_local_files") == []
        and named_checks.get("parser error recovery contract", {}).get("passed") is True
        and named_checks.get("complete test suite", {}).get("passed") is True
        and "10 tests passed" in verification.get("focused", "")
        and "passed" in verification.get("full_suite", "")
        and "passed" in verification.get("git_diff_check", "")
    )


def verify_task_117_focused_tests() -> None:
    """Require Task 117 evidence and its focused AST debug-output contract."""
    required = (
        ROOT / "docs" / "task-117-ast-debug-output.md",
        ROOT / "docs" / "task-117-ast-debug-output.json",
        ROOT / "decisions" / "0059-task-117-ast-debug-output.md",
        ROOT / "tests" / "test_task_117_ast_debug_output.py",
    )
    if not all(path.is_file() for path in required):
        raise RuntimeError("Task 117 requires its evidence, decision, and focused test artifacts")
    environment = os.environ.copy()
    environment["ARC_AUDIT_GENERATION"] = "1"
    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_117_ast_debug_output", "-q"],
        cwd=ROOT,
        env=environment,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError("Task 117 AST debug-output contract failed\n" + details)


def task_117_record_is_verified() -> bool:
    """Require complete Task 117 evidence and an independent public clone."""
    record_path = ROOT / "docs" / "task-117-ast-debug-output.md"
    manifest_path = ROOT / "docs" / "task-117-ast-debug-output.json"
    try:
        record = record_path.read_text(encoding="utf-8")
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return False
    verification = manifest.get("verification", {})
    relative_report = verification.get("public_clone_report")
    if not isinstance(relative_report, str) or not relative_report:
        return False
    try:
        report = json.loads((ROOT / relative_report).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return False
    implementation_commit = verification.get("implementation_commit", "")
    public_clone = verification.get("public_clone_gate", "")
    named_checks = {
        item.get("name"): item
        for item in report.get("checks", [])
        if isinstance(item, dict)
    }
    return (
        manifest.get("schema") == "arc-task-117-ast-debug-output-v1"
        and manifest.get("task") == 117
        and manifest.get("definition") == "Implement AST pretty-print/debug output."
        and manifest.get("status") == "verified"
        and manifest.get("tests", {}).get("focused_tests") == 9
        and any(line.strip() == "**Current status:** `verified`" for line in record.splitlines())
        and bool(implementation_commit)
        and implementation_commit in public_clone
        and "remote_git_clone" in public_clone
        and "clean_git_clone=true" in public_clone
        and "all_checks_passed=true" in public_clone
        and "clean_tree_after_checks=true" in public_clone
        and report.get("schema") == "arc-contributor-reproduction-report-v1"
        and report.get("revision") == implementation_commit
        and report.get("clone_mode") == "remote_git_clone"
        and report.get("clean_git_clone") is True
        and report.get("all_checks_passed") is True
        and report.get("clean_tree_after_checks") is True
        and report.get("hidden_local_files") == []
        and named_checks.get("AST pretty-print and debug output contract", {}).get("passed") is True
        and named_checks.get("complete test suite", {}).get("passed") is True
        and "9 tests passed" in verification.get("focused", "")
        and "passed" in verification.get("full_suite", "")
        and "passed" in verification.get("git_diff_check", "")
    )


def task_30_remote_report_is_verified() -> bool:
    """Return true only after an actual public remote clone report is present."""
    if not TASK_30_REPORT.is_file():
        return False
    try:
        report = json.loads(TASK_30_REPORT.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return False
    return (
        report.get("schema") == "arc-contributor-reproduction-report-v1"
        and report.get("clone_mode") == "remote_git_clone"
        and report.get("clone_reference") == "https://github.com/Dev-Akie/Arc.git"
        and report.get("branch") == "main"
        and bool(report.get("revision"))
        and report.get("clean_git_clone") is True
        and report.get("all_checks_passed") is True
        and report.get("clean_tree_after_checks") is True
        and report.get("hidden_local_files") == []
    )


def parse_tasks() -> dict[int, dict[str, object]]:
    lines = SPEC.read_text(encoding="utf-8").splitlines()
    sections = [
        ("### A1. Computer and systems foundations", "# Part XXXVI", 1, 529),
        ("# Part XXXVI", "# Part XXXVII", 530, 590),
        ("# Part XXXVII", "# Part XXXVIII", 591, 650),
        ("# Part XXXVIII", "# Part XXXIX", 651, 710),
        ("# Part XXXIX", "# Part XL", 711, 770),
    ]

    def find_heading(marker: str, start_at: int = 0) -> int:
        # Part headings include an authoritative title after the Roman numeral;
        # matching the prefix keeps extraction tied to the exact Arc.md section.
        for index in range(start_at, len(lines)):
            if lines[index] == marker or lines[index].startswith(marker + " "):
                return index
        raise RuntimeError(f"missing roadmap heading: {marker}")

    records: dict[int, dict[str, object]] = {}
    for start_marker, end_marker, first, last in sections:
        start = find_heading(start_marker)
        end = find_heading(end_marker, start + 1)
        expected = first
        for index in range(start, end):
            match = re.match(r"^(\d+)\.\s+(.*)$", lines[index])
            if not match or int(match.group(1)) != expected:
                continue
            records[expected] = {
                "task": expected,
                "definition": match.group(2).strip(),
                "spec_source": f"Arc.md:{index + 1}",
            }
            expected += 1
        if expected != last + 1:
            raise RuntimeError(f"could not extract task sequence {first}-{last}; stopped at {expected}")
    if set(records) != set(range(1, 771)):
        missing = sorted(set(range(1, 771)) - set(records))
        raise RuntimeError(f"missing task IDs: {missing}")
    return records


def apply_range(records, first: int, last: int, status: str, evidence: str, limitation: str = "") -> None:
    for task in range(first, last + 1):
        records[task].update({"status": status, "evidence": evidence, "limitation": limitation})


TASK_118_MANIFEST = ROOT / "docs" / "task-118-positive-grammar-tests.json"
TASK_118_RECORD = ROOT / "docs" / "task-118-positive-grammar-tests.md"


def task_118_declared_status() -> str:
    """Read Task 118's explicit status without promoting incomplete evidence."""
    try:
        manifest = json.loads(TASK_118_MANIFEST.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return "partially_implemented"
    status = manifest.get("status")
    if status in {"verified", "implemented_not_verified", "partially_implemented", "not_started", "blocked", "deferred"}:
        return status
    return "partially_implemented"


def verify_task_118_focused_tests() -> None:
    """Require the complete positive production matrix to parse successfully."""
    required = (
        TASK_118_MANIFEST,
        TASK_118_RECORD,
        ROOT / "decisions" / "0060-task-118-repeat-each-grammar-conflict.md",
        ROOT / "tests" / "test_task_118_positive_grammar.py",
    )
    if not all(path.is_file() for path in required):
        raise RuntimeError("Task 118 requires its manifest, record, resolved decision, and focused tests")
    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_118_positive_grammar", "-q"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError("Task 118 positive grammar contract failed\n" + details)


def task_118_manifest_is_verified() -> bool:
    """Require complete 88-production evidence and a recorded passing full suite."""
    try:
        manifest = json.loads(TASK_118_MANIFEST.read_text(encoding="utf-8"))
        record = TASK_118_RECORD.read_text(encoding="utf-8")
    except (OSError, json.JSONDecodeError):
        return False
    implementation = manifest.get("implementation", {})
    verification = manifest.get("verification", {})
    return (
        manifest.get("schema") == "arc-task-118-positive-grammar-tests-v1"
        and manifest.get("task") == 118
        and manifest.get("definition") == "Add positive parser tests for every grammar production."
        and manifest.get("status") == "verified"
        and implementation.get("covered_production_count") == 88
        and len(implementation.get("covered_productions", [])) == 88
        and implementation.get("positive_example_count") == 93
        and implementation.get("pending_productions") == []
        and "88/88" in verification.get("focused_tests", "")
        and "passed" in verification.get("full_suite", "")
        and verification.get("git_diff_check") == "passed"
        and any(line.strip() == "**Current status:** `verified`" for line in record.splitlines())
    )


TASK_119_MANIFEST = ROOT / "docs" / "task-119-negative-parser.json"
TASK_119_RECORD = ROOT / "docs" / "task-119-negative-parser.md"
TASK_119_DEFINITION = "Add negative parser tests for missing semicolons, missing braces, malformed declarations, malformed calls, and malformed control flow."
TASK_119_CATEGORIES = {
    "missing_semicolons",
    "missing_braces",
    "malformed_declarations",
    "malformed_calls",
    "malformed_control_flow",
}


def task_119_declared_status() -> str:
    """Read Task 119's explicit evidence state without promoting it."""
    try:
        manifest = json.loads(TASK_119_MANIFEST.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return "partially_implemented"
    status = manifest.get("status")
    if status in {"verified", "implemented_not_verified", "partially_implemented", "not_started", "blocked", "deferred"}:
        return status
    return "partially_implemented"


def verify_task_119_focused_tests() -> None:
    """Require the five-category negative parser corpus to pass."""
    required = (
        TASK_119_MANIFEST,
        TASK_119_RECORD,
        ROOT / "tests" / "test_task_119_negative_parser.py",
    )
    if not all(path.is_file() for path in required):
        raise RuntimeError("Task 119 requires its manifest, record, and focused parser tests")
    environment = os.environ.copy()
    environment["ARC_AUDIT_GENERATION"] = "1"
    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_119_negative_parser", "-q"],
        cwd=ROOT,
        env=environment,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError("Task 119 negative parser contract failed\n" + details)


def task_119_manifest_is_verified() -> bool:
    """Require all five negative categories and complete passing verification."""
    try:
        manifest = json.loads(TASK_119_MANIFEST.read_text(encoding="utf-8"))
        record = TASK_119_RECORD.read_text(encoding="utf-8")
    except (OSError, json.JSONDecodeError):
        return False
    implementation = manifest.get("implementation", {})
    verification = manifest.get("verification", {})
    categories = implementation.get("required_categories", [])
    cases = implementation.get("cases_by_category", {})
    return (
        manifest.get("schema") == "arc-task-119-negative-parser-v1"
        and manifest.get("task") == 119
        and manifest.get("definition") == TASK_119_DEFINITION
        and manifest.get("status") == "verified"
        and set(categories) == TASK_119_CATEGORIES
        and set(cases) == TASK_119_CATEGORIES
        and implementation.get("case_count") == 15
        and sum(len(cases.get(category, [])) for category in TASK_119_CATEGORIES) == 15
        and implementation.get("production_code_changed") is False
        and "15/15" in verification.get("focused_tests", "")
        and "passed" in verification.get("full_suite", "")
        and "passed" in verification.get("audit", "")
        and verification.get("git_diff_check") == "passed"
        and any(line.strip() == "**Current status:** `verified`" for line in record.splitlines())
    )


TASK_120_MANIFEST = ROOT / "docs" / "task-120-parser-fuzz.json"
TASK_120_RECORD = ROOT / "docs" / "task-120-parser-fuzz.md"
TASK_120_REPORT = ROOT / "docs" / "task-120-parser-fuzz-report.json"
TASK_120_DEFINITION = "Add parser fuzzing and enforce recursion/depth limits for hostile source input."
TASK_120_SHAPES = {"parentheses", "unary", "assignment", "blocks"}


def task_120_declared_status() -> str:
    """Read Task 120's explicit evidence status without promoting it."""
    try:
        manifest = json.loads(TASK_120_MANIFEST.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return "not_started"
    status = manifest.get("status")
    if status in {"verified", "implemented_not_verified", "partially_implemented", "not_started", "blocked", "deferred"}:
        return status
    return "partially_implemented"


def verify_task_120_focused_tests() -> None:
    """Require the Task 120 parser fuzz and nesting contract to pass."""
    required = (
        TASK_120_MANIFEST,
        TASK_120_RECORD,
        TASK_120_REPORT,
        ROOT / "tests" / "fuzz" / "parser_fuzz.py",
        ROOT / "tests" / "test_task_120_parser_fuzz.py",
    )
    if not all(path.is_file() for path in required):
        raise RuntimeError("Task 120 requires its evidence, fuzz report, runner, and focused tests")
    environment = os.environ.copy()
    environment["ARC_AUDIT_GENERATION"] = "1"
    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_120_parser_fuzz", "-q"],
        cwd=ROOT,
        env=environment,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError("Task 120 parser fuzz/depth contract failed\n" + details)


def task_120_manifest_is_verified() -> bool:
    """Require a complete passing parser fuzz/depth record and report."""
    try:
        manifest = json.loads(TASK_120_MANIFEST.read_text(encoding="utf-8"))
        report = json.loads(TASK_120_REPORT.read_text(encoding="utf-8"))
        record = TASK_120_RECORD.read_text(encoding="utf-8")
    except (OSError, json.JSONDecodeError):
        return False
    bounds = manifest.get("bounds", {})
    verification = manifest.get("verification", {})
    return (
        manifest.get("schema") == "arc-task-120-parser-fuzz-v1"
        and manifest.get("task") == 120
        and manifest.get("definition") == TASK_120_DEFINITION
        and manifest.get("status") == "verified"
        and bounds.get("byte_case_count") == 128
        and bounds.get("unicode_case_count") == 128
        and bounds.get("max_source_length") == 512
        and bounds.get("max_parser_nesting_depth") == 64
        and set(manifest.get("adversarial_shapes", {})) == TASK_120_SHAPES
        and report.get("schema") == "arc-task-120-parser-fuzz-report-v1"
        and report.get("all_cases_passed") is True
        and report.get("byte_cases") == 128
        and report.get("unicode_cases") == 128
        and report.get("hostile_cases") == 4
        and report.get("max_parser_nesting_depth") == 64
        and report.get("failures") == []
        and "7 tests passed" in verification.get("focused_tests", "")
        and "260 cases" in verification.get("fuzz_campaign", "")
        and "passed" in verification.get("full_suite", "")
        and "passed" in verification.get("audit", "")
        and "passed" in verification.get("documentation_links", "")
        and "passed" in verification.get("stage0", "")
        and "passed" in verification.get("toolchain_lock", "")
        and "passed" in verification.get("compileall", "")
        and verification.get("git_diff_check") == "passed"
        and any(line.strip() == "**Status:** `verified`" for line in record.splitlines())
    )


TASK_121_MANIFEST = ROOT / "docs" / "task-121-parser-determinism.json"
TASK_121_RECORD = ROOT / "docs" / "task-121-parser-determinism.md"
TASK_121_REPORT = ROOT / "docs" / "task-121-parser-determinism-report.json"
TASK_121_DEFINITION = "Verify parser determinism and AST equivalence across repeated runs."


def task_121_declared_status() -> str:
    """Read Task 121's explicit status without promoting it."""
    try:
        manifest = json.loads(TASK_121_MANIFEST.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return "not_started"
    status = manifest.get("status")
    if status in {"verified", "implemented_not_verified", "partially_implemented", "not_started", "blocked", "deferred"}:
        return status
    return "partially_implemented"


def verify_task_121_focused_tests() -> None:
    """Regenerate the independent-process report and require Task 121 tests."""
    required = (
        TASK_121_MANIFEST,
        TASK_121_RECORD,
        TASK_121_REPORT,
        ROOT / "scripts" / "check_parser_determinism.py",
        ROOT / "decisions" / "0063-task-121-parser-determinism.md",
        ROOT / "tests" / "test_task_121_parser_determinism.py",
    )
    if not all(path.is_file() for path in required):
        raise RuntimeError("Task 121 requires its record, manifest, report, runner, decision, and focused tests")
    campaign = subprocess.run(
        [sys.executable, "scripts/check_parser_determinism.py"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if campaign.returncode != 0:
        details = (campaign.stdout + campaign.stderr).strip()
        raise RuntimeError("Task 121 independent parser runs are not equivalent\n" + details)
    environment = os.environ.copy()
    environment["ARC_AUDIT_GENERATION"] = "1"
    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_121_parser_determinism", "-q"],
        cwd=ROOT,
        env=environment,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError("Task 121 parser determinism contract failed\n" + details)


def task_121_manifest_is_verified() -> bool:
    """Require the recorded Task 121 campaign and all repository gates."""
    try:
        manifest = json.loads(TASK_121_MANIFEST.read_text(encoding="utf-8"))
        report = json.loads(TASK_121_REPORT.read_text(encoding="utf-8"))
        record = TASK_121_RECORD.read_text(encoding="utf-8")
    except (OSError, json.JSONDecodeError):
        return False
    verification = manifest.get("verification", {})
    corpus = manifest.get("corpus", {})
    return (
        manifest.get("schema") == "arc-task-121-parser-determinism-v1"
        and manifest.get("task") == 121
        and manifest.get("definition") == TASK_121_DEFINITION
        and manifest.get("status") == "verified"
        and corpus.get("positive_production_count") == 88
        and corpus.get("positive_example_count") == 93
        and corpus.get("negative_category_count") == 5
        and corpus.get("negative_example_count") == 15
        and corpus.get("total_case_count") == 108
        and report.get("schema") == "arc-task-121-parser-determinism-report-v1"
        and report.get("task") == 121
        and report.get("definition") == TASK_121_DEFINITION
        and report.get("hash_seeds") == [0, 120121]
        and report.get("case_count") == 108
        and report.get("all_cases_equivalent") is True
        and report.get("mismatches") == []
        and report.get("failures") == []
        and all(
            "passed" in verification.get(key, "")
            for key in (
                "focused_tests",
                "related_parser_regressions",
                "full_suite",
                "audit_generation",
                "documentation_links",
                "stage0_manifest",
                "toolchain_lock",
                "compileall",
            )
        )
        and verification.get("git_diff_check") == "passed"
        and any(line.strip() == "**Status:** `verified`" for line in record.splitlines())
    )


TASK_122_MANIFEST = ROOT / "docs" / "task-122-diagnostic-codes.json"
TASK_122_RECORD = ROOT / "docs" / "task-122-diagnostic-codes.md"
TASK_122_CATALOG = ROOT / "spec" / "diagnostic-codes.md"
TASK_122_DEFINITION = "Define stable diagnostic codes for lexer and parser errors."


def task_122_declared_status() -> str:
    """Read Task 122's explicit status without promoting it."""
    try:
        manifest = json.loads(TASK_122_MANIFEST.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return "not_started"
    status = manifest.get("status")
    if status in {"verified", "implemented_not_verified", "partially_implemented", "not_started", "blocked", "deferred"}:
        return status
    return "partially_implemented"


def verify_task_122_focused_tests() -> None:
    """Require the complete lexer/parser diagnostic inventory contract."""
    required = (
        TASK_122_MANIFEST,
        TASK_122_RECORD,
        TASK_122_CATALOG,
        ROOT / "decisions" / "0064-task-122-diagnostic-codes.md",
        ROOT / "tests" / "test_task_122_diagnostic_codes.py",
    )
    if not all(path.is_file() for path in required):
        raise RuntimeError("Task 122 requires its catalogue, manifest, task record, decision, and focused tests")
    environment = os.environ.copy()
    environment["ARC_AUDIT_GENERATION"] = "1"
    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_122_diagnostic_codes", "-q"],
        cwd=ROOT,
        env=environment,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError("Task 122 lexer/parser diagnostic code contract failed\n" + details)


def task_122_manifest_is_verified() -> bool:
    """Require the complete documented code-site inventory and verification gates."""
    try:
        manifest = json.loads(TASK_122_MANIFEST.read_text(encoding="utf-8"))
        record = TASK_122_RECORD.read_text(encoding="utf-8")
        catalog = TASK_122_CATALOG.read_text(encoding="utf-8")
    except (OSError, json.JSONDecodeError):
        return False
    verification = manifest.get("verification", {})
    return (
        manifest.get("schema") == "arc-task-122-diagnostic-codes-v1"
        and manifest.get("task") == 122
        and manifest.get("definition") == TASK_122_DEFINITION
        and manifest.get("status") == "verified"
        and manifest.get("inventory") == {"lexer": 11, "parser": 64, "total": 75}
        and len(manifest.get("codes", [])) == 75
        and len({item.get("code") for item in manifest.get("codes", [])}) == 75
        and "ARC263" in manifest.get("unused_gap", "")
        and "ARC213" in manifest.get("known_site_limitations", {})
        and all(
            "passed" in verification.get(key, "")
            for key in (
                "focused_tests",
                "previously_untested_emissions",
                "lexer_parser_regressions",
                "full_suite",
                "audit_generation",
                "documentation_links",
                "stage0_manifest",
                "toolchain_lock",
                "compileall",
            )
        )
        and verification.get("git_diff_check") == "passed"
        and "| `ARC100` | lexer | lexical |" in catalog
        and "| `ARC264` | parser | syntax |" in catalog
        and any(line.strip() == "**Status:** `verified`" for line in record.splitlines())
    )


TASK_123_MANIFEST = ROOT / "docs" / "task-123-diagnostic-snippets.json"
TASK_123_RECORD = ROOT / "docs" / "task-123-diagnostic-snippets.md"
TASK_123_SPEC = ROOT / "spec" / "diagnostic-snippets.md"
TASK_123_DEFINITION = "Render source snippets with line/column indicators and underline spans."


def task_123_declared_status() -> str:
    """Read Task 123's explicit status without promoting it."""
    try:
        manifest = json.loads(TASK_123_MANIFEST.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return "not_started"
    status = manifest.get("status")
    if status in {"verified", "implemented_not_verified", "partially_implemented", "not_started", "blocked", "deferred"}:
        return status
    return "partially_implemented"


def verify_task_123_focused_tests() -> None:
    """Run the source-snippet and span-rendering acceptance tests."""
    required = (
        TASK_123_MANIFEST,
        TASK_123_RECORD,
        TASK_123_SPEC,
        ROOT / "decisions" / "0065-task-123-diagnostic-snippets.md",
        ROOT / "tests" / "test_task_123_diagnostic_snippets.py",
    )
    if not all(path.is_file() for path in required):
        raise RuntimeError("Task 123 requires its policy, manifest, task record, decision, and focused tests")
    environment = os.environ.copy()
    environment["ARC_AUDIT_GENERATION"] = "1"
    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_123_diagnostic_snippets", "-q"],
        cwd=ROOT,
        env=environment,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError("Task 123 source snippet contract failed\n" + details)


def task_123_manifest_is_verified() -> bool:
    """Require every snippet-rendering behavior and verification gate."""
    try:
        manifest = json.loads(TASK_123_MANIFEST.read_text(encoding="utf-8"))
        record = TASK_123_RECORD.read_text(encoding="utf-8")
        policy = TASK_123_SPEC.read_text(encoding="utf-8")
    except (OSError, json.JSONDecodeError):
        return False
    verification = manifest.get("verification", {})
    requirements = manifest.get("requirements", {})
    return (
        manifest.get("schema") == "arc-task-123-diagnostic-snippets-v1"
        and manifest.get("task") == 123
        and manifest.get("definition") == TASK_123_DEFINITION
        and manifest.get("status") == "verified"
        and all(requirements.get(key) is True for key in (
            "one_based_numbered_source_lines",
            "full_single_line_span_underlines",
            "per_line_multiline_underlines",
            "zero_width_span_marker",
            "tab_and_unicode_display_alignment",
            "no_fabricated_excerpt_without_source_span",
            "json_shape_unchanged",
        ))
        and all("passed" in verification.get(key, "") for key in (
            "focused_tests",
            "task_81_format_compatibility",
            "cli_text_and_json_integration",
            "related_regressions",
            "full_suite",
            "audit_generation",
            "documentation_links",
            "stage0_manifest",
            "toolchain_lock",
            "compileall",
        ))
        and verification.get("git_diff_check") == "passed"
        and "one-based line number" in policy
        and "eight-column" in policy
        and "JSON output" in policy
        and any(line.strip() == "**Status:** `verified`" for line in record.splitlines())
    )


TASK_124_MANIFEST = ROOT / "docs" / "task-124-safe-hints.json"
TASK_124_RECORD = ROOT / "docs" / "task-124-safe-hints.md"
TASK_124_SPEC = ROOT / "spec" / "diagnostic-hints.md"
TASK_124_DEFINITION = "Add hints and suggestions only when the compiler can justify them safely."


def task_124_declared_status() -> str:
    """Read Task 124's explicit status without promoting it."""
    try:
        manifest = json.loads(TASK_124_MANIFEST.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return "not_started"
    status = manifest.get("status")
    if status in {"verified", "implemented_not_verified", "partially_implemented", "not_started", "blocked", "deferred"}:
        return status
    return "partially_implemented"


def verify_task_124_focused_tests() -> None:
    """Run Task 124's positive and negative evidence-bounded hint tests."""
    required = (
        TASK_124_MANIFEST,
        TASK_124_RECORD,
        TASK_124_SPEC,
        ROOT / "decisions" / "0066-task-124-diagnostic-hints.md",
        ROOT / "tests" / "test_task_124_safe_hints.py",
    )
    if not all(path.is_file() for path in required):
        raise RuntimeError("Task 124 requires its policy, manifest, task record, decision, and focused tests")
    environment = os.environ.copy()
    environment["ARC_AUDIT_GENERATION"] = "1"
    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_124_safe_hints", "-q"],
        cwd=ROOT,
        env=environment,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError("Task 124 evidence-bounded diagnostic hint tests failed\n" + details)


def task_124_manifest_is_verified() -> bool:
    """Require safe suggestion rules, tests, and all recorded verification gates."""
    try:
        manifest = json.loads(TASK_124_MANIFEST.read_text(encoding="utf-8"))
        record = TASK_124_RECORD.read_text(encoding="utf-8")
        policy = TASK_124_SPEC.read_text(encoding="utf-8")
        decision = (ROOT / "decisions" / "0066-task-124-diagnostic-hints.md").read_text(encoding="utf-8")
    except (OSError, json.JSONDecodeError):
        return False
    verification = manifest.get("verification", {})
    requirements = manifest.get("requirements", {})
    return (
        manifest.get("schema") == "arc-task-124-safe-hints-v1"
        and manifest.get("task") == 124
        and manifest.get("definition") == TASK_124_DEFINITION
        and manifest.get("status") == "verified"
        and all(requirements.get(key) is True for key in (
            "unique_one_edit_value_candidate",
            "unique_one_edit_function_candidate",
            "unique_one_edit_mutable_assignment_candidate",
            "ambiguous_candidates_get_no_hint",
            "distant_candidates_get_no_hint",
            "unrelated_namespaces_get_no_hint",
            "immutable_assignment_candidate_gets_no_hint",
            "grammar_hints_do_not_invent_visibility",
            "text_and_json_are_deterministic",
        ))
        and all("passed" in verification.get(key, "") for key in (
            "focused_tests",
            "related_regressions",
            "full_suite",
            "audit_generation",
            "documentation_links",
            "stage0_manifest",
            "toolchain_lock",
            "compileall",
        ))
        and verification.get("git_diff_check") == "passed"
        and "make the result ambiguous" in policy
        and "exactly one" in policy
        and "Status:** `verified`" in record
        and "verification pending" not in decision
    )


TASK_125_MANIFEST = ROOT / "docs" / "task-125-terminal-color.json"
TASK_125_RECORD = ROOT / "docs" / "task-125-terminal-color.md"
TASK_125_SPEC = ROOT / "spec" / "diagnostic-color.md"
TASK_125_DEFINITION = "Support terminal color with a plain-text fallback."


def task_125_declared_status() -> str:
    """Read Task 125's explicit status without promoting it."""
    try:
        manifest = json.loads(TASK_125_MANIFEST.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return "not_started"
    status = manifest.get("status")
    if status in {"verified", "implemented_not_verified", "partially_implemented", "not_started", "blocked", "deferred"}:
        return status
    return "partially_implemented"


def verify_task_125_focused_tests() -> None:
    """Run the terminal-color and plain-fallback acceptance tests."""
    required = (
        TASK_125_MANIFEST,
        TASK_125_RECORD,
        TASK_125_SPEC,
        ROOT / "decisions" / "0067-task-125-terminal-color.md",
        ROOT / "tests" / "test_task_125_terminal_color.py",
    )
    if not all(path.is_file() for path in required):
        raise RuntimeError("Task 125 requires its policy, manifest, record, decision, and focused tests")
    environment = os.environ.copy()
    environment["ARC_AUDIT_GENERATION"] = "1"
    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_125_terminal_color", "-q"],
        cwd=ROOT,
        env=environment,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError("Task 125 terminal-color acceptance tests failed\n" + details)


def task_125_manifest_is_verified() -> bool:
    """Require color/fallback behavior and every recorded verification gate."""
    try:
        manifest = json.loads(TASK_125_MANIFEST.read_text(encoding="utf-8"))
        record = TASK_125_RECORD.read_text(encoding="utf-8")
        policy = TASK_125_SPEC.read_text(encoding="utf-8")
        decision = (ROOT / "decisions" / "0067-task-125-terminal-color.md").read_text(encoding="utf-8")
    except (OSError, json.JSONDecodeError):
        return False
    verification = manifest.get("verification", {})
    requirements = manifest.get("requirements", {})
    return (
        manifest.get("schema") == "arc-task-125-terminal-color-v1"
        and manifest.get("task") == 125
        and manifest.get("definition") == TASK_125_DEFINITION
        and manifest.get("status") in {"implemented_not_verified", "verified"}
        and all(requirements.get(key) is True for key in (
            "interactive_text_diagnostics_use_color",
            "redirected_text_uses_plain_fallback",
            "no_color_environment_disables_color",
            "dumb_terminal_uses_plain_fallback",
            "json_diagnostics_remain_uncolored",
            "runtime_text_diagnostics_follow_terminal_policy",
            "stable_formatter_default_remains_plain",
        ))
        and all("passed" in verification.get(key, "") for key in (
            "focused_tests",
            "compatibility_tests",
            "related_regressions",
            "full_suite",
            "audit_generation",
            "documentation_links",
            "stage0_manifest",
            "toolchain_lock",
            "compileall",
        ))
        and verification.get("git_diff_check") == "passed"
        and "TTY" in policy
        and "JSON diagnostic payloads are never decorated" in policy
        and TASK_125_DEFINITION in record
        and "## Verification evidence" in decision
    )


TASK_126_MANIFEST = ROOT / "docs" / "task-126-json-diagnostics.json"
TASK_126_RECORD = ROOT / "docs" / "task-126-json-diagnostics.md"
TASK_126_SPEC = ROOT / "spec" / "diagnostics-json.md"
TASK_126_DEFINITION = "Support JSON diagnostics with file, range, code, severity, and message."


def task_126_declared_status() -> str:
    """Read Task 126's explicit status without promoting incomplete evidence."""
    try:
        manifest = json.loads(TASK_126_MANIFEST.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return "not_started"
    status = manifest.get("status")
    if status in {"verified", "implemented_not_verified", "partially_implemented", "not_started", "blocked", "deferred"}:
        return status
    return "partially_implemented"


def verify_task_126_focused_tests() -> None:
    """Run the Task 126 JSON diagnostic contract tests before audit output."""
    required = (
        TASK_126_MANIFEST,
        TASK_126_RECORD,
        TASK_126_SPEC,
        ROOT / "tests" / "test_task_126_json_diagnostics.py",
    )
    if not all(path.is_file() for path in required):
        raise RuntimeError("Task 126 requires its specification, manifest, record, and focused tests")
    environment = os.environ.copy()
    environment["ARC_AUDIT_GENERATION"] = "1"
    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_126_json_diagnostics", "-q"],
        cwd=ROOT,
        env=environment,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError("Task 126 JSON diagnostic acceptance tests failed\n" + details)


def task_126_manifest_is_verified() -> bool:
    """Require every Task 126 output and final verification gate."""
    try:
        manifest = json.loads(TASK_126_MANIFEST.read_text(encoding="utf-8"))
        record = TASK_126_RECORD.read_text(encoding="utf-8")
        specification = TASK_126_SPEC.read_text(encoding="utf-8")
    except (OSError, json.JSONDecodeError):
        return False
    verification = manifest.get("verification", {})
    requirements = manifest.get("requirements", {})
    return (
        manifest.get("schema") == "arc-task-126-json-diagnostics-v1"
        and manifest.get("task") == 126
        and manifest.get("definition") == TASK_126_DEFINITION
        and manifest.get("status") == "verified"
        and all(requirements.get(key) is True for key in (
            "legacy_json_has_file_range_code_severity_message",
            "source_range_is_one_based_and_half_open",
            "editor_envelope_preserves_required_fields",
            "source_loader_error_reports_file_with_null_range",
            "spanless_diagnostic_has_explicit_null_location",
            "json_is_not_terminal_colorized",
            "runtime_output_streams_remain_separate",
        ))
        and all("passed" in verification.get(key, "") for key in (
            "focused_tests",
            "related_regressions",
            "full_suite",
            "audit_generation",
            "documentation_links",
            "stage0_manifest",
            "toolchain_lock",
            "compileall",
        ))
        and verification.get("git_diff_check") == "passed"
        and TASK_126_DEFINITION in " ".join(record.split())
        and "half-open" in specification
    )


TASK_127_MANIFEST = ROOT / "docs" / "task-127-canonical-formatter.json"
TASK_127_RECORD = ROOT / "docs" / "task-127-canonical-formatter.md"
TASK_127_SPEC = ROOT / "spec" / "formatter-style.md"
TASK_127_DEFINITION = (
    "Implement a canonical formatter for whitespace, indentation, braces, "
    "and semicolon placement."
)


def task_127_declared_status() -> str:
    """Read Task 127's explicit status without promoting incomplete evidence."""
    try:
        manifest = json.loads(TASK_127_MANIFEST.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return "not_started"
    status = manifest.get("status")
    if status in {"verified", "implemented_not_verified", "partially_implemented", "not_started", "blocked", "deferred"}:
        return status
    return "partially_implemented"


def verify_task_127_focused_tests() -> None:
    """Run Task 127's canonical formatter contract before audit output."""
    required = (
        TASK_127_MANIFEST,
        TASK_127_RECORD,
        TASK_127_SPEC,
        ROOT / "tests" / "test_task_127_canonical_formatter.py",
        ROOT / "compiler" / "stage0" / "arc0" / "formatter.py",
    )
    if not all(path.is_file() for path in required):
        raise RuntimeError("Task 127 requires its formatter, specification, manifest, record, and focused tests")
    environment = os.environ.copy()
    environment["ARC_AUDIT_GENERATION"] = "1"
    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_127_canonical_formatter", "-q"],
        cwd=ROOT,
        env=environment,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError("Task 127 canonical formatter acceptance tests failed\n" + details)


def task_127_manifest_is_verified() -> bool:
    """Require Task 127's exact style contract, focused tests, and final gates."""
    try:
        manifest = json.loads(TASK_127_MANIFEST.read_text(encoding="utf-8"))
        record = TASK_127_RECORD.read_text(encoding="utf-8")
        specification = TASK_127_SPEC.read_text(encoding="utf-8")
        formatter = (ROOT / "compiler" / "stage0" / "arc0" / "formatter.py").read_text(encoding="utf-8")
    except (OSError, json.JSONDecodeError):
        return False
    verification = manifest.get("verification", {})
    requirements = manifest.get("requirements", {})
    return (
        manifest.get("schema") == "arc-task-127-canonical-formatter-v1"
        and manifest.get("task") == 127
        and manifest.get("definition") == TASK_127_DEFINITION
        and manifest.get("status") == "verified"
        and all(requirements.get(key) is True for key in (
            "canonical_whitespace_and_indentation",
            "canonical_brace_layout_for_supported_blocks",
            "canonical_statement_and_compound_semicolon_placement",
            "canonical_top_level_spacing_and_final_newline",
            "golden_output_tests_cover_declarations_and_control_flow",
        ))
        and all("passed" in verification.get(key, "") for key in (
            "focused_tests",
            "related_regressions",
            "full_suite",
            "documentation_links",
            "stage0_manifest",
            "toolchain_lock",
            "compileall",
        ))
        and verification.get("git_diff_check", "").startswith("passed")
        and TASK_127_DEFINITION in " ".join(record.split())
        and all(term in specification.lower() for term in (
            "four spaces", "opening brace", "closing brace", "semicolon", "final newline"
        ))
        and "def format_program" in formatter
        and "def format_statement" in formatter
    )


TASK_128_MANIFEST = ROOT / "docs" / "task-128-formatter-preservation.json"
TASK_128_RECORD = ROOT / "docs" / "task-128-formatter-preservation.md"
TASK_128_SPEC = ROOT / "spec" / "formatter-preservation.md"
TASK_128_DEFINITION = (
    "Ensure formatting preserves program semantics and does not silently "
    "alter string contents."
)


def task_128_declared_status() -> str:
    """Read Task 128's declared status without promoting incomplete evidence."""
    try:
        manifest = json.loads(TASK_128_MANIFEST.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return "not_started"
    status = manifest.get("status")
    if status in {"verified", "implemented_not_verified", "partially_implemented", "not_started", "blocked", "deferred"}:
        return status
    return "partially_implemented"


def verify_task_128_focused_tests() -> None:
    """Run Task 128's semantic-preservation tests before audit output."""
    required = (
        TASK_128_MANIFEST,
        TASK_128_RECORD,
        TASK_128_SPEC,
        ROOT / "tests" / "test_task_128_formatter_semantics.py",
        ROOT / "compiler" / "stage0" / "arc0" / "formatter.py",
    )
    if not all(path.is_file() for path in required):
        raise RuntimeError("Task 128 requires its formatter, specification, manifest, record, and focused tests")
    environment = os.environ.copy()
    environment["ARC_AUDIT_GENERATION"] = "1"
    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_128_formatter_semantics", "-q"],
        cwd=ROOT,
        env=environment,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError("Task 128 formatter preservation tests failed\n" + details)


def task_128_manifest_is_verified() -> bool:
    """Require semantic, literal-value, and complete Task 128 verification evidence."""
    try:
        manifest = json.loads(TASK_128_MANIFEST.read_text(encoding="utf-8"))
        record = TASK_128_RECORD.read_text(encoding="utf-8")
        specification = TASK_128_SPEC.read_text(encoding="utf-8").lower()
        formatter = (ROOT / "compiler" / "stage0" / "arc0" / "formatter.py").read_text(encoding="utf-8")
    except (OSError, json.JSONDecodeError):
        return False
    verification = manifest.get("verification", {})
    requirements = manifest.get("requirements", {})
    return (
        manifest.get("schema") == "arc-task-128-formatter-preservation-v1"
        and manifest.get("task") == 128
        and manifest.get("definition") == TASK_128_DEFINITION
        and manifest.get("status") == "verified"
        and all(requirements.get(key) is True for key in (
            "formatted_program_keeps_reference_output_and_exit_value",
            "normal_and_raw_string_contents_are_preserved",
            "interpolation_unicode_and_literal_braces_are_preserved",
            "character_escape_values_remain_valid_and_unchanged",
            "acceptance_tests_compare_original_and_formatted_programs",
        ))
        and all("passed" in verification.get(key, "") for key in (
            "focused_tests",
            "related_regressions",
            "full_suite",
            "documentation_links",
            "stage0_manifest",
            "toolchain_lock",
            "compileall",
        ))
        and verification.get("git_diff_check", "").startswith("passed")
        and TASK_128_DEFINITION in " ".join(record.split())
        and all(term in specification for term in (
            "reference evaluator", "raw strings", "interpolation", "character literals"
        ))
        and "value.replace(\"\\\\\", \"\\\\\\\\\")" in formatter
    )


TASK_129_MANIFEST = ROOT / "docs" / "task-129-formatter-idempotence.json"
TASK_129_RECORD = ROOT / "docs" / "task-129-formatter-idempotence.md"
TASK_129_SPEC = ROOT / "spec" / "formatter-idempotence.md"
TASK_129_TESTS = ROOT / "tests" / "test_task_129_formatter_idempotence.py"
TASK_129_DEFINITION = (
    "Add formatter idempotence tests: formatting an already formatted file "
    "changes nothing."
)


def task_129_declared_status() -> str:
    """Read Task 129's status without promoting incomplete evidence."""
    try:
        manifest = json.loads(TASK_129_MANIFEST.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return "not_started"
    status = manifest.get("status")
    if status in {"verified", "implemented_not_verified", "partially_implemented", "not_started", "blocked", "deferred"}:
        return status
    return "partially_implemented"


def verify_task_129_focused_tests() -> None:
    """Run Task 129's idempotence corpus before generating audit output."""
    required = (TASK_129_MANIFEST, TASK_129_RECORD, TASK_129_SPEC, TASK_129_TESTS)
    if not all(path.is_file() for path in required):
        raise RuntimeError("Task 129 requires its idempotence policy, manifest, record, and focused tests")
    environment = os.environ.copy()
    environment["ARC_AUDIT_GENERATION"] = "1"
    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_129_formatter_idempotence", "-q"],
        cwd=ROOT,
        env=environment,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError("Task 129 formatter idempotence tests failed\n" + details)


def task_129_manifest_is_verified() -> bool:
    """Require whole-example byte-idempotence tests and complete Task 129 evidence."""
    try:
        manifest = json.loads(TASK_129_MANIFEST.read_text(encoding="utf-8"))
        record = TASK_129_RECORD.read_text(encoding="utf-8")
        specification = TASK_129_SPEC.read_text(encoding="utf-8").lower()
        tests = TASK_129_TESTS.read_text(encoding="utf-8")
    except (OSError, json.JSONDecodeError):
        return False
    verification = manifest.get("verification", {})
    requirements = manifest.get("requirements", {})
    try:
        example_count = len(list((ROOT / "examples").rglob("*.Arc")))
    except OSError:
        return False
    return (
        manifest.get("schema") == "arc-task-129-formatter-idempotence-v1"
        and manifest.get("task") == 129
        and manifest.get("definition") == TASK_129_DEFINITION
        and manifest.get("status") == "verified"
        and all(requirements.get(key) is True for key in (
            "dedicated_idempotence_acceptance_tests_exist",
            "every_current_arc_reference_example_is_discovered",
            "first_and_second_output_utf8_bytes_match",
            "control_flow_and_nested_blocks_are_covered",
            "normal_raw_interpolated_unicode_and_character_literals_are_covered",
            "example_sources_use_the_canonical_source_loader",
        ))
        and all("passed" in verification.get(key, "") for key in (
            "focused_tests",
            "related_regressions",
            "full_suite",
            "documentation_links",
            "stage0_manifest",
            "toolchain_lock",
            "compileall",
        ))
        and verification.get("git_diff_check", "").startswith("passed")
        and TASK_129_DEFINITION in " ".join(record.split())
        and example_count > 0
        and manifest.get("implementation", {}).get("examples_current_count") == example_count
        and all(term in specification for term in (
            "idempotence", "beginner reference example", "utf-8 bytes", "load_source_file"
        ))
        and 'rglob("*.Arc")' in tests
        and "load_source_file(path).text" in tests
        and 'second.encode("utf-8"), first.encode("utf-8")' in tests
    )


TASK_130_MANIFEST = ROOT / "docs" / "task-130-formatter-round-trip.json"
TASK_130_RECORD = ROOT / "docs" / "task-130-formatter-round-trip.md"
TASK_130_SPEC = ROOT / "spec" / "formatter-round-trip.md"
TASK_130_TESTS = ROOT / "tests" / "test_task_130_formatter_round_trip.py"
TASK_130_DEFINITION = (
    "Add formatter round-trip tests: formatting and reparsing preserves the AST."
)


def task_130_declared_status() -> str:
    """Read Task 130's declared state without promoting incomplete evidence."""
    try:
        manifest = json.loads(TASK_130_MANIFEST.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return "not_started"
    status = manifest.get("status")
    if status in {"verified", "implemented_not_verified", "partially_implemented", "not_started", "blocked", "deferred"}:
        return status
    return "partially_implemented"


def verify_task_130_focused_tests() -> None:
    """Run Task 130's AST round-trip corpus before generating audit output."""
    required = (TASK_130_MANIFEST, TASK_130_RECORD, TASK_130_SPEC, TASK_130_TESTS)
    if not all(path.is_file() for path in required):
        raise RuntimeError("Task 130 requires its round-trip policy, manifest, record, and focused tests")
    environment = os.environ.copy()
    environment["ARC_AUDIT_GENERATION"] = "1"
    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_130_formatter_round_trip", "-q"],
        cwd=ROOT,
        env=environment,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError("Task 130 formatter AST round-trip tests failed\n" + details)


def task_130_manifest_is_verified() -> bool:
    """Require structural AST round-trips and the full Task 130 evidence gate."""
    try:
        manifest = json.loads(TASK_130_MANIFEST.read_text(encoding="utf-8"))
        record = TASK_130_RECORD.read_text(encoding="utf-8")
        specification = " ".join(TASK_130_SPEC.read_text(encoding="utf-8").split()).lower()
        tests = TASK_130_TESTS.read_text(encoding="utf-8")
        formatter = (ROOT / "compiler" / "stage0" / "arc0" / "formatter.py").read_text(encoding="utf-8")
    except (OSError, json.JSONDecodeError):
        return False
    verification = manifest.get("verification", {})
    requirements = manifest.get("requirements", {})
    try:
        example_count = len(list((ROOT / "examples").rglob("*.Arc")))
    except OSError:
        return False
    return (
        manifest.get("schema") == "arc-task-130-formatter-round-trip-v1"
        and manifest.get("task") == 130
        and manifest.get("definition") == TASK_130_DEFINITION
        and manifest.get("status") == "verified"
        and all(requirements.get(key) is True for key in (
            "dedicated_ast_round_trip_acceptance_tests_exist",
            "every_current_arc_reference_example_is_discovered",
            "round_trip_compares_all_ast_fields_except_source_spans",
            "reparsed_formatted_sources_have_no_errors",
            "documentation_metadata_is_preserved",
            "control_flow_expressions_and_literals_are_covered",
            "examples_use_the_canonical_source_loader",
            "task_129_idempotence_and_task_131_cli_scope_remain_separate",
        ))
        and all("passed" in verification.get(key, "") for key in (
            "focused_tests",
            "related_regressions",
            "full_suite",
            "documentation_links",
            "stage0_manifest",
            "toolchain_lock",
            "compileall",
        ))
        and verification.get("git_diff_check", "").startswith("passed")
        and TASK_130_DEFINITION in " ".join(record.split())
        and example_count > 0
        and manifest.get("implementation", {}).get("examples_current_count") == example_count
        and all(term in specification for term in (
            "ast_to_data", "source spans", "documentation", "load_source_file"
        ))
        and 'rglob("*.Arc")' in tests
        and "load_source_file(path).text" in tests
        and "ast_to_data(reparsed.program), ast_to_data(original.program)" in tests
        and "def _format_documentation" in formatter
    )


TASK_131_MANIFEST = ROOT / "docs" / "task-131-formatter-cli.json"
TASK_131_RECORD = ROOT / "docs" / "task-131-formatter-cli.md"
TASK_131_SPEC = ROOT / "spec" / "formatter-cli.md"
TASK_131_TESTS = ROOT / "tests" / "test_task_131_formatter_cli.py"
TASK_131_CLI = ROOT / "compiler" / "stage0" / "arc0" / "cli.py"
TASK_131_DEFINITION = "Add `arc fmt --check` and `arc fmt` commands."


def task_131_declared_status() -> str:
    """Read Task 131's declared state without promoting incomplete evidence."""
    try:
        manifest = json.loads(TASK_131_MANIFEST.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return "not_started"
    status = manifest.get("status")
    if status in {"verified", "implemented_not_verified", "partially_implemented", "not_started", "blocked", "deferred"}:
        return status
    return "partially_implemented"


def verify_task_131_focused_tests() -> None:
    """Run Task 131's real CLI acceptance tests before generating audit output."""
    required = (TASK_131_MANIFEST, TASK_131_RECORD, TASK_131_SPEC, TASK_131_TESTS, TASK_131_CLI)
    if not all(path.is_file() for path in required):
        raise RuntimeError("Task 131 requires its CLI policy, manifest, record, implementation, and focused tests")
    environment = os.environ.copy()
    environment["ARC_AUDIT_GENERATION"] = "1"
    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_131_formatter_cli", "-q"],
        cwd=ROOT,
        env=environment,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError("Task 131 formatter CLI tests failed\n" + details)


def task_131_manifest_is_verified() -> bool:
    """Require command behavior tests and all Task 131 completion gates."""
    try:
        manifest = json.loads(TASK_131_MANIFEST.read_text(encoding="utf-8"))
        record = " ".join(TASK_131_RECORD.read_text(encoding="utf-8").split())
        specification = " ".join(TASK_131_SPEC.read_text(encoding="utf-8").split()).lower()
        tests = TASK_131_TESTS.read_text(encoding="utf-8")
        cli = TASK_131_CLI.read_text(encoding="utf-8")
    except (OSError, json.JSONDecodeError):
        return False
    verification = manifest.get("verification", {})
    requirements = manifest.get("requirements", {})
    return (
        manifest.get("schema") == "arc-task-131-formatter-cli-v1"
        and manifest.get("task") == 131
        and manifest.get("definition") == TASK_131_DEFINITION
        and manifest.get("status") == "verified"
        and all(requirements.get(key) is True for key in (
            "fmt_command_formats_and_writes_source",
            "check_flag_before_or_after_source_is_accepted",
            "check_compares_exact_canonical_utf8_bytes",
            "check_reports_unformatted_source_without_modifying_it",
            "check_rejects_crlf_and_bom_bytes_without_writing",
            "git_checkout_preserves_lf_for_arc_sources",
            "format_writes_canonical_lf_output",
            "invalid_source_reports_diagnostics_without_overwriting",
            "missing_source_reports_load_diagnostic_and_does_not_create_file",
            "stage0_module_entry_is_not_misrepresented_as_native_arc",
        ))
        and all("passed" in verification.get(key, "").lower() for key in (
            "focused_tests",
            "related_regressions",
            "full_suite",
            "audit_generation",
            "documentation_links",
            "stage0_manifest",
            "toolchain_lock",
            "compileall",
        ))
        and verification.get("git_diff_check", "").lower().startswith("passed")
        and TASK_131_DEFINITION in record
        and manifest.get("implementation", {}).get("stage0_invocation") == "python -m compiler.stage0.arc0"
        and all(term in specification for term in (
            "canonical formatter",
            "original file bytes",
            "never modifies",
            "lf line endings",
            "missing or unreadable",
        ))
        and 'fmt.add_argument("source"' in cli
        and 'fmt.add_argument("--check"' in cli
        and "formatted.encode(\"utf-8\") != original_bytes" in cli
        and 'Path(args.source).write_bytes(formatted.encode("utf-8"))' in cli
        and "*.Arc text eol=lf" in (ROOT / ".gitattributes").read_text(encoding="utf-8")
        and 'self.run_cli("fmt", "--check", str(path))' in tests
        and 'self.run_cli("fmt", str(path), "--check")' in tests
        and '"UTF8_BOM"' in tests
        and '"eol", "--", relative' in tests
        and "assertEqual(path.read_bytes(), original)" in tests
        and '"ARC324"' in tests
        and '"ARC002"' in tests
        and '"ARC004"' in tests
        and "unreadable.is_dir()" in tests
    )


TASK_132_MANIFEST = ROOT / "docs" / "task-132-diagnostic-regressions.json"
TASK_132_RECORD = ROOT / "docs" / "task-132-diagnostic-regressions.md"
TASK_132_SPEC = ROOT / "spec" / "diagnostic-regression-corpus.md"
TASK_132_TESTS = ROOT / "tests" / "test_task_132_diagnostic_regressions.py"
TASK_132_DIAGNOSTICS = ROOT / "compiler" / "stage0" / "arc0" / "diagnostics.py"
TASK_132_DEFINITION = "Add a diagnostic regression corpus and prevent message changes from hiding diagnostic categories."


def task_132_declared_status() -> str:
    """Read Task132's declared state without promoting incomplete evidence."""
    try:
        manifest = json.loads(TASK_132_MANIFEST.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return "not_started"
    status = manifest.get("status")
    if status in {"verified", "implemented_not_verified", "partially_implemented", "not_started", "blocked", "deferred"}:
        return status
    return "partially_implemented"


def verify_task_132_focused_tests() -> None:
    """Run the diagnostic corpus acceptance tests before generating audit output."""
    required = (TASK_132_MANIFEST, TASK_132_RECORD, TASK_132_SPEC, TASK_132_TESTS, TASK_132_DIAGNOSTICS)
    if not all(path.is_file() for path in required):
        raise RuntimeError("Task132 requires its frozen corpus, policy, evidence record, implementation, and tests")
    environment = os.environ.copy()
    environment["ARC_AUDIT_GENERATION"] = "1"
    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_132_diagnostic_regressions", "-q"],
        cwd=ROOT,
        env=environment,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError("Task132 diagnostic regression tests failed\n" + details)


def task_132_manifest_is_verified() -> bool:
    """Require all frozen diagnostic categories and Task132 completion gates."""
    try:
        manifest = json.loads(TASK_132_MANIFEST.read_text(encoding="utf-8"))
        record = " ".join(TASK_132_RECORD.read_text(encoding="utf-8").split())
        specification = " ".join(TASK_132_SPEC.read_text(encoding="utf-8").split()).lower()
        tests = TASK_132_TESTS.read_text(encoding="utf-8")
        diagnostics = TASK_132_DIAGNOSTICS.read_text(encoding="utf-8")
    except (OSError, json.JSONDecodeError):
        return False
    verification = manifest.get("verification", {})
    requirements = manifest.get("requirements", {})
    return (
        manifest.get("schema") == "arc-task-132-diagnostic-regressions-v1"
        and manifest.get("task") == 132
        and manifest.get("definition") == TASK_132_DEFINITION
        and manifest.get("status") == "verified"
        and manifest.get("fixture_corpus_count") == 100
        and len(manifest.get("fixture_cases", [])) == 100
        and all(requirements.get(key) is True for key in (
            "all_task_68_invalid_fixtures_have_frozen_code_category_severity_and_range",
            "category_assertions_do_not_infer_from_message_text",
            "message_only_changes_do_not_change_category",
            "cli_json_covers_source_lexical_syntax_semantic_runtime_and_compiler_categories",
            "internal_category_is_explicitly_covered_at_serialization_model_seam",
            "reference_evaluator_is_not_misrepresented_as_native_compilation",
        ))
        and all("passed" in verification.get(key, "").lower() for key in (
            "test_first_red",
            "focused_tests",
            "related_regressions",
            "full_suite",
            "audit_generation",
            "documentation_links",
            "stage0_manifest",
            "toolchain_lock",
            "compileall",
        ))
        and verification.get("git_diff_check", "").lower().startswith("passed")
        and TASK_132_DEFINITION in record
        and "category expectations are independent of message text" in manifest.get("stability_rule", "")
        and "all 100 invalid arc source fixtures from task68" in specification
        and "reference evaluator" in specification
        and "EXPECTED_RANGE_CATEGORIES" in tests
        and "test_category_is_code_based_when_message_wording_changes" in tests
        and "test_cli_json_categories_are_independent_of_diagnostic_messages" in tests
        and "category = metadata.category" in diagnostics
        and all(case.get("diagnostic", {}).get("category") for case in manifest.get("fixture_cases", []))
    )


TASK_133_MANIFEST = ROOT / "docs" / "task-133-symbol-tables.json"
TASK_133_RECORD = ROOT / "docs" / "task-133-symbol-tables.md"
TASK_133_TESTS = ROOT / "tests" / "test_task_133_symbol_tables.py"
TASK_133_SEMANTICS = ROOT / "compiler" / "stage0" / "arc0" / "semantics.py"
TASK_133_SCOPE_POLICY = ROOT / "spec" / "binding-policy.md"
TASK_133_DEFINITION = "Implement symbol tables and lexical scope stacks."


def task_133_declared_status() -> str:
    """Read Task133's declared state without promoting incomplete evidence."""
    try:
        manifest = json.loads(TASK_133_MANIFEST.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return "not_started"
    status = manifest.get("status")
    if status in {"verified", "implemented_not_verified", "partially_implemented", "not_started", "blocked", "deferred"}:
        return status
    return "partially_implemented"


def verify_task_133_focused_tests() -> None:
    """Run Task133's public-seam scope tests before generating audit output."""
    required = (TASK_133_MANIFEST, TASK_133_RECORD, TASK_133_TESTS, TASK_133_SEMANTICS, TASK_133_SCOPE_POLICY)
    if not all(path.is_file() for path in required):
        raise RuntimeError("Task133 requires its scope evidence, semantic implementation, policy, and focused tests")
    environment = os.environ.copy()
    environment["ARC_AUDIT_GENERATION"] = "1"
    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_133_symbol_tables", "-q"],
        cwd=ROOT,
        env=environment,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError("Task133 symbol-table tests failed\n" + details)


def task_133_manifest_is_verified() -> bool:
    """Require behavioral scope evidence and all Task133 completion gates."""
    try:
        manifest = json.loads(TASK_133_MANIFEST.read_text(encoding="utf-8"))
        record = " ".join(TASK_133_RECORD.read_text(encoding="utf-8").split()).lower()
        semantics = TASK_133_SEMANTICS.read_text(encoding="utf-8")
        policy = " ".join(TASK_133_SCOPE_POLICY.read_text(encoding="utf-8").split()).lower()
        tests = TASK_133_TESTS.read_text(encoding="utf-8")
    except (OSError, json.JSONDecodeError):
        return False
    verification = manifest.get("verification", {})
    requirements = manifest.get("requirements", {})
    return (
        manifest.get("schema") == "arc-task-133-symbol-tables-v1"
        and manifest.get("task") == 133
        and manifest.get("definition") == TASK_133_DEFINITION
        and manifest.get("status") == "verified"
        and all(requirements.get(key) is True for key in (
            "each_scope_owns_a_symbol_map_and_optional_parent",
            "lookup_walks_nearest_scope_to_outer_scopes",
            "function_body_and_nested_blocks_use_child_scopes",
            "sibling_and_nested_shadowing_preserve_outer_bindings",
            "shadow_initializer_resolves_existing_outer_symbol",
            "repeat_each_bindings_are_body_visible_and_do_not_leak",
            "existing_binding_policy_remains_authoritative",
        ))
        and all("passed" in verification.get(key, "").lower() for key in (
            "test_first_red",
            "focused_tests",
            "related_regressions",
            "full_suite",
            "audit_generation",
            "documentation_links",
            "stage0_manifest",
            "toolchain_lock",
            "compileall",
        ))
        and verification.get("git_diff_check", "").lower().startswith("passed")
        and TASK_133_DEFINITION.lower() in record
        and all(item in semantics for item in (
            "class Symbol:",
            "class Scope:",
            "self.parent = parent",
            "self.values: dict[str, Symbol] = {}",
            "def declare(self, symbol: Symbol)",
            "def lookup(self, name: str)",
        ))
        and "each block creates a child scope" in policy
        and "nearest binding wins" in policy
        and "test_nested_and_sibling_scopes_resolve_nearest_binding_without_leaking" in tests
        and "test_function_parameter_is_visible_to_body_scope_shadow_initializer" in tests
        and "test_repeat_each_symbols_are_visible_in_body_and_not_after_loop" in tests
        and all(f"task{number}" in record for number in (134, 135, 136))
    )


TASK_134_MANIFEST = ROOT / "docs" / "task-134-declaration-registration.json"
TASK_134_RECORD = ROOT / "docs" / "task-134-declaration-registration.md"
TASK_134_TESTS = ROOT / "tests" / "test_task_134_declaration_registration.py"
TASK_134_SEMANTICS = ROOT / "compiler" / "stage0" / "arc0" / "semantics.py"
TASK_134_MODULE_POLICY = ROOT / "spec" / "source-module-policy.md"
TASK_134_BINDING_POLICY = ROOT / "spec" / "binding-policy.md"
TASK_134_DEFINITION = "Implement module-level and function-level declaration registration."


def task_134_declared_status() -> str:
    """Read Task134's declared state without promoting incomplete evidence."""
    try:
        manifest = json.loads(TASK_134_MANIFEST.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return "not_started"
    status = manifest.get("status")
    if status in {"verified", "implemented_not_verified", "partially_implemented", "not_started", "blocked", "deferred"}:
        return status
    return "partially_implemented"


def verify_task_134_focused_tests() -> None:
    """Run Task134's registration acceptance tests before generating audit output."""
    required = (
        TASK_134_MANIFEST,
        TASK_134_RECORD,
        TASK_134_TESTS,
        TASK_134_SEMANTICS,
        TASK_134_MODULE_POLICY,
        TASK_134_BINDING_POLICY,
    )
    if not all(path.is_file() for path in required):
        raise RuntimeError("Task134 requires its registration evidence, implementation, policies, and focused tests")
    environment = os.environ.copy()
    environment["ARC_AUDIT_GENERATION"] = "1"
    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_134_declaration_registration", "-q"],
        cwd=ROOT,
        env=environment,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError("Task134 declaration-registration tests failed\n" + details)


def task_134_manifest_is_verified() -> bool:
    """Require direct evidence for both registration scopes and preserved policy."""
    try:
        manifest = json.loads(TASK_134_MANIFEST.read_text(encoding="utf-8"))
        record = " ".join(TASK_134_RECORD.read_text(encoding="utf-8").split()).lower()
        semantics = TASK_134_SEMANTICS.read_text(encoding="utf-8")
        module_policy = " ".join(TASK_134_MODULE_POLICY.read_text(encoding="utf-8").split()).lower()
        binding_policy = " ".join(TASK_134_BINDING_POLICY.read_text(encoding="utf-8").split()).lower()
        tests = TASK_134_TESTS.read_text(encoding="utf-8")
    except (OSError, json.JSONDecodeError):
        return False
    verification = manifest.get("verification", {})
    requirements = manifest.get("requirements", {})
    return (
        manifest.get("schema") == "arc-task-134-declaration-registration-v1"
        and manifest.get("task") == 134
        and manifest.get("definition") == TASK_134_DEFINITION
        and manifest.get("status") == "verified"
        and all(requirements.get(key) is True for key in (
            "single_compilation_unit_policy_remains_authoritative",
            "module_values_use_global_scope_and_keep_sequential_visibility",
            "function_signatures_register_before_function_bodies",
            "parameters_and_locals_register_in_function_scopes",
            "function_and_value_namespaces_remain_distinct",
            "duplicate_and_unknown_name_tasks_remain_separate",
        ))
        and all("passed" in verification.get(key, "").lower() for key in (
            "test_first_red",
            "focused_tests",
            "related_regressions",
            "full_suite",
            "audit_generation",
            "documentation_links",
            "stage0_manifest",
            "toolchain_lock",
            "compileall",
        ))
        and verification.get("git_diff_check", "").lower().startswith("passed")
        and TASK_134_DEFINITION.lower() in record
        and "single compilation unit" in record
        and "task135" in record
        and "task136" in record
        and "accepts one source file per command invocation" in module_policy
        and "function signatures are collected before function bodies" in binding_policy
        and "value declarations are sequential" in binding_policy
        and "a value binding and a function may share a spelling" in binding_policy
        and "self.functions: dict[str, FunctionSignature] = {}" in semantics
        and "self.global_scope = Scope()" in semantics
        and "self.functions[declaration.name] = FunctionSignature" in semantics
        and "scope = Scope(self.global_scope)" in semantics
        and "scope.declare(Symbol(parameter.name" in semantics
        and "scope.declare(Symbol(declaration.name" in semantics
        and all(item in tests for item in (
            "test_module_value_and_function_local_are_registered_and_resolvable",
            "test_function_signatures_are_registered_before_bodies_for_forward_calls",
            "test_parameters_and_locals_are_registered_in_separate_function_scopes",
            "test_module_value_and_function_namespaces_remain_distinct",
        ))
    )


TASK_137_MANIFEST = ROOT / "docs" / "task-137-declaration-before-use.json"
TASK_137_RECORD = ROOT / "docs" / "task-137-declaration-before-use.md"
TASK_137_TESTS = ROOT / "tests" / "test_task_137_declaration_before_use.py"
TASK_137_SEMANTICS = ROOT / "compiler" / "stage0" / "arc0" / "semantics.py"
TASK_137_BINDING_POLICY = ROOT / "spec" / "binding-policy.md"
TASK_137_DEFINITION = "Enforce declaration-before-use if that is the frozen language rule."


def task_137_declared_status() -> str:
    """Read Task137's declared state without promoting incomplete evidence."""
    try:
        manifest = json.loads(TASK_137_MANIFEST.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return "not_started"
    status = manifest.get("status")
    if status in {"verified", "implemented_not_verified", "partially_implemented", "not_started", "blocked", "deferred"}:
        return status
    return "partially_implemented"


def verify_task_137_focused_tests() -> None:
    """Run Task137's declaration-order acceptance tests before audit generation."""
    required = (
        TASK_137_MANIFEST,
        TASK_137_RECORD,
        TASK_137_TESTS,
        TASK_137_SEMANTICS,
        TASK_137_BINDING_POLICY,
    )
    if not all(path.is_file() for path in required):
        raise RuntimeError("Task137 requires its policy, implementation, acceptance tests, and evidence record")
    environment = os.environ.copy()
    environment["ARC_AUDIT_GENERATION"] = "1"
    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_137_declaration_before_use", "-q"],
        cwd=ROOT,
        env=environment,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError("Task137 declaration-before-use tests failed\n" + details)


def task_137_manifest_is_verified() -> bool:
    """Require direct behavior, policy, evidence, and verification gates for Task137."""
    try:
        manifest = json.loads(TASK_137_MANIFEST.read_text(encoding="utf-8"))
        record = " ".join(TASK_137_RECORD.read_text(encoding="utf-8").split()).lower()
        semantics = TASK_137_SEMANTICS.read_text(encoding="utf-8")
        binding_policy = " ".join(TASK_137_BINDING_POLICY.read_text(encoding="utf-8").split()).lower()
        tests = TASK_137_TESTS.read_text(encoding="utf-8")
    except (OSError, json.JSONDecodeError):
        return False
    verification = manifest.get("verification", {})
    requirements = manifest.get("requirements", {})
    return (
        manifest.get("schema") == "arc-task-137-declaration-before-use-v1"
        and manifest.get("task") == 137
        and manifest.get("definition") == TASK_137_DEFINITION
        and manifest.get("status") == "verified"
        and all(requirements.get(key) is True for key in (
            "verified_task50_policy_freezes_sequential_value_declarations",
            "local_value_read_before_declaration_is_rejected",
            "module_value_read_before_declaration_is_rejected",
            "unknown_predeclaration_value_reports_arc324",
            "self_initialization_keeps_arc353_distinct",
            "function_forward_calls_remain_valid",
            "authoritative_syntax_and_binding_policy_are_preserved",
            "python_remains_temporary_stage0_and_evaluator_is_separate",
        ))
        and all("passed" in verification.get(key, "").lower() for key in (
            "test_first_red",
            "focused_tests",
            "related_regressions",
            "full_suite",
            "audit_generation",
            "documentation_links",
            "stage0_manifest",
            "toolchain_lock",
            "compileall",
        ))
        and verification.get("git_diff_check", "").lower().startswith("passed")
        and TASK_137_DEFINITION.lower() in record
        and "task 50" in record
        and "arc324" in record
        and "arc353" in record
        and "forward" in record
        and "value declarations are sequential" in binding_policy
        and "produces `arc324`" in binding_policy
        and "self-read during its own initializer" in binding_policy
        and "function signatures are collected before function bodies" in binding_policy
        and "self.functions[declaration.name] = FunctionSignature" in semantics
        and "self.check_variable(declaration, self.global_scope)" in semantics
        and "scope.lookup(expression.value)" in semantics
        and '"ARC353"' in semantics
        and '"ARC324"' in semantics
        and all(item in tests for item in (
            "test_local_value_is_unavailable_before_its_declaration",
            "test_global_value_is_unavailable_before_its_declaration",
            "test_self_read_in_initializer_keeps_its_distinct_diagnostic",
            "test_function_forward_reference_is_not_a_value_declaration_exception",
        ))
    )


TASK_138_MANIFEST = ROOT / "docs" / "task-138-var-const-mutability.json"
TASK_138_RECORD = ROOT / "docs" / "task-138-var-const-mutability.md"
TASK_138_TESTS = ROOT / "tests" / "test_task_138_var_const_mutability.py"
TASK_138_SEMANTICS = ROOT / "compiler" / "stage0" / "arc0" / "semantics.py"
TASK_138_BINDING_POLICY = ROOT / "spec" / "binding-policy.md"
TASK_138_DEFINITION = "Enforce `var` mutability and `const` reassignment restrictions."


def task_138_declared_status() -> str:
    """Read Task138's declared state without promoting incomplete evidence."""
    try:
        manifest = json.loads(TASK_138_MANIFEST.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return "not_started"
    status = manifest.get("status")
    if status in {"verified", "implemented_not_verified", "partially_implemented", "not_started", "blocked", "deferred"}:
        return status
    return "partially_implemented"


def verify_task_138_focused_tests() -> None:
    """Run Task138's mutable/immutable binding acceptance tests before audit generation."""
    required = (
        TASK_138_MANIFEST,
        TASK_138_RECORD,
        TASK_138_TESTS,
        TASK_138_SEMANTICS,
        TASK_138_BINDING_POLICY,
    )
    if not all(path.is_file() for path in required):
        raise RuntimeError("Task138 requires its policy, implementation, acceptance tests, and evidence record")
    environment = os.environ.copy()
    environment["ARC_AUDIT_GENERATION"] = "1"
    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_138_var_const_mutability", "-q"],
        cwd=ROOT,
        env=environment,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError("Task138 var/const mutability tests failed\n" + details)


def task_138_manifest_is_verified() -> bool:
    """Require direct reassignment coverage and preserved Task49 policy for Task138."""
    try:
        manifest = json.loads(TASK_138_MANIFEST.read_text(encoding="utf-8"))
        record = " ".join(TASK_138_RECORD.read_text(encoding="utf-8").split()).lower()
        semantics = TASK_138_SEMANTICS.read_text(encoding="utf-8")
        binding_policy = " ".join(TASK_138_BINDING_POLICY.read_text(encoding="utf-8").split()).lower()
        tests = TASK_138_TESTS.read_text(encoding="utf-8")
    except (OSError, json.JSONDecodeError):
        return False
    verification = manifest.get("verification", {})
    requirements = manifest.get("requirements", {})
    return (
        manifest.get("schema") == "arc-task-138-var-const-mutability-v1"
        and manifest.get("task") == 138
        and manifest.get("definition") == TASK_138_DEFINITION
        and manifest.get("status") == "verified"
        and all(requirements.get(key) is True for key in (
            "verified_task49_mutability_policy_remains_authoritative",
            "var_bindings_accept_simple_and_compound_reassignment",
            "const_local_simple_reassignment_is_rejected",
            "const_global_simple_reassignment_is_rejected",
            "all_five_const_compound_reassignments_are_rejected",
            "immutable_named_lvalues_report_arc345",
            "tasks139_and140_remain_separate",
            "python_remains_temporary_stage0_and_evaluator_is_separate",
        ))
        and all("passed" in verification.get(key, "").lower() for key in (
            "test_first_red",
            "focused_tests",
            "related_regressions",
            "full_suite",
            "audit_generation",
            "documentation_links",
            "stage0_manifest",
            "toolchain_lock",
            "compileall",
        ))
        and verification.get("git_diff_check", "").lower().startswith("passed")
        and TASK_138_DEFINITION.lower() in record
        and "task49" in record
        and "arc345" in record
        and "`var` bindings and function parameters are mutable" in binding_policy
        and "`const` bindings" in binding_policy
        and "immutable targets use `arc345`" in binding_policy
        and "scope.declare(symbol(declaration.name, declared, not declaration.is_const".lower() in semantics.lower()
        and "if not symbol.mutable" in semantics
        and 'self.diagnostics.add("ARC345"' in semantics
        and "target_type = self.check_lvalue(expression.target, scope)" in semantics
        and all(item in tests for item in (
            "test_var_accepts_simple_and_all_frozen_compound_reassignments",
            "test_const_simple_reassignment_is_rejected_for_local_and_global_bindings",
            "test_const_rejects_each_compound_reassignment_with_arc345",
        ))
    )


TASK_139_MANIFEST = ROOT / "docs" / "task-139-parameter-binding.json"
TASK_139_RECORD = ROOT / "docs" / "task-139-parameter-binding.md"
TASK_139_TESTS = ROOT / "tests" / "test_task_139_parameter_binding.py"
TASK_139_SEMANTICS = ROOT / "compiler" / "stage0" / "arc0" / "semantics.py"
TASK_139_DEFINITION = "Implement parameter binding and argument-count checking."


def task_139_declared_status() -> str:
    """Read Task139's declared status without promoting incomplete evidence."""
    try:
        manifest = json.loads(TASK_139_MANIFEST.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return "not_started"
    status = manifest.get("status")
    if status in {"verified", "implemented_not_verified", "partially_implemented", "not_started", "blocked", "deferred"}:
        return status
    return "partially_implemented"


def verify_task_139_focused_tests() -> None:
    """Run Task139's parameter-binding and arity acceptance corpus."""
    required = (TASK_139_MANIFEST, TASK_139_RECORD, TASK_139_TESTS, TASK_139_SEMANTICS)
    if not all(path.is_file() for path in required):
        raise RuntimeError("Task139 requires its parameter implementation, acceptance tests, and evidence record")
    environment = os.environ.copy()
    environment["ARC_AUDIT_GENERATION"] = "1"
    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_139_parameter_binding", "-q"],
        cwd=ROOT,
        env=environment,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError("Task139 parameter-binding tests failed\n" + details)


def task_139_manifest_is_verified() -> bool:
    """Require direct parameter-scope, arity, duplicate, and type evidence."""
    try:
        manifest = json.loads(TASK_139_MANIFEST.read_text(encoding="utf-8"))
        record = " ".join(TASK_139_RECORD.read_text(encoding="utf-8").split()).lower()
        semantics = TASK_139_SEMANTICS.read_text(encoding="utf-8")
        tests = TASK_139_TESTS.read_text(encoding="utf-8")
    except (OSError, json.JSONDecodeError):
        return False
    verification = manifest.get("verification", {})
    requirements = manifest.get("requirements", {})
    return (
        manifest.get("schema") == "arc-task-139-parameter-binding-v1"
        and manifest.get("task") == 139
        and manifest.get("definition") == TASK_139_DEFINITION
        and manifest.get("status") == "verified"
        and all(requirements.get(key) is True for key in (
            "ordered_arguments_bind_to_corresponding_parameters",
            "parameters_are_bound_with_declared_types",
            "parameter_scope_is_local_to_declaring_function",
            "parameter_mutability_preserves_task49_policy",
            "too_few_and_too_many_arguments_report_arc341",
            "zero_parameter_functions_require_zero_arguments",
            "duplicate_parameter_names_report_arc307",
            "argument_type_mismatches_report_arc342",
            "task50_scope_and_task108_call_syntax_remain_authoritative",
            "python_remains_temporary_stage0_and_evaluator_is_not_compilation",
        ))
        and all("passed" in verification.get(key, "").lower() for key in (
            "test_first_red",
            "focused_tests",
            "related_regressions",
            "full_suite",
            "audit_generation",
            "documentation_links",
            "stage0_manifest",
            "toolchain_lock",
            "compileall",
        ))
        and verification.get("git_diff_check", "").lower().startswith("passed")
        and TASK_139_DEFINITION.lower() in record
        and all(code.lower() in record for code in ("arc307", "arc341", "arc342"))
        and "scope.declare(symbol(parameter.name, parameter_type, true, parameter.span))".lower() in semantics.lower()
        and "if len(expression.arguments) != len(signature.parameters)" in semantics
        and 'self.diagnostics.add("ARC341"' in semantics
        and 'self.diagnostics.add("ARC342"' in semantics
        and 'self.diagnostics.add("ARC307"' in semantics
        and all(name in tests for name in (
            "test_arguments_bind_by_position_to_typed_parameters",
            "test_parameter_binding_is_function_local",
            "test_parameter_bindings_are_mutable_under_the_frozen_task49_policy",
            "test_too_few_and_too_many_arguments_report_arc341",
            "test_zero_parameter_function_accepts_zero_arguments_only",
            "test_duplicate_parameter_names_are_rejected",
            "test_argument_types_are_checked_against_parameter_types",
        ))
    )


TASK_140_MANIFEST = ROOT / "docs" / "task-140-return-path-analysis.json"
TASK_140_RECORD = ROOT / "docs" / "task-140-return-path-analysis.md"
TASK_140_TESTS = ROOT / "tests" / "test_task_140_return_paths.py"
TASK_140_SEMANTICS = ROOT / "compiler" / "stage0" / "arc0" / "semantics.py"
TASK_140_DEFINITION = "Implement return-path analysis for non-unit functions."


def task_140_declared_status() -> str:
    """Read Task140's declared status without promoting incomplete evidence."""
    try:
        manifest = json.loads(TASK_140_MANIFEST.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return "not_started"
    status = manifest.get("status")
    if status in {"verified", "implemented_not_verified", "partially_implemented", "not_started", "blocked", "deferred"}:
        return status
    return "partially_implemented"


def verify_task_140_focused_tests() -> None:
    """Run Task140's non-void return-path acceptance corpus."""
    required = (TASK_140_MANIFEST, TASK_140_RECORD, TASK_140_TESTS, TASK_140_SEMANTICS)
    if not all(path.is_file() for path in required):
        raise RuntimeError("Task140 requires its return-flow implementation, acceptance tests, and evidence record")
    environment = os.environ.copy()
    environment["ARC_AUDIT_GENERATION"] = "1"
    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_140_return_paths", "-q"],
        cwd=ROOT,
        env=environment,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError("Task140 return-path tests failed\n" + details)


def task_140_manifest_is_verified() -> bool:
    """Require direct evidence for all branch and loop return-flow rules."""
    try:
        manifest = json.loads(TASK_140_MANIFEST.read_text(encoding="utf-8"))
        record = " ".join(TASK_140_RECORD.read_text(encoding="utf-8").split()).lower()
        semantics = TASK_140_SEMANTICS.read_text(encoding="utf-8")
        tests = TASK_140_TESTS.read_text(encoding="utf-8")
    except (OSError, json.JSONDecodeError):
        return False
    verification = manifest.get("verification", {})
    requirements = manifest.get("requirements", {})
    return (
        manifest.get("schema") == "arc-task-140-return-path-analysis-v1"
        and manifest.get("task") == 140
        and manifest.get("definition") == TASK_140_DEFINITION
        and manifest.get("status") == "verified"
        and all(value is True for value in requirements.values())
        and all("passed" in verification.get(key, "").lower() for key in (
            "test_first_red",
            "focused_tests",
            "related_regressions",
            "full_suite",
            "audit_generation",
            "documentation_links",
            "stage0_manifest",
            "toolchain_lock",
            "compileall",
        ))
        and verification.get("git_diff_check", "").lower().startswith("passed")
        and TASK_140_DEFINITION.lower() in record
        and "arc308" in record
        and "task141" in record
        and "task142" in record
        and "class returnflow" in semantics.lower()
        and "return_flow_block" in semantics
        and 'self.diagnostics.add("ARC308"' in semantics
        and all(name in tests for name in (
            "test_direct_non_unit_return_and_void_fallthrough",
            "test_every_if_else_if_and_else_branch_must_return",
            "test_nested_partial_branch_followed_by_return_is_complete",
            "test_switch_needs_default_and_every_option_path_to_return",
            "test_guarded_switch_fallback_is_covered_by_returning_default",
            "test_pre_test_and_repeat_each_loops_may_complete_without_return",
            "test_literal_true_while_with_returning_body_cannot_fall_through",
            "test_do_while_guarantees_its_first_returning_body_execution",
            "test_do_while_break_and_continue_paths_do_not_count_as_returns",
            "test_inclusive_repeat_range_executes_a_returning_body_at_least_once",
            "test_repeat_range_continue_can_reach_the_loop_end_without_return",
        ))
    )


TASK_141_MANIFEST = ROOT / "docs" / "task-141-definite-initialization.json"
TASK_141_RECORD = ROOT / "docs" / "task-141-definite-initialization.md"
TASK_141_TESTS = ROOT / "tests" / "test_task_141_definite_initialization.py"
TASK_141_SEMANTICS = ROOT / "compiler" / "stage0" / "arc0" / "semantics.py"
TASK_141_PARSER = ROOT / "compiler" / "stage0" / "arc0" / "parser.py"
TASK_141_BINDING_POLICY = ROOT / "spec" / "binding-policy.md"
TASK_141_DEFINITION = "Implement definite initialization analysis for local variables."


def task_141_declared_status() -> str:
    """Read Task141's declared status without promoting incomplete evidence."""
    try:
        manifest = json.loads(TASK_141_MANIFEST.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return "not_started"
    status = manifest.get("status")
    if status in {"verified", "implemented_not_verified", "partially_implemented", "not_started", "blocked", "deferred"}:
        return status
    return "partially_implemented"


def verify_task_141_focused_tests() -> None:
    """Run Task141's local-initialization acceptance corpus."""
    required = (
        TASK_141_MANIFEST,
        TASK_141_RECORD,
        TASK_141_TESTS,
        TASK_141_SEMANTICS,
        TASK_141_PARSER,
        TASK_141_BINDING_POLICY,
    )
    if not all(path.is_file() for path in required):
        raise RuntimeError("Task141 requires its initialization implementation, acceptance tests, and evidence record")
    environment = os.environ.copy()
    environment["ARC_AUDIT_GENERATION"] = "1"
    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_141_definite_initialization", "-q"],
        cwd=ROOT,
        env=environment,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError("Task141 definite-initialization tests failed\n" + details)


def task_141_manifest_is_verified() -> bool:
    """Require direct source and test evidence for the frozen initialization invariant."""
    try:
        manifest = json.loads(TASK_141_MANIFEST.read_text(encoding="utf-8"))
        record = " ".join(TASK_141_RECORD.read_text(encoding="utf-8").split()).lower()
        semantics = TASK_141_SEMANTICS.read_text(encoding="utf-8")
        parser = TASK_141_PARSER.read_text(encoding="utf-8")
        binding_policy = " ".join(TASK_141_BINDING_POLICY.read_text(encoding="utf-8").split()).lower()
        tests = TASK_141_TESTS.read_text(encoding="utf-8")
    except (OSError, json.JSONDecodeError):
        return False
    verification = manifest.get("verification", {})
    requirements = manifest.get("requirements", {})
    return (
        manifest.get("schema") == "arc-task-141-definite-initialization-v1"
        and manifest.get("task") == 141
        and manifest.get("definition") == TASK_141_DEFINITION
        and manifest.get("status") == "verified"
        and all(value is True for value in requirements.values())
        and all("passed" in verification.get(key, "").lower() for key in (
            "test_first_red",
            "focused_tests",
            "related_regressions",
            "full_suite",
            "audit_generation",
            "documentation_links",
            "stage0_manifest",
            "toolchain_lock",
            "compileall",
        ))
        and verification.get("git_diff_check", "").lower().startswith("passed")
        and TASK_141_DEFINITION.lower() in record
        and "arc353" in record
        and "arc324" in record
        and "task142" in record
        and "every arc 0.1 declaration has exactly one initializer" in binding_policy
        and "already initialized enclosing binding" in binding_policy
        and 'self.expect("=", "ARC210"' in parser
        and 'self.expect("=", "ARC214"' in parser
        and "tracks_self_read = declaration.name not in scope.values" in semantics
        and '"ARC353",' in semantics
        and "scope.declare(Symbol(declaration.name, declared" in semantics
        and all(name in tests for name in (
            "test_all_local_declaration_forms_require_an_initializer",
            "test_initialized_local_values_are_available_to_later_declarations_and_updates",
            "test_self_reads_in_var_const_type_first_and_nested_call_initializers_report_arc353",
            "test_nested_shadow_initializer_reads_the_initialized_outer_binding",
            "test_read_before_declaration_remains_arc324_not_self_initialization",
            "test_function_parameter_can_initialize_a_local_before_its_first_read",
        ))
    )


TASK_142_MANIFEST = ROOT / "docs" / "task-142-unreachable-control-flow.json"
TASK_142_RECORD = ROOT / "docs" / "task-142-unreachable-control-flow.md"
TASK_142_TESTS = ROOT / "tests" / "test_task_142_unreachable_control_flow.py"
TASK_142_SEMANTICS = ROOT / "compiler" / "stage0" / "arc0" / "semantics.py"
TASK_142_CONTROL_FLOW_POLICY = ROOT / "spec" / "unreachable-code-policy.md"
TASK_142_DEFINITION = "Implement unreachable-code warnings and invalid control-flow errors."


def task_142_declared_status() -> str:
    """Read Task142's status without promoting incomplete evidence."""
    try:
        manifest = json.loads(TASK_142_MANIFEST.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return "not_started"
    status = manifest.get("status")
    if status in {"verified", "implemented_not_verified", "partially_implemented", "not_started", "blocked", "deferred"}:
        return status
    return "partially_implemented"


def verify_task_142_focused_tests() -> None:
    """Run Task142's unreachable-warning and invalid-transfer acceptance corpus."""
    required = (
        TASK_142_MANIFEST,
        TASK_142_RECORD,
        TASK_142_TESTS,
        TASK_142_SEMANTICS,
        TASK_142_CONTROL_FLOW_POLICY,
    )
    if not all(path.is_file() for path in required):
        raise RuntimeError("Task142 requires ARC360 semantics, acceptance tests, control-flow policy, and an evidence record")
    environment = os.environ.copy()
    environment["ARC_AUDIT_GENERATION"] = "1"
    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_142_unreachable_control_flow", "-q"],
        cwd=ROOT,
        env=environment,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError("Task142 unreachable-control-flow tests failed\n" + details)


def task_142_manifest_is_verified() -> bool:
    """Require source, tests, policy, and all recorded gates before promotion."""
    try:
        manifest = json.loads(TASK_142_MANIFEST.read_text(encoding="utf-8"))
        record = " ".join(TASK_142_RECORD.read_text(encoding="utf-8").split()).lower()
        semantics = TASK_142_SEMANTICS.read_text(encoding="utf-8")
        control_flow_policy = " ".join(TASK_142_CONTROL_FLOW_POLICY.read_text(encoding="utf-8").split()).lower()
        tests = TASK_142_TESTS.read_text(encoding="utf-8")
    except (OSError, json.JSONDecodeError):
        return False
    verification = manifest.get("verification", {})
    requirements = manifest.get("requirements", {})
    return (
        manifest.get("schema") == "arc-task-142-unreachable-control-flow-v1"
        and manifest.get("task") == 142
        and manifest.get("definition") == TASK_142_DEFINITION
        and manifest.get("status") == "verified"
        and all(value is True for value in requirements.values())
        and all("passed" in verification.get(key, "").lower() for key in (
            "test_first_red",
            "focused_tests",
            "related_regressions",
            "full_suite",
            "audit_generation",
            "documentation_links",
            "stage0_manifest",
            "toolchain_lock",
            "compileall",
        ))
        and verification.get("git_diff_check", "").lower().startswith("passed")
        and TASK_142_DEFINITION.lower() in record
        and "arc360" in record
        and "arc316" in record
        and "warning severity" in record
        and "task143" in record
        and "task144" in record
        and "task145" in record
        and '"ARC360"' in semantics
        and "diagnosticseverity.warning" in semantics.lower()
        and "arc360" in control_flow_policy
        and "does not make `compileresult.ok` false" in control_flow_policy
        and manifest.get("tests", {}).get("focused_count") == 8
        and all(name in tests for name in (
            "test_statement_after_return_warns_but_does_not_reject_the_program",
            "test_following_complete_if_else_is_unreachable",
            "test_partial_conditional_does_not_make_a_following_return_unreachable",
            "test_statement_after_break_or_continue_warns_inside_loop",
            "test_statement_after_non_exiting_literal_true_loop_warns",
            "test_break_and_continue_outside_loop_remain_errors",
            "test_unreachable_invalid_transfer_still_reports_its_error",
        ))
    )


TASK_143_MANIFEST = ROOT / "docs" / "task-143-loop-only-transfers.json"
TASK_143_RECORD = ROOT / "docs" / "task-143-loop-only-transfers.md"
TASK_143_TESTS = ROOT / "tests" / "test_task_143_loop_only_transfers.py"
TASK_143_SEMANTICS = ROOT / "compiler" / "stage0" / "arc0" / "semantics.py"
TASK_143_EVALUATOR = ROOT / "compiler" / "stage0" / "arc0" / "evaluator.py"
TASK_143_LOOP_POLICY = ROOT / "spec" / "control-flow-policy.md"
TASK_143_DEFINITION = "Validate `break` and `continue` only inside loop contexts; reject them when used merely to terminate a switch or switch option."


def task_143_declared_status() -> str:
    """Read Task143's status without promoting incomplete evidence."""
    try:
        manifest = json.loads(TASK_143_MANIFEST.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return "not_started"
    status = manifest.get("status")
    if status in {"verified", "implemented_not_verified", "partially_implemented", "not_started", "blocked", "deferred"}:
        return status
    return "partially_implemented"


def verify_task_143_focused_tests() -> None:
    """Run Task143's loop-context acceptance corpus."""
    required = (
        TASK_143_MANIFEST,
        TASK_143_RECORD,
        TASK_143_TESTS,
        TASK_143_SEMANTICS,
        TASK_143_EVALUATOR,
        TASK_143_LOOP_POLICY,
    )
    if not all(path.is_file() for path in required):
        raise RuntimeError("Task143 requires loop-context validation, evaluator evidence, its acceptance corpus, and records")
    environment = os.environ.copy()
    environment["ARC_AUDIT_GENERATION"] = "1"
    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_143_loop_only_transfers", "-q"],
        cwd=ROOT,
        env=environment,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError("Task143 loop-only transfer tests failed\n" + details)


def task_143_manifest_is_verified() -> bool:
    """Require direct checker, evaluator, policy, test, and verification evidence."""
    try:
        manifest = json.loads(TASK_143_MANIFEST.read_text(encoding="utf-8"))
        record = " ".join(TASK_143_RECORD.read_text(encoding="utf-8").split()).lower()
        semantics = TASK_143_SEMANTICS.read_text(encoding="utf-8")
        evaluator = TASK_143_EVALUATOR.read_text(encoding="utf-8")
        loop_policy = " ".join(TASK_143_LOOP_POLICY.read_text(encoding="utf-8").split()).lower()
        tests = TASK_143_TESTS.read_text(encoding="utf-8")
    except (OSError, json.JSONDecodeError):
        return False
    verification = manifest.get("verification", {})
    requirements = manifest.get("requirements", {})
    return (
        manifest.get("schema") == "arc-task-143-loop-only-transfers-v1"
        and manifest.get("task") == 143
        and manifest.get("definition") == TASK_143_DEFINITION
        and manifest.get("status") == "verified"
        and all(value is True for value in requirements.values())
        and all("passed" in verification.get(key, "").lower() for key in (
            "test_first_red",
            "focused_tests",
            "related_regressions",
            "full_suite",
            "audit_generation",
            "documentation_links",
            "stage0_manifest",
            "toolchain_lock",
            "compileall",
            "edition_freeze",
        ))
        and verification.get("git_diff_check", "").lower().startswith("passed")
        and TASK_143_DEFINITION.lower() in record
        and "arc316" in record
        and "nearest loop" in record
        and "task144" in record
        and "task145" in record
        and "if self.loop_depth == 0" in semantics
        and 'self.diagnostics.add("ARC316"' in semantics
        and "if isinstance(statement, SwitchStmt):" in semantics
        and "self.check_block(option.body, scope)" in semantics
        and "if isinstance(statement, SwitchStmt):" in evaluator
        and "self.execute_block(option.body, env)" in evaluator
        and "except BreakSignal:" in evaluator
        and "except ContinueSignal:" in evaluator
        and "`break;` exits the nearest loop" in loop_policy
        and "`continue;` transfers to the nearest loop" in loop_policy
        and "including inside a `switch` option" in loop_policy
        and manifest.get("tests", {}).get("focused_count") == 8
        and all(name in tests for name in (
            "test_break_and_continue_outside_every_loop_report_arc316",
            "test_switch_break_without_an_enclosing_loop_is_rejected",
            "test_switch_continue_without_an_enclosing_loop_is_rejected",
            "test_break_inside_loop_is_valid_and_exits_that_loop",
            "test_continue_inside_loop_reaches_the_next_iteration",
            "test_nested_loop_transfer_targets_the_nearest_loop",
            "test_switch_nested_in_loop_does_not_capture_loop_transfers",
        ))
    )


TASK_144_MANIFEST = ROOT / "docs" / "task-144-return-validation.json"
TASK_144_RECORD = ROOT / "docs" / "task-144-return-validation.md"
TASK_144_TESTS = ROOT / "tests" / "test_task_144_return_validation.py"
TASK_144_SEMANTICS = ROOT / "compiler" / "stage0" / "arc0" / "semantics.py"
TASK_144_PARSER = ROOT / "compiler" / "stage0" / "arc0" / "parser.py"
TASK_144_FUNCTION_POLICY = ROOT / "spec" / "function-policy.md"
TASK_144_DEFINITION = "Validate `return` only inside function bodies and match the declared return type."


def task_144_declared_status() -> str:
    """Read Task144's status without promoting incomplete evidence."""
    try:
        manifest = json.loads(TASK_144_MANIFEST.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return "not_started"
    status = manifest.get("status")
    if status in {"verified", "implemented_not_verified", "partially_implemented", "not_started", "blocked", "deferred"}:
        return status
    return "partially_implemented"


def verify_task_144_focused_tests() -> None:
    """Run Task144's return-context and declared-type acceptance corpus."""
    required = (
        TASK_144_MANIFEST,
        TASK_144_RECORD,
        TASK_144_TESTS,
        TASK_144_SEMANTICS,
        TASK_144_PARSER,
        TASK_144_FUNCTION_POLICY,
    )
    if not all(path.is_file() for path in required):
        raise RuntimeError("Task144 requires function-context/type checks, its acceptance corpus, frozen policy, and records")
    environment = os.environ.copy()
    environment["ARC_AUDIT_GENERATION"] = "1"
    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_144_return_validation", "-q"],
        cwd=ROOT,
        env=environment,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError("Task144 return validation tests failed\n" + details)


def task_144_manifest_is_verified() -> bool:
    """Require direct checker/parser, frozen policy, test, and verification evidence."""
    try:
        manifest = json.loads(TASK_144_MANIFEST.read_text(encoding="utf-8"))
        record = " ".join(TASK_144_RECORD.read_text(encoding="utf-8").split()).lower()
        semantics = TASK_144_SEMANTICS.read_text(encoding="utf-8")
        parser = TASK_144_PARSER.read_text(encoding="utf-8")
        function_policy = " ".join(TASK_144_FUNCTION_POLICY.read_text(encoding="utf-8").split()).lower()
        tests = TASK_144_TESTS.read_text(encoding="utf-8")
    except (OSError, json.JSONDecodeError):
        return False
    verification = manifest.get("verification", {})
    requirements = manifest.get("requirements", {})
    return (
        manifest.get("schema") == "arc-task-144-return-validation-v1"
        and manifest.get("task") == 144
        and manifest.get("definition") == TASK_144_DEFINITION
        and manifest.get("status") == "verified"
        and all(value is True for value in requirements.values())
        and all("passed" in verification.get(key, "").lower() for key in (
            "test_first_red",
            "focused_tests",
            "related_regressions",
            "full_suite",
            "audit_generation",
            "documentation_links",
            "stage0_manifest",
            "toolchain_lock",
            "compileall",
            "edition_freeze",
        ))
        and verification.get("git_diff_check", "").lower().startswith("passed")
        and TASK_144_DEFINITION.lower() in record
        and "arc309" in record
        and "arc310" in record
        and "arc311" in record
        and "arc312" in record
        and "if self.current_function is None:" in semantics
        and 'self.diagnostics.add("ARC309"' in semantics
        and 'self.diagnostics.add("ARC310"' in semantics
        and 'self.diagnostics.add("ARC311"' in semantics
        and 'self.diagnostics.add("ARC312"' in semantics
        and "actual, self.current_function.return_type" in semantics
        and "self.current_function = signature" in semantics
        and "self.current_function = previous" in semantics
        and 'if self.check_word("return"):' in parser
        and 'self.expect(";", "ARC216", "expected `;` after `return`")' in parser
        and "non-`void` functions require a compatible return value" in function_policy
        and "bare return is `arc310`" in function_policy
        and "a value from `void` is `arc311`" in function_policy
        and "a mismatched value is `arc312`" in function_policy
        and manifest.get("tests", {}).get("focused_count") == 9
        and all(name in tests for name in (
            "test_checker_rejects_return_when_no_function_is_active",
            "test_source_level_return_outside_a_function_is_rejected",
            "test_matching_integer_return_executes_with_declared_type",
            "test_matching_string_return_is_accepted",
            "test_void_function_accepts_bare_return",
            "test_return_type_errors_use_the_stable_diagnostics",
            "test_nested_returns_use_the_enclosing_function_signature",
        ))
    )


TASK_145_MANIFEST = ROOT / "docs" / "task-145-switch-validation.json"
TASK_145_RECORD = ROOT / "docs" / "task-145-switch-validation.md"
TASK_145_TESTS = ROOT / "tests" / "test_task_145_switch_validation.py"
TASK_145_SEMANTICS = ROOT / "compiler" / "stage0" / "arc0" / "semantics.py"
TASK_145_PARSER = ROOT / "compiler" / "stage0" / "arc0" / "parser.py"
TASK_145_SWITCH_POLICY = ROOT / "spec" / "control-flow-policy.md"
TASK_145_DEFINITION = "Validate switch options, duplicates, default count, and option value compatibility."


def task_145_declared_status() -> str:
    """Read Task145's status without promoting incomplete evidence."""
    try:
        manifest = json.loads(TASK_145_MANIFEST.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return "not_started"
    status = manifest.get("status")
    if status in {"verified", "implemented_not_verified", "partially_implemented", "not_started", "blocked", "deferred"}:
        return status
    return "partially_implemented"


def verify_task_145_focused_tests() -> None:
    """Run Task145's switch option, duplicate, default, and compatibility corpus."""
    required = (
        TASK_145_MANIFEST,
        TASK_145_RECORD,
        TASK_145_TESTS,
        TASK_145_SEMANTICS,
        TASK_145_PARSER,
        TASK_145_SWITCH_POLICY,
    )
    if not all(path.is_file() for path in required):
        raise RuntimeError("Task145 requires switch validation, frozen policy, acceptance tests, and records")
    environment = os.environ.copy()
    environment["ARC_AUDIT_GENERATION"] = "1"
    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_145_switch_validation", "-q"],
        cwd=ROOT,
        env=environment,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError("Task145 switch validation tests failed\n" + details)


def task_145_manifest_is_verified() -> bool:
    """Require direct checker/parser, frozen policy, test, and verification evidence."""
    try:
        manifest = json.loads(TASK_145_MANIFEST.read_text(encoding="utf-8"))
        record = " ".join(TASK_145_RECORD.read_text(encoding="utf-8").split()).lower()
        semantics = TASK_145_SEMANTICS.read_text(encoding="utf-8")
        parser = TASK_145_PARSER.read_text(encoding="utf-8")
        switch_policy = " ".join(TASK_145_SWITCH_POLICY.read_text(encoding="utf-8").split()).lower()
        tests = TASK_145_TESTS.read_text(encoding="utf-8")
    except (OSError, json.JSONDecodeError):
        return False
    verification = manifest.get("verification", {})
    requirements = manifest.get("requirements", {})
    return (
        manifest.get("schema") == "arc-task-145-switch-validation-v1"
        and manifest.get("task") == 145
        and manifest.get("definition") == TASK_145_DEFINITION
        and manifest.get("status") == "verified"
        and all(value is True for value in requirements.values())
        and all("passed" in verification.get(key, "").lower() for key in (
            "test_first_red",
            "focused_tests",
            "related_regressions",
            "full_suite",
            "audit_generation",
            "documentation_links",
            "stage0_manifest",
            "toolchain_lock",
            "compileall",
            "edition_freeze",
        ))
        and verification.get("git_diff_check", "").lower().startswith("passed")
        and TASK_145_DEFINITION.lower() in record
        and all(code.lower() in record for code in ("ARC230", "ARC262", "ARC313", "ARC314", "ARC348"))
        and 'if not same_type(pattern_type, switch_type):' in semantics
        and 'self.diagnostics.add("ARC313"' in semantics
        and 'if key is not None and key in seen:' in semantics
        and 'self.diagnostics.add("ARC314"' in semantics
        and "key = self.constant_key(pattern)" in semantics
        and "if isinstance(expression, Literal):" in semantics
        and 'self.fail(self.peek(), "ARC262"' in parser
        and 'self.fail(self.peek(), "ARC230"' in parser
        and "self.require_bool(guard_type, option.guard.span, \"switch guard\")" in semantics
        and "option clauses precede the optional single `default` clause" in switch_policy
        and "static duplicate pattern values report `arc314`" in switch_policy
        and "duplicate defaults report `arc230`" in switch_policy
        and "an option after default reports `arc262`" in switch_policy
        and "incompatible pattern types report `arc313`" in switch_policy
        and "a non-boolean guard reports `arc348`" in switch_policy
        and manifest.get("tests", {}).get("focused_count") == 10
        and all(name in tests for name in (
            "test_compatible_int_and_string_option_values_are_accepted",
            "test_same_typed_nonconstant_option_expression_remains_valid",
            "test_switch_accepts_zero_or_one_default",
            "test_duplicate_literal_patterns_within_and_across_options_report_arc314",
            "test_option_pattern_types_must_match_switch_value_type",
            "test_duplicate_default_is_rejected_with_arc230",
            "test_option_after_default_is_rejected_with_arc262",
            "test_non_boolean_option_guard_is_rejected_with_arc348",
        ))
    )


TASK_146_MANIFEST = ROOT / "docs" / "task-146-semantic-fixtures.json"
TASK_146_RECORD = ROOT / "docs" / "task-146-semantic-fixtures.md"
TASK_146_TESTS = ROOT / "tests" / "test_task_146_semantic_fixtures.py"
TASK_146_DEFINITION = "Add semantic positive and negative fixtures for every rule."
TASK_147_MANIFEST = ROOT / "docs" / "task-147-scope-properties.json"
TASK_147_RECORD = ROOT / "docs" / "task-147-scope-properties.md"
TASK_147_TESTS = ROOT / "tests" / "test_task_147_scope_properties.py"
TASK_147_DEFINITION = "Add property-based tests for scope and symbol-table invariants."
TASK_148_MANIFEST = ROOT / "docs" / "task-148-canonical-type-representations.json"
TASK_148_RECORD = ROOT / "docs" / "task-148-canonical-type-representations.md"
TASK_148_TESTS = ROOT / "tests" / "test_task_148_canonical_type_representations.py"
TASK_148_DEFINITION = "Define canonical internal representations for every primitive type."
TASK_148_CANONICAL_NAMES = {
    "bool", "i8", "i16", "i32", "i64", "i128", "u8", "u16", "u32", "u64", "u128",
    "f32", "f64", "string", "char", "void",
}
TASK_148_SOURCE_NAMES = TASK_148_CANONICAL_NAMES | {"int", "float"}
TASK_149_MANIFEST = ROOT / "docs" / "task-149-type-equality-compatibility.json"
TASK_149_RECORD = ROOT / "docs" / "task-149-type-equality-compatibility.md"
TASK_149_TESTS = ROOT / "tests" / "test_task_149_type_equality_compatibility.py"
TASK_149_DEFINITION = "Implement type equality and compatibility rules."
TASK_149_REQUIREMENTS = {
    "exact_task_149_definition_preserved",
    "normative_identity_and_compatibility_rules_follow_task_63_spec",
    "canonical_primitive_aliases_compare_equal",
    "different_primitive_tags_compare_unequal",
    "array_identity_is_recursive_and_invariant",
    "all_implicit_type_checking_contexts_require_exact_identity",
    "explicit_conversion_rules_are_not_implicit_compatibility",
    "internal_unknown_recovery_is_distinguished_from_source_types",
    "task_first_positive_and_negative_tests_cover_the_rules",
    "audit_and_project_board_status_are_checked",
}
TASK_149_TEST_METHODS = {
    "test_authoritative_definition_and_normative_identity_rules_are_recorded",
    "test_primitive_equality_uses_canonical_tags_and_is_exact",
    "test_array_identity_is_recursive_and_has_no_covariance",
    "test_alias_compatibility_is_accepted_at_source_type_check_sites",
    "test_mismatched_types_are_rejected_at_each_implicit_compatibility_site",
    "test_explicit_conversions_are_separate_from_implicit_compatibility",
    "test_generated_audit_and_board_match_task_manifest",
}
TASK_150_MANIFEST = ROOT / "docs" / "task-150-local-initializer-inference.json"
TASK_150_RECORD = ROOT / "docs" / "task-150-local-initializer-inference.md"
TASK_150_TESTS = ROOT / "tests" / "test_task_150_local_initializer_inference.py"
TASK_150_IMPLEMENTATION = ROOT / "compiler" / "stage0" / "arc0" / "semantics.py"
TASK_150_DEFINITION = "Implement type inference for local initializers only where specified."
TASK_150_REQUIREMENTS = {
    "exact_task_150_definition_preserved",
    "normative_task_42_inference_boundary_preserved",
    "scalar_literal_defaults_and_var_const_inference_verified",
    "nonempty_arrays_infer_homogeneous_exact_element_types",
    "empty_arrays_require_explicit_array_context",
    "annotations_type_first_declarations_parameters_returns_remain_explicit",
    "later_assignments_calls_returns_and_joins_do_not_reinfer_or_widen",
    "task_42_top_level_initializer_rule_preserved_without_broadening_inference",
    "task_first_positive_and_negative_tests_cover_task_150",
    "audit_and_project_board_status_are_checked",
}
TASK_150_TEST_METHODS = {
    "test_authoritative_definition_and_type_policy_are_preserved",
    "test_scalar_local_initializers_infer_their_default_types",
    "test_nonempty_arrays_infer_homogeneous_element_types",
    "test_empty_arrays_need_explicit_context_and_heterogeneous_arrays_fail",
    "test_later_assignments_calls_returns_and_joins_do_not_change_inferred_type",
    "test_annotations_check_the_initializer_without_changing_its_type",
    "test_parameters_and_function_returns_are_not_inferred",
    "test_existing_top_level_initializer_rule_from_task_42_is_preserved",
    "test_generated_audit_and_board_match_task_manifest",
}
TASK_151_MANIFEST = ROOT / "docs" / "task-151-explicit-type-annotations.json"
TASK_151_RECORD = ROOT / "docs" / "task-151-explicit-type-annotations.md"
TASK_151_TESTS = ROOT / "tests" / "test_task_151_explicit_type_annotations.py"
TASK_151_SEMANTICS = ROOT / "compiler" / "stage0" / "arc0" / "semantics.py"
TASK_151_PARSER = ROOT / "compiler" / "stage0" / "arc0" / "parser.py"
TASK_151_DEFINITION = "Implement explicit type annotation checking."
TASK_151_REQUIREMENTS = {
    "exact_task_151_definition_preserved",
    "frozen_annotation_and_type_system_policies_preserved",
    "recognized_types_and_invalid_void_boundaries_covered",
    "all_supported_annotation_sites_have_positive_and_negative_coverage",
    "aliases_and_array_annotations_use_exact_type_identity",
    "empty_array_context_and_no_implicit_conversion_are_covered",
    "explicit_conversion_rules_are_not_changed",
    "task_first_acceptance_tests_cover_task_151",
    "audit_and_project_board_status_are_checked",
}
TASK_151_TEST_METHODS = {
    "test_authoritative_definition_and_frozen_annotation_policy_are_preserved",
    "test_annotated_bindings_signatures_aliases_and_empty_arrays_are_accepted",
    "test_annotations_reject_unknown_or_invalid_type_names",
    "test_annotations_require_exact_types_and_do_not_convert_initializers",
    "test_only_array_annotations_contextualize_empty_array_literals",
    "test_required_function_annotations_remain_explicit",
    "test_generated_audit_and_project_board_match_the_task_manifest",
}
TASK_146_RULE_IDS = {
    "G133_lexical_scope_and_shadowing",
    "G134_module_function_registration",
    "G134_separate_value_and_function_namespaces",
    "G135_duplicate_declarations",
    "G136_unknown_names_and_functions",
    "G137_declaration_before_use",
    "G138_var_const_mutability",
    "G139_parameter_binding_and_arity",
    "G140_nonvoid_return_paths",
    "G141_definite_initialization",
    "G142_unreachable_warnings",
    "G142_invalid_control_flow",
    "G143_loop_only_transfers",
    "G144_return_context_and_type",
    "G145_switch_default_order",
    "G145_switch_duplicate_literals",
    "G145_switch_type_and_guard",
}


def task_146_declared_status() -> str:
    """Read Task146's declared state without treating it as verification."""
    try:
        manifest = json.loads(TASK_146_MANIFEST.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return "not_started"
    status = manifest.get("status")
    if status in {"verified", "implemented_not_verified", "partially_implemented", "not_started", "blocked", "deferred"}:
        return status
    return "partially_implemented"


def verify_task_146_focused_tests() -> None:
    """Run Task146's complete rule-to-fixture matrix before audit generation."""
    required = (TASK_146_MANIFEST, TASK_146_RECORD, TASK_146_TESTS)
    if not all(path.is_file() for path in required):
        raise RuntimeError("Task146 requires its fixture manifest, evidence record, and acceptance tests")
    environment = os.environ.copy()
    environment["ARC_AUDIT_GENERATION"] = "1"
    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_146_semantic_fixtures", "-q"],
        cwd=ROOT,
        env=environment,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError("Task146 semantic fixture tests failed\n" + details)


def task_146_manifest_is_verified() -> bool:
    """Require complete Phase G coverage and all recorded verification gates."""
    try:
        manifest = json.loads(TASK_146_MANIFEST.read_text(encoding="utf-8"))
        record = " ".join(TASK_146_RECORD.read_text(encoding="utf-8").split()).lower()
        tests = TASK_146_TESTS.read_text(encoding="utf-8")
    except (OSError, json.JSONDecodeError):
        return False
    verification = manifest.get("verification", {})
    requirements = manifest.get("requirements", {})
    rules = manifest.get("rules", [])
    task_ids = {task for rule in rules for task in rule.get("tasks", [])}
    return (
        manifest.get("schema") == "arc-task-146-semantic-fixtures-v1"
        and manifest.get("task") == 146
        and manifest.get("definition") == TASK_146_DEFINITION
        and manifest.get("status") == "verified"
        and all(value is True for value in requirements.values())
        and TASK_146_RULE_IDS == {rule.get("id") for rule in rules}
        and task_ids == set(range(133, 146))
        and all(rule.get("positive") and rule.get("negative") for rule in rules)
        and all(
            (ROOT / fixture.get("path", "")).is_file()
            for rule in rules
            for fixture in (*rule.get("positive", []), *rule.get("negative", []))
        )
        and all("passed" in verification.get(key, "").lower() for key in (
            "test_first_red", "focused_tests", "related_regressions", "full_suite",
            "audit_generation", "documentation_links", "stage0_manifest",
            "toolchain_lock", "compileall", "edition_freeze",
        ))
        and verification.get("git_diff_check", "").lower().startswith("passed")
        and TASK_146_DEFINITION.lower() in record
        and all(code.lower() in record for code in ("arc230", "arc262", "arc309", "arc316", "arc324", "arc353", "arc360"))
        and manifest.get("tests", {}).get("rule_count") == len(TASK_146_RULE_IDS)
        and manifest.get("tests", {}).get("fixture_count", 0) >= 30
        and all(name in tests for name in (
            "test_authoritative_definition_and_phase_g_scope_are_exact",
            "test_rule_inventory_covers_every_phase_g_task_with_both_polarities",
            "test_positive_fixtures_compile_and_match_the_reference_evaluator",
            "test_negative_fixtures_fail_at_the_declared_parse_or_semantic_rule",
            "test_unrepresentable_return_context_guard_is_checked_directly",
            "test_generated_audit_and_board_match_task_manifest",
        ))
    )


def task_147_declared_status() -> str:
    """Read Task147's declared state without treating it as verification."""
    try:
        manifest = json.loads(TASK_147_MANIFEST.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return "not_started"
    status = manifest.get("status")
    if status in {"verified", "implemented_not_verified", "partially_implemented", "not_started", "blocked", "deferred"}:
        return status
    return "partially_implemented"


def verify_task_147_focused_tests() -> None:
    """Run Task147's generated scope and symbol-table properties."""
    required = (TASK_147_MANIFEST, TASK_147_RECORD, TASK_147_TESTS)
    if not all(path.is_file() for path in required):
        raise RuntimeError("Task147 requires its property manifest, evidence record, and acceptance tests")
    environment = os.environ.copy()
    environment["ARC_AUDIT_GENERATION"] = "1"
    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_147_scope_properties", "-q"],
        cwd=ROOT,
        env=environment,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError("Task147 scope property tests failed\n" + details)


def task_147_manifest_is_verified() -> bool:
    """Require the seeded properties and all recorded Task147 gates."""
    try:
        manifest = json.loads(TASK_147_MANIFEST.read_text(encoding="utf-8"))
        record = " ".join(TASK_147_RECORD.read_text(encoding="utf-8").split()).lower()
        tests = TASK_147_TESTS.read_text(encoding="utf-8")
    except (OSError, json.JSONDecodeError):
        return False
    verification = manifest.get("verification", {})
    requirements = manifest.get("requirements", {})
    generators = {item.get("id"): item for item in manifest.get("generators", [])}
    return (
        manifest.get("schema") == "arc-task-147-scope-properties-v1"
        and manifest.get("task") == 147
        and manifest.get("definition") == TASK_147_DEFINITION
        and manifest.get("status") == "verified"
        and all(value is True for value in requirements.values())
        and manifest.get("property_method_count") == 3
        and manifest.get("tests", {}).get("test_count") == 5
        and generators.get("P147_scope_operation_sequences", {}).get("cases") == 48
        and generators.get("P147_scope_operation_sequences", {}).get("operations_per_case") == 96
        and generators.get("P147_scope_chain_and_siblings", {}).get("cases") == 64
        and generators.get("P147_function_value_namespace_collisions", {}).get("cases") == 48
        and all("passed" in verification.get(key, "").lower() for key in (
            "test_first_red", "focused_tests", "related_regressions", "full_suite",
            "audit_generation", "documentation_links", "stage0_manifest",
            "toolchain_lock", "compileall", "edition_freeze",
        ))
        and verification.get("git_diff_check", "").lower().startswith("passed")
        and TASK_147_DEFINITION.lower() in record
        and all(phrase in record for phrase in ("independent list-of-dictionaries model", "sibling isolation", "fixed seeds", "reference evaluator"))
        and all(name in tests for name in (
            "test_authoritative_definition_and_property_evidence_exist",
            "test_generated_operation_sequences_match_reference_scope_model",
            "test_generated_scope_chains_preserve_parent_shadow_and_sibling_isolation",
            "test_generated_value_and_function_names_share_no_symbol_table",
            "test_generated_audit_and_board_match_task_manifest",
        ))
    )


def task_148_declared_status() -> str:
    """Read Task148's declared state without treating it as verification."""
    try:
        manifest = json.loads(TASK_148_MANIFEST.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return "not_started"
    status = manifest.get("status")
    if status in {"verified", "implemented_not_verified", "partially_implemented", "not_started", "blocked", "deferred"}:
        return status
    return "partially_implemented"


def verify_task_148_focused_tests() -> None:
    """Run Task148's canonical primitive representation acceptance tests."""
    required = (TASK_148_MANIFEST, TASK_148_RECORD, TASK_148_TESTS)
    if not all(path.is_file() for path in required):
        raise RuntimeError("Task148 requires its representation manifest, evidence record, and acceptance tests")
    environment = os.environ.copy()
    environment["ARC_AUDIT_GENERATION"] = "1"
    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_148_canonical_type_representations", "-q"],
        cwd=ROOT,
        env=environment,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError("Task148 canonical type representation tests failed\n" + details)


def task_148_manifest_is_verified() -> bool:
    """Require the full normative inventory and all recorded Task148 gates."""
    try:
        manifest = json.loads(TASK_148_MANIFEST.read_text(encoding="utf-8"))
        record = " ".join(TASK_148_RECORD.read_text(encoding="utf-8").split()).lower()
        tests = TASK_148_TESTS.read_text(encoding="utf-8")
    except (OSError, json.JSONDecodeError):
        return False
    verification = manifest.get("verification", {})
    requirements = manifest.get("requirements", {})
    return (
        manifest.get("schema") == "arc-task-148-canonical-type-representations-v1"
        and manifest.get("task") == 148
        and manifest.get("definition") == TASK_148_DEFINITION
        and manifest.get("status") == "verified"
        and manifest.get("authoritative_type_specification") == "spec/type-system.md"
        and set(manifest.get("canonical_primitive_names", [])) == TASK_148_CANONICAL_NAMES
        and set(manifest.get("source_type_names", [])) == TASK_148_SOURCE_NAMES
        and manifest.get("canonical_aliases") == {"int": "i64", "float": "f64"}
        and all(value is True for value in requirements.values())
        and all("passed" in verification.get(key, "").lower() for key in (
            "test_first_red", "focused_tests", "related_regressions", "full_suite",
            "audit_generation", "documentation_links", "stage0_manifest",
            "toolchain_lock", "compileall", "edition_freeze",
        ))
        and verification.get("git_diff_check", "").lower().startswith("passed")
        and TASK_148_DEFINITION.lower() in record
        and all(phrase in record for phrase in (
            "primitivekind", "canonical_primitive_types", "unknown", "composite", "target sizes/alignments"
        ))
        and all(name in tests for name in (
            "test_authoritative_definition_and_complete_type_inventory_are_recorded",
            "test_every_arc_01_primitive_has_its_canonical_representation_tag",
            "test_aliases_share_canonical_tags_and_keep_their_source_spelling",
            "test_source_registry_is_exact_and_internal_composite_types_are_not_primitives",
            "test_generated_audit_and_board_match_task_manifest",
        ))
    )


def task_149_declared_status() -> str:
    """Read Task149's declared state without treating it as verification."""
    try:
        manifest = json.loads(TASK_149_MANIFEST.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return "not_started"
    status = manifest.get("status")
    if status in {"verified", "implemented_not_verified", "partially_implemented", "not_started", "blocked", "deferred"}:
        return status
    return "partially_implemented"


def verify_task_149_focused_tests() -> None:
    """Run Task149's type identity and exact compatibility acceptance tests."""
    required = (TASK_149_MANIFEST, TASK_149_RECORD, TASK_149_TESTS)
    if not all(path.is_file() for path in required):
        raise RuntimeError("Task149 requires its equality/compatibility manifest, evidence record, and acceptance tests")
    environment = os.environ.copy()
    environment["ARC_AUDIT_GENERATION"] = "1"
    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_149_type_equality_compatibility", "-q"],
        cwd=ROOT,
        env=environment,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError("Task149 type equality/compatibility tests failed\n" + details)


def task_149_manifest_is_verified() -> bool:
    """Require the normative exact-identity rules and every Task149 gate."""
    try:
        manifest = json.loads(TASK_149_MANIFEST.read_text(encoding="utf-8"))
        record = " ".join(TASK_149_RECORD.read_text(encoding="utf-8").split()).lower()
        tests = TASK_149_TESTS.read_text(encoding="utf-8")
    except (OSError, json.JSONDecodeError):
        return False
    verification = manifest.get("verification", {})
    requirements = manifest.get("requirements", {})
    return (
        manifest.get("schema") == "arc-task-149-type-equality-compatibility-v1"
        and manifest.get("task") == 149
        and manifest.get("definition") == TASK_149_DEFINITION
        and manifest.get("status") == "verified"
        and manifest.get("authoritative_specification") == "spec/type-system.md"
        and manifest.get("identity_rules") == {
            "int_equals_i64": True,
            "float_equals_f64": True,
            "other_primitives_compare_by_canonical_tag": True,
            "arrays_compare_recursively_by_element_type": True,
            "unknown_is_internal_recovery_type": True,
        }
        and manifest.get("compatibility_rules") == {
            "implicit_compatibility_is_exact_type_identity": True,
            "no_numeric_promotion_or_widening": True,
            "no_array_covariance_or_element_conversion": True,
            "explicit_conversions_remain_a_separate_rule_set": True,
            "checker_contexts_use_the_same_identity_rule": True,
        }
        and set(requirements) == TASK_149_REQUIREMENTS
        and all(value is True for value in requirements.values())
        and manifest.get("tests", {}).get("test_count") == len(TASK_149_TEST_METHODS)
        and set(manifest.get("tests", {}).get("method_names", [])) == TASK_149_TEST_METHODS
        and all("passed" in verification.get(key, "").lower() for key in (
            "test_first_red", "focused_tests", "related_regressions", "full_suite",
            "audit_generation", "documentation_links", "stage0_manifest",
            "toolchain_lock", "compileall", "edition_freeze",
        ))
        and verification.get("git_diff_check", "").lower().startswith("passed")
        and TASK_149_DEFINITION.lower() in record
        and all(phrase in record for phrase in (
            "canonical identity", "recursively", "no implicit numeric promotion",
            "exact type equality", "explicit conversions",
        ))
        and all(name in tests for name in TASK_149_TEST_METHODS)
    )


def task_150_declared_status() -> str:
    """Read Task150's declared state without treating it as verification."""
    try:
        manifest = json.loads(TASK_150_MANIFEST.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return "not_started"
    status = manifest.get("status")
    if status in {"verified", "implemented_not_verified", "partially_implemented", "not_started", "blocked", "deferred"}:
        return status
    return "partially_implemented"


def verify_task_150_focused_tests() -> None:
    """Run Task150's limited initializer-inference acceptance suite."""
    required = (TASK_150_MANIFEST, TASK_150_RECORD, TASK_150_TESTS, TASK_150_IMPLEMENTATION)
    if not all(path.is_file() for path in required):
        raise RuntimeError("Task150 requires its inference evidence, implementation, and acceptance tests")
    environment = os.environ.copy()
    environment["ARC_AUDIT_GENERATION"] = "1"
    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_150_local_initializer_inference", "-q"],
        cwd=ROOT,
        env=environment,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError("Task150 initializer-inference tests failed\n" + details)


def task_150_manifest_is_verified() -> bool:
    """Require the frozen inference boundary and every Task150 gate."""
    try:
        manifest = json.loads(TASK_150_MANIFEST.read_text(encoding="utf-8"))
        record = " ".join(TASK_150_RECORD.read_text(encoding="utf-8").split()).lower()
        tests = TASK_150_TESTS.read_text(encoding="utf-8")
        implementation = TASK_150_IMPLEMENTATION.read_text(encoding="utf-8")
    except (OSError, json.JSONDecodeError):
        return False
    verification = manifest.get("verification", {})
    requirements = manifest.get("requirements", {})
    return (
        manifest.get("schema") == "arc-task-150-local-initializer-inference-v1"
        and manifest.get("task") == 150
        and manifest.get("definition") == TASK_150_DEFINITION
        and manifest.get("status") == "verified"
        and manifest.get("authoritative_specifications") == [
            "spec/type-annotation-policy.md", "spec/type-system.md"
        ]
        and manifest.get("implementation") == "compiler/stage0/arc0/semantics.py:Checker.check_variable"
        and manifest.get("inference_rules") == {
            "local_var_and_const_use_exact_initializer_type": True,
            "scalar_literal_defaults_follow_arc_0_1_policy": True,
            "nonempty_arrays_infer_exact_homogeneous_element_type": True,
            "empty_arrays_require_explicit_array_annotation": True,
            "annotations_signatures_and_type_first_declarations_remain_explicit": True,
            "later_uses_do_not_reinfer_or_widen": True,
            "existing_task_42_top_level_rule_is_preserved": True,
            "whole_program_inference_is_not_added": True,
        }
        and set(requirements) == TASK_150_REQUIREMENTS
        and all(value is True for value in requirements.values())
        and manifest.get("tests", {}).get("test_count") == len(TASK_150_TEST_METHODS)
        and set(manifest.get("tests", {}).get("method_names", [])) == TASK_150_TEST_METHODS
        and all("passed" in verification.get(key, "").lower() for key in (
            "test_first_red", "focused_tests", "related_regressions", "full_suite",
            "audit_generation", "documentation_links", "stage0_manifest",
            "toolchain_lock", "compileall", "edition_freeze",
        ))
        and verification.get("git_diff_check", "").lower().startswith("passed")
        and TASK_150_DEFINITION.lower() in record
        and all(phrase in record for phrase in (
            "initializer-driven and local", "not whole-program inference",
            "empty array", "explicit array annotation", "function parameters",
            "task 42", "temporary python", "not native compilation",
        ))
        and "def check_variable(" in implementation
        and all(name in tests for name in TASK_150_TEST_METHODS)
    )


def task_151_declared_status() -> str:
    """Read Task151's declared state without treating it as verification."""
    try:
        manifest = json.loads(TASK_151_MANIFEST.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return "not_started"
    status = manifest.get("status")
    if status in {"verified", "implemented_not_verified", "partially_implemented", "not_started", "blocked", "deferred"}:
        return status
    return "partially_implemented"


def verify_task_151_focused_tests() -> None:
    """Run the Task151 annotation acceptance matrix before audit generation."""
    required = (TASK_151_MANIFEST, TASK_151_RECORD, TASK_151_TESTS, TASK_151_SEMANTICS, TASK_151_PARSER)
    if not all(path.is_file() for path in required):
        raise RuntimeError("Task151 requires its annotation evidence, parser/checker, and acceptance tests")
    environment = os.environ.copy()
    environment["ARC_AUDIT_GENERATION"] = "1"
    result = subprocess.run(
        [sys.executable, "-m", "unittest", "tests.test_task_151_explicit_type_annotations", "-q"],
        cwd=ROOT,
        env=environment,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError("Task151 explicit-annotation tests failed\n" + details)


def task_151_manifest_is_verified() -> bool:
    """Require the frozen annotation contract and every Task151 verification gate."""
    try:
        manifest = json.loads(TASK_151_MANIFEST.read_text(encoding="utf-8"))
        record = " ".join(TASK_151_RECORD.read_text(encoding="utf-8").split()).lower()
        tests = TASK_151_TESTS.read_text(encoding="utf-8")
        semantics = TASK_151_SEMANTICS.read_text(encoding="utf-8")
        parser = TASK_151_PARSER.read_text(encoding="utf-8")
        annotation_policy = (ROOT / "spec" / "type-annotation-policy.md").read_text(encoding="utf-8").lower()
        type_system = (ROOT / "spec" / "type-system.md").read_text(encoding="utf-8").lower()
        grammar = (ROOT / "spec" / "Arc.ebnf").read_text(encoding="utf-8")
    except (OSError, json.JSONDecodeError):
        return False
    verification = manifest.get("verification", {})
    requirements = manifest.get("requirements", {})
    return (
        manifest.get("schema") == "arc-task-151-explicit-type-annotations-v1"
        and manifest.get("task") == 151
        and manifest.get("definition") == TASK_151_DEFINITION
        and manifest.get("status") == "verified"
        and manifest.get("authoritative_specifications") == [
            "spec/type-annotation-policy.md", "spec/type-system.md", "spec/Arc.ebnf"
        ]
        and manifest.get("implementation") == "compiler/stage0/arc0/semantics.py:type_from_ref and Checker.check_variable"
        and manifest.get("annotation_rules") == {
            "supported_type_references_resolve_through_frozen_registry": True,
            "unknown_and_invalid_types_are_rejected": True,
            "var_const_and_type_first_annotations_are_checked": True,
            "function_parameter_and_return_type_annotations_remain_explicit": True,
            "aliases_and_array_element_types_use_exact_identity": True,
            "annotated_initializer_does_not_gain_implicit_conversion": True,
            "only_array_annotation_contextualizes_empty_array": True,
            "explicit_conversion_policy_remains_separate": True,
        }
        and set(requirements) == TASK_151_REQUIREMENTS
        and all(value is True for value in requirements.values())
        and manifest.get("tests", {}).get("test_count") == len(TASK_151_TEST_METHODS)
        and set(manifest.get("tests", {}).get("method_names", [])) == TASK_151_TEST_METHODS
        and all("passed" in verification.get(key, "").lower() for key in (
            "test_first_red", "focused_tests", "related_regressions", "full_suite",
            "audit_generation", "documentation_links", "stage0_manifest",
            "toolchain_lock", "compileall", "edition_freeze",
        ))
        and verification.get("git_diff_check", "").lower().startswith("passed")
        and TASK_151_DEFINITION.lower() in record
        and all(code.lower() in record for code in (
            "arc300", "arc301", "arc318", "arc319", "arc325", "arc326"
        ))
        and all(phrase in record for phrase in (
            "exactly", "empty array", "no implicit conversion", "frozen",
            "python remains only the temporary stage 0 bootstrap",
            "reference evaluator", "separate from compiler/native compilation", "self-hosting",
        ))
        and "every annotation names a type in the frozen arc 0.1 registry" in " ".join(annotation_policy.split())
        and "annotations check exact compatibility" in " ".join(type_system.split())
        and 'TypeName              = "bool"' in grammar
        and "def type_from_ref(" in semantics
        and "type_from_ref(parameter.type_ref" in semantics
        and "type_from_ref(declaration.return_type" in semantics
        and "self.check_expression(declaration.initializer, scope, declared)" in semantics
        and "if declaration.type_ref and not same_type(actual, declared):" in semantics
        and "def looks_like_type_declaration(" in parser
        and "self.peek().lexeme not in TYPE_NAMES" in parser
        and all(name in tests for name in TASK_151_TEST_METHODS)
    )


def classify(
    records: dict[int, dict[str, object]],
    *,
    task_11_verified: bool,
    task_12_verified: bool,
    task_13_verified: bool,
    task_14_verified: bool,
    task_15_verified: bool,
    task_16_verified: bool,
    task_17_verified: bool,
    task_18_verified: bool,
    task_21_verified: bool,
    task_22_verified: bool,
    task_23_verified: bool,
    task_25_verified: bool,
    task_26_verified: bool,
    task_27_verified: bool,
    task_28_verified: bool,
    task_29_verified: bool,
    task_30_verified: bool,
    task_32_verified: bool,
    task_33_verified: bool,
    task_35_verified: bool,
    task_36_verified: bool,
    task_37_verified: bool,
    task_38_verified: bool,
    task_39_verified: bool,
    task_40_verified: bool,
    task_41_verified: bool,
    task_42_verified: bool,
    task_43_verified: bool,
    task_44_verified: bool,
    task_45_verified: bool,
    task_47_verified: bool,
    task_48_verified: bool,
    task_49_verified: bool,
    task_50_verified: bool,
    task_51_verified: bool,
    task_52_verified: bool,
    task_53_verified: bool,
    task_54_verified: bool,
    task_55_verified: bool,
    task_57_verified: bool,
    task_58_verified: bool,
    task_59_verified: bool,
    task_60_verified: bool,
    task_61_verified: bool,
    task_62_verified: bool,
    task_63_verified: bool,
    task_64_verified: bool,
    task_65_verified: bool,
    task_66_verified: bool,
    task_67_verified: bool,
    task_68_verified: bool,
    task_69_verified: bool,
    task_70_verified: bool,
    task_71_verified: bool,
    task_72_verified: bool,
    task_73_verified: bool,
    task_74_verified: bool,
    task_75_verified: bool,
    task_76_verified: bool,
    task_77_verified: bool,
    task_78_verified: bool,
    task_79_verified: bool,
    task_80_verified: bool,
    task_81_verified: bool,
    task_82_verified: bool,
    task_83_verified: bool,
    task_84_verified: bool,
    task_85_verified: bool,
    task_86_verified: bool,
    task_87_verified: bool,
    task_88_verified: bool,
    task_89_verified: bool,
    task_90_verified: bool,
    task_91_verified: bool,
    task_92_verified: bool,
    task_93_verified: bool,
    task_94_verified: bool,
    task_95_verified: bool,
    task_96_verified: bool,
    task_97_verified: bool,
    task_98_verified: bool,
    task_99_verified: bool,
    task_101_verified: bool,
    task_102_verified: bool,
    task_103_verified: bool,
    task_104_verified: bool,
    task_105_verified: bool,
    task_106_verified: bool,
    task_107_verified: bool,
    task_108_verified: bool,
    task_109_verified: bool,
    task_110_verified: bool,
) -> None:
    task_111_verified = task_111_record_is_verified()
    task_112_verified = task_112_record_is_verified()
    task_113_verified = task_113_record_is_verified()
    task_114_verified = task_114_record_is_verified()
    task_115_verified = task_115_record_is_verified()
    task_116_verified = task_116_record_is_verified()
    apply_range(records, 1, 1, "verified", "docs/learning/task-001-binary-and-integer-representation.md records the exact Task 1 definition, explanations, conversions, signed/unsigned ranges, two's-complement encoding/decoding, worked examples, and verification questions; tests/test_learning_tasks_1_3.py validates the calculations and record.")
    apply_range(records, 2, 2, "verified", "docs/learning/task-002-cpu-and-memory-foundations.md records the exact Task 2 definition, high-level CPU/register/ALU/ISA/bus/cache/RAM explanations, worked execution and locality examples, and verification questions; tests/test_learning_tasks_1_3.py validates coverage.")
    apply_range(records, 3, 3, "verified", "docs/learning/task-003-code-to-process-artifacts.md records the exact Task 3 definition, source/assembly/machine/object/executable/library/process distinctions, conceptual pipeline, worked example, and verification questions; tests/test_learning_tasks_1_3.py validates coverage.")
    apply_range(records, 4, 4, "verified", "docs/learning/task-004-memory-foundations.md records the exact Task 4 definition, explanations of stack/heap/virtual memory/address spaces/pages/alignment/protection, diagrams, practical examples, misconceptions, knowledge-check answers, and an evidence matrix; tests/test_learning_task_4.py validates the required coverage.")
    apply_range(records, 5, 5, "verified", "docs/learning/task-005-process-foundations.md records the exact Task 5 definition, process-startup sequence, environment/argument behavior, standard streams, exit codes, practical examples, misconceptions, knowledge-check answers, and an evidence matrix; tests/test_learning_task_5.py validates the required coverage.")
    apply_range(records, 6, 6, "verified", "docs/learning/task-006-operating-system-and-runtime-foundations.md records the exact Task 6 definition, operating-system and kernel roles, system calls, loaders, linkers, runtime libraries, relationships, diagrams, practical examples, misconceptions, answered knowledge checks, and an evidence coverage matrix; tests/test_learning_task_6.py validates the required public artifact.")
    apply_range(
        records,
        7,
        7,
        "verified",
        "Task 7 is host-scoped: the documented bootstrap host is Windows, and docs/learning/task-007-linking-and-executable-foundations.md records the exact definition, static/dynamic linking, relocatable object files, symbol resolution, libraries, relocations, linker/loader relationships, trade-offs, practical examples, diagrams, misconceptions, answered knowledge checks, and an evidence coverage matrix. tests/test_learning_task_7.py passes all four public-artifact checks. The record and scripts/inspect_pe.py contain actual inspection evidence for C:\\Windows\\System32\\where.exe as a PE32+ x86-64/AMD64 executable with headers, an import-directory RVA/size, and dependencies including msvcrt.dll and KERNEL32.dll; inspecting that native executable on the chosen Windows host satisfies Task 7.",
        "The intended x86-64 Linux/ELF target remains a separate target-specific limitation for future Tasks 17/18 evidence: WSL reports that Linux is not installed and no verified Linux/ELF inspection toolchain or executable is available. The current evidence is Windows PE, not Linux ELF, and this is not a Task 7 failure.",
    )
    apply_range(
        records,
        8,
        8,
        "verified",
        "docs/learning/task-008-terminal-filesystem-process-foundations.md records the exact Task 8 definition, terminal use, filesystem paths, permissions, processes, shell pipelines, Windows/PowerShell and POSIX comparisons, relationships, diagrams, practical examples, misconceptions, answered knowledge checks, and an evidence coverage matrix. tests/test_learning_task_8.py passes all four public-artifact checks, and the bounded roadmap-audit run passes.",
        "The reproducible hands-on evidence is Windows/PowerShell on the documented host. POSIX commands are comparison guidance; Linux tools, a native Arc executable, and self-hosting are not claimed by Task 8.",
    )
    apply_range(
        records,
        9,
        9,
        "verified",
        "docs/learning/task-009-logic-sets-relations-functions-proofs.md records the exact Task 9 definition and complete coverage of propositional logic, truth tables, predicates, sets, relations, functions, and basic proof techniques, including definitions, relationships, worked examples, truth tables, diagrams, common mistakes, answered knowledge checks, an evidence coverage matrix, and bounded verification evidence. tests/test_learning_task_9.py passes the public-artifact checks, and the roadmap-audit test validates the generated 770-record audit.",
        "This is a learning artifact and documentation/audit verification only; it does not implement Arc syntax, types, compiler architecture, native compilation, or self-hosting. Python remains the temporary Stage 0 boundary and the reference evaluator remains separate.",
    )
    apply_range(
        records,
        10,
        10,
        "verified",
        "docs/learning/task-010-binary-modular-bitwise-overflow.md records the exact Task 10 definition and complete coverage of binary arithmetic, modular arithmetic, bitwise operations, and integer overflow, including relationships, worked calculations, diagrams, misconceptions, answered knowledge checks, an evidence coverage matrix, and bounded verification evidence. tests/test_learning_task_10.py passes the public-artifact checks, and the roadmap-audit test validates the generated 770-record audit.",
        "This is a learning artifact and documentation/audit verification only; it does not implement Arc syntax, types, compiler architecture, native compilation, or self-hosting. Python remains the temporary Stage 0 boundary and the reference evaluator remains separate.",
    )
    if task_11_verified:
        apply_range(
            records,
            11,
            11,
            "verified",
            "docs/learning/task-011-functions-recursion-induction-invariants-termination.md records the exact Task 11 definition and complete coverage of functions, recursion, induction, invariants, and termination arguments, including relationships, worked examples/proofs, diagrams, misconceptions, answered knowledge checks, an evidence coverage matrix, and bounded reproducible verification evidence. tests/test_learning_task_11.py passes all four focused public-artifact tests; scripts/generate_task_audit.py requires that pass before emitting this verified status.",
            "This is a learning artifact and documentation/audit verification only; it does not implement Arc syntax, compiler source, native compilation, or self-hosting. Python remains temporary Stage 0 and the reference evaluator remains separate.",
        )
    else:
        apply_range(records, 11, 11, "not_started", "Task 11 focused verification has not passed.")
    if task_12_verified:
        apply_range(
            records,
            12,
            12,
            "verified",
            "docs/learning/task-012-data-structures.md records the exact Task 12 definition and complete coverage of arrays, linked lists, stacks, queues, hash tables, trees, heaps, graphs, and tries, including representations, operations, complexity/trade-offs, relationships, worked examples, diagrams, misconceptions, answered knowledge checks, an evidence coverage matrix, and bounded reproducible verification evidence. tests/test_learning_task_12.py passes all four focused public-artifact tests; scripts/generate_task_audit.py requires that pass before emitting this verified status.",
            "This is a learning artifact and documentation/audit verification only; it does not implement Arc syntax, compiler source, native compilation, or self-hosting. Python remains temporary Stage 0 and the reference evaluator remains separate.",
        )
    else:
        apply_range(records, 12, 12, "not_started", "Task 12 focused verification has not passed.")
    if task_13_verified:
        apply_range(
            records,
            13,
            13,
            "verified",
            "docs/learning/task-013-algorithm-analysis-complexity.md records the exact Task 13 definition and complete coverage of algorithm analysis, Big-O, Big-Theta, Big-Omega, time complexity, and space complexity, including relationships, worked examples, diagrams, misconceptions, answered knowledge checks, an evidence coverage matrix, and bounded reproducible verification evidence. tests/test_learning_task_13.py passes all focused public-artifact tests; scripts/generate_task_audit.py requires that pass before emitting this verified status.",
            "This is a learning artifact and documentation/audit verification only; it does not implement Arc syntax, compiler source, native compilation, or self-hosting. Python remains temporary Stage 0 and the reference evaluator remains separate.",
        )
    else:
        apply_range(records, 13, 13, "not_started", "Task 13 focused verification has not passed.")
    if task_14_verified:
        apply_range(
            records,
            14,
            14,
            "verified",
            "docs/learning/task-014-algorithmic-techniques.md records the exact Task 14 definition and complete coverage of sorting, searching, graph traversal, shortest paths, dynamic programming, greedy methods, and amortized analysis, including relationships, worked examples, diagrams, misconceptions, answered knowledge checks, an evidence coverage matrix, and bounded reproducible verification evidence. tests/test_learning_task_14.py passes all focused public-artifact tests; scripts/generate_task_audit.py requires that pass before emitting this verified status.",
            "This is a learning artifact and documentation/audit verification only; it does not implement Arc syntax, compiler source, native compilation, or self-hosting. Python remains temporary Stage 0 and the reference evaluator remains separate.",
        )
    else:
        apply_range(records, 14, 14, "not_started", "Task 14 focused verification has not passed.")
    if task_15_verified:
        apply_range(
            records,
            15,
            15,
            "verified",
            "docs/learning/task-015-concurrency-basics.md records the exact Task 15 definition and complete coverage of concurrency basics, race conditions, atomicity, mutual exclusion, deadlocks, starvation, and data races, including relationships, worked examples, diagrams, misconceptions, answered knowledge checks, an evidence coverage matrix, and bounded reproducible verification evidence. tests/test_learning_task_15.py passes all focused public-artifact tests; scripts/generate_task_audit.py requires that pass before emitting this verified status.",
            "This is a learning artifact and documentation/audit verification only; it does not implement Arc syntax, compiler source, native compilation, or self-hosting. Python remains temporary Stage 0 and the reference evaluator remains separate.",
        )
    else:
        apply_range(records, 15, 15, "not_started", "Task 15 focused verification has not passed.")
    if task_16_verified:
        apply_range(
            records,
            16,
            16,
            "verified",
            "docs/learning/task-016-floating-point-and-numerical-error.md records the exact Task 16 definition and complete coverage of floating-point representation, rounding, precision, NaN, infinities, and numerical error, including relationships, worked examples, diagrams, misconceptions, answered knowledge checks, an evidence coverage matrix, and bounded reproducible verification evidence. tests/test_learning_task_16.py passes all focused public-artifact tests; scripts/generate_task_audit.py requires that pass before emitting this verified status.",
            "This is a learning artifact and documentation/audit verification only; it does not implement Arc syntax, compiler source, native compilation, or self-hosting. Python remains temporary Stage 0 and the reference evaluator remains separate.",
        )
    else:
        apply_range(records, 16, 16, "not_started", "Task 16 focused verification has not passed.")
    if task_17_verified:
        apply_range(
            records,
            17,
            17,
            "verified",
            "docs/task-017-host-and-target-selection.md records the exact Task 17 definition and the selected Windows x86-64 bootstrap host plus x86-64 Linux/ELF/System V AMD64 first native target. decisions/0002-first-target.md, decisions/0009-bootstrap-selection-and-backend.md, decisions/0010-initial-subset-target-and-stage-plan.md, and docs/target-config.json corroborate the selection. tests/test_task_17_host_target_selection.py and tests/test_toolchain_config.py pass the focused public-artifact checks; scripts/generate_task_audit.py requires the Task 17 focused test before emitting this verified status.",
            "The native target remains unavailable on the current Windows host. This is a disclosed later native-compilation/toolchain limitation, not a failure of Task 17's selection-and-documentation requirement; no native output or self-hosting claim is made.",
        )
    else:
        apply_range(
            records,
            17,
            17,
            "partially_implemented",
            "decisions/0002-first-target.md and decisions/0010-initial-subset-target-and-stage-plan.md record host/target choices.",
            "Task 17 focused selection evidence has not passed; the native target is also unavailable on the current Windows host.",
        )
    if task_18_verified:
        apply_range(
            records,
            18,
            18,
            "verified",
            "docs/task-018-toolchain-and-bootstrap-tools.md and docs/toolchain-lock.json record the exact Task 18 requirement and pin Python 3.13.17, LLVM 23.1.6 host compiler/toolchain, clang integrated assembler, ld.lld linker, lldb debugger, CMake 4.4.4, Ninja 1.13.2, and the Python unittest test runner. tests/test_task_18_toolchain_lock.py and tests/test_toolchain_lock_validator.py pass; scripts/generate_task_audit.py requires the Task 18 focused test before emitting this verified status. The installation was performed on the selected Windows x86-64 bootstrap host with user-scope CMake/Ninja and installed LLVM 23.1.6.",
            "The selected x86-64 Linux/ELF target remains unavailable: WSL reports Linux is not installed and no verified target sysroot/runtime/execution environment exists. The host-tool pins satisfy the bootstrap-tool requirement without claiming native Arc output, permanent Python implementation, evaluator/native equivalence, or self-hosting.",
        )
    else:
        apply_range(
            records,
            18,
            18,
            "partially_implemented",
            "Python 3.13.17 and standard-library tests are available and recorded in docs/toolchain-lock.json.",
            "Task 18 focused host-tool verification has not passed, and the specified complete selected-target toolchain is not available on the current host.",
        )
    apply_range(records, 19, 20, "verified", "Git history commit 604d118 contains the repository/canonical Arc.md and README.md; later Task 17 and Task 18 commits preserve those files and the canonical repository history.")
    if task_21_verified:
        apply_range(records, 21, 21, "verified", "decisions/0005-license-status.md records the explicit Apache License, Version 2.0 approval; LICENSE contains the complete official Apache-2.0 text; NOTICE and docs/third-party-notices.md record the attribution/dependency boundary; Arc-owned source headers use SPDX-License-Identifier: Apache-2.0; tests/test_task_21_license_comparison.py and tests/test_task_21_audit_status.py pass.")
    else:
        apply_range(records, 21, 21, "deferred", "The Apache-2.0 decision or its focused artifact verification has not passed; Task 21 must not be marked verified.", "The final license evidence is incomplete or its focused tests failed.")
    if task_22_verified:
        apply_range(records, 22, 22, "verified", "CONTRIBUTING.md, CODE_OF_CONDUCT.md, SECURITY.md, SUPPORT.md, and CHANGELOG.md exist with the required workflow, conduct, security, support, and release-history content; tests/test_task_22_governance_docs.py passes and the generator requires that focused test before emitting this verified status.")
    else:
        apply_range(records, 22, 22, "partially_implemented", "CONTRIBUTING.md, SECURITY.md, and CHANGELOG.md exist.", "CODE_OF_CONDUCT.md, SUPPORT.md, or the focused Task 22 documentation verification is incomplete.")
    if task_23_verified:
        apply_range(records, 23, 23, "verified", "All Section 196 directories exist and each listed subsystem directory contains a short README.md; tests/test_task_23_repository_structure.py passes and the generator requires that focused structure test before emitting this verified status.")
    else:
        apply_range(records, 23, 23, "partially_implemented", "Core directories exist, but the complete Section 196 structure and per-area README documentation are incomplete.")
    apply_range(records, 24, 24, "verified", ".gitignore is present and tracked in the repository.")
    if task_25_verified:
        apply_range(
            records,
            25,
            25,
            "verified",
            "The exact Task 25 definition is preserved in Arc.md and its repository artifacts are present: .github/pull_request_template.md, .github/CODEOWNERS with * @Dev-Akie, all three .github/ISSUE_TEMPLATE files, docs/task-025-governance-configuration.md, docs/task-025-hosting-access-inspection.md, and docs/release-tagging-policy.md. The authorized fast-forward push advanced public Dev-Akie/Arc main from 1ec13172ed921a698d87ef82334f1c0f821701b2 to f3b97ead7392dba32791bfeb5e89af9576c7fd68 with pre-push divergence 0 19. The subsequent Task 25 evidence-sync commit dd2646b9b9dc48eaf6048968a1673c47463e1ede was pushed without rewriting history; final git ls-remote origin refs/heads/main returned dd2646b9b9dc48eaf6048968a1673c47463e1ede and matched local HEAD. The public GET /branches/main response observed protected=true when main was at f3b97ead7392dba32791bfeb5e89af9576c7fd68, before the final evidence-sync commit; repository metadata confirms public visibility, owner=Dev-Akie, and default_branch=main. GitHub's push response explicitly says this operation bypassed the pull-request and expected stage0 rules. This proves the authorized push and operation-specific bypass, not a reviewed merge, successful hosted stage0 run, general administrator role, or non-bypass enforcement. The rule's administrator/bypass exclusion remains disabled. Earlier authenticated settings-page evidence records required PR, one approval, stale-review dismissal, Code Owner review, stage0, up-to-date branches, and conversation resolution; unauthenticated branch-protection details returned HTTP 401. Earlier public API evidence confirms active ruleset 28332066 for refs/tags/v* with deletion, non-fast-forward, and update restrictions, and public CODEOWNERS/issue-template files; latest re-fetch requests were rate-limited. Task 25 focused tests pass 12/12; the full suite passes 696 tests in 618.622 seconds (OK). Audit generation emits 770 task records and a 64-phase/860-card board; documentation links pass 259/53/0; Stage 0 reports Python 3.13.17 and native_output=false; toolchain lock is valid with native Linux/ELF tools blocked on this Windows host; compileall and git diff --check pass. Task 26 is verified and Task 56 remains deferred under its exact clause. Task 126 was selected after Task 125; its current status is recorded separately.",
            "Historical hosted Task 25 stage0 run 46252378458 for baseline a71327b concluded failure; this dated observation is not a Task 25 hosted-CI success claim. Task 26's later correction and successful hosted runs remain independently verified. The current push bypassed PR and expected-stage0 rules as GitHub explicitly reported; it is not described as a reviewed merge or CI pass. Exact branch controls remain attributed to the earlier authenticated settings page because the latest unauthenticated detail endpoint returned HTTP 401. Task 25 does not claim native compilation, permanent Python, an evaluator-as-compiler, or Arc self-hosting.",
        )
    elif task_25_verified is False:
        apply_range(records, 25, 25, "partially_implemented", "The repository-controlled Task 25 artifacts exist, but the hosted configuration evidence or focused verification is not complete.", "Actual branch protection, active code ownership, protected release tags, or their independent verification remain incomplete. Task 26 must not be advanced or verified.")
    else:
        apply_range(records, 25, 25, "not_started", "The Task 25 focused local-artifact verification has not passed.")
    if task_25_verified:
        records[25]["evidence"] += (
            " Final authenticated hosted revalidation on 2026-12-05: GitHub /user returned login Dev-Akie; repository permissions are admin=true, push=true, maintain=true; public Dev-Akie/Arc uses default branch main. The authorized fast-forward moved main from dd2646b9b9dc48eaf6048968a1673c47463e1ede to ebbbd6aa190ef9066214c642e2094a7c9c1aa08c after pre-push divergence 0 10; authenticated commit GET and git ls-remote agree at the new SHA. The complete authenticated branch GET confirms enforce_admins=true, required pull request reviews with one approval, stale-review dismissal, Code Owner reviews, strict stage0, conversation resolution, and disabled force pushes/deletions. Ruleset 28332066 is active for refs/tags/v* with deletion, non-fast-forward, and update rules and no bypass actors. Authenticated hosted reads confirm * @Dev-Akie, all three issue templates, and the release-tagging policy. Dev-Akie/CITE-Track was not accessed or changed. Task 25 focused governance tests pass 13/13 in 0.137 seconds, the exact individual-audit row regression passes 1/1 in 0.006 seconds, and the sanitized complete suite passes 749 tests in 701.484 seconds (OK); docs links pass 277/55/0, Stage0 reports Python 3.13.17 with native_output=false, the toolchain lock has zero errors, and compileall passes. Tasks 26 through 138 are verified; Task139 is the next globally eligible task."
        )
        records[25]["limitation"] += (
            " The earlier admin-bypass-disabled setting and anonymous HTTP 401/rate-limit observations are historical and were superseded on 2026-12-05: authenticated admin enforcement is now enabled and independently verified. The push before that change bypassed the then-current PR/stage0 rules; this is not a reviewed PR or hosted CI success."
        )
    if task_26_verified:
        apply_range(records, 26, 26, "verified", ".github/workflows/arc-bootstrap.yml runs git diff --check, scripts/check_documentation_links.py, tests.test_repository_layout, deterministic Stage 0 validation, compileall, the complete unittest suite, valid-example check/IR/fmt gates, and invalid-fixture rejection. scripts/check_documentation_links.py, docs/task-026-ci-skeleton.md, tests/test_task_26_ci_skeleton.py, the platform-aware Task 18 test boundary, and the formatter's leading-SPDX preservation fix are present and locally passing. GitHub Actions run 46253632805 for implementation commit 5bc4d05 and final synchronized run 46254155276 for evidence commit 29108d1 both completed successfully in the stage0 job, independently verifying the corrected workflow.", "Task 26 verification covers the CI skeleton and its current bootstrap/compiler-test seams only; it does not claim native compilation, permanent Python, evaluator/native equivalence, or self-hosting.")
    else:
        apply_range(records, 26, 26, "implemented_not_verified", ".github/workflows/arc-bootstrap.yml now runs git diff --check, scripts/check_documentation_links.py, tests.test_repository_layout, deterministic Stage 0 validation, compileall, the complete unittest suite, valid-example check/IR/fmt gates, and invalid-fixture rejection. scripts/check_documentation_links.py, docs/task-026-ci-skeleton.md, tests/test_task_26_ci_skeleton.py, the platform-aware Task 18 test boundary, and the formatter's leading-SPDX preservation fix are present and locally passing.", "The first hosted run for a71327b (GitHub Actions run 46252378458) failed in the old host-specific full-suite checks; corrected run 46253167866 reached the complete suite and then exposed the dropped leading SPDX header in the valid-example formatter gate. A green hosted run of the formatter correction is required before Task 26 is verified; the task does not claim native compilation, permanent Python, evaluator/native equivalence, or self-hosting.")
    if task_27_verified:
        apply_range(records, 27, 27, "verified", "Global Task 27 is evidenced by decisions/0001-bootstrap-strategy.md and decisions/0007-self-hosting-policy.md for bootstrap, decisions/0002-first-target.md for the initial target, decisions/0011-compiler-architecture.md for the compiler architecture, decisions/0012-language-edition.md and decisions/0003-arc-0.1-language-subset.md for the language edition, decisions/0005-license-status.md for the approved license, and decisions/0013-package-trust-model.md for package trust. docs/task-027-architecture-decisions.md maps all six scopes and tests/test_task_27_architecture_decisions.py passes the public artifact checks.", "These are architecture decisions and evidence boundaries, not claims that typed HIR, native code generation, a public package registry, full Arc 1.6 conformance, or self-hosting are implemented.")
    else:
        apply_range(records, 27, 27, "partially_implemented", "Existing ADRs cover bootstrap, initial target, license, and related subset/IR policy; the Task 27 architecture record and focused tests now add dedicated compiler-architecture, language-edition, and package-trust decisions.", "Task 27 remains unverified until the complete decision set is synchronized with the tracker and the final focused, roadmap, full-suite, audit, and diff gates pass.")
    if task_28_verified:
        apply_range(records, 28, 28, "verified", "docs/task-028-project-board.md records the exact definition and boundary; docs/project-board.json and docs/project-board.md are generated from Arc.md and contain all 64 roadmap phases and all 860 global task IDs as separate task cards; tests/test_task_28_project_board.py verifies the exact definition, phase/task coverage, definitions, and board boundaries.", "This is a repository-controlled board artifact. It does not claim that an external GitHub Projects board or hosted dashboard exists.")
    else:
        apply_range(records, 28, 28, "implemented_not_verified", "docs/task-tracker.md and docs/task-audit-1-770.json enumerate the global task IDs.", "The complete repository-controlled project board and focused verification are incomplete; no external project-board integration or dashboard is claimed.")
    if task_29_verified:
        apply_range(records, 29, 29, "verified", "docs/roadmap-deviation-log.md and docs/task-029-decision-log.md record nine deliberate deviations or interpretive choices with rationale, impact, evidence, and exit/correction rules; tests/test_task_29_decision_log.py verifies the exact requirement, entries, evidence references, and non-deviation boundaries.", "The log records project decisions and constraints; it does not claim native compilation, permanent Python, evaluator/native equivalence, or self-hosting.")
    else:
        apply_range(records, 29, 29, "partially_implemented", "ADRs and the task audit record several deviations and sequencing corrections.", "A complete deviation log for every roadmap exception is not complete.")
    if task_30_verified:
        apply_range(records, 30, 30, "verified", "scripts/check_contributor_reproduction.py performs a clean remote git clone and runs the repository's current documentation, layout, Stage 0, toolchain, audit, reproducibility, complete-suite, valid-example, invalid-fixture, and diff checks; docs/task-030-contributor-reproduction.md and docs/task-030-contributor-reproduction-report.json record the exact requirement and actual public-clone evidence; tests/test_task_30_contributor_reproduction.py verifies the public contract and a local git-clone reproduction. The final hosted GitHub Actions run 46258963445 for evidence commit ab79637 completed successfully in the stage0 job.", "This verifies the currently available bootstrap/repository checks only. It does not claim native Arc output, a permanent Python compiler, evaluator/native equivalence, or Arc self-hosting; the selected Linux/ELF target remains unavailable.")
    else:
        apply_range(records, 30, 30, "implemented_not_verified", "scripts/check_contributor_reproduction.py, docs/task-030-contributor-reproduction.md, and tests/test_task_30_contributor_reproduction.py implement and exercise the clean Git-clone contributor gate; the public remote-clone report has not yet been persisted.", "The focused/local clone evidence is present, but the authoritative public remote-clone report and final verification gates are still required.")

    apply_range(records, 31, 31, "verified", "Lexer/parser source and tests use the Arc name, case-sensitive identifiers, and .Arc files.")
    if task_32_verified:
        apply_range(records, 32, 32, "verified", "docs/task-032-source-encoding-and-newline-policy.md freezes strict UTF-8 input, optional leading UTF-8 BOM handling, accepted LF/CRLF forms, canonical LF normalization, bare-CR rejection with ARC005, and optional final newlines. compiler/stage0/arc0/source.py implements the boundary; tests/test_task_32_source_policy.py and tests/test_source_loader.py pass the focused coverage.", "This freezes the Stage 0 source boundary only. It does not complete later whitespace/comment, Unicode identifier, literal, byte-offset, native compilation, permanent-Python, evaluator/native-equivalence, or self-hosting requirements.")
    else:
        apply_range(records, 32, 32, "implemented_not_verified", "CLI/source loading validates UTF-8; source.py and tests provide source text handling.", "The complete newline policy and conformance corpus are not frozen.")
    if task_33_verified:
        apply_range(
            records,
            33,
            33,
            "verified",
            "docs/task-033-whitespace-comments-and-documentation.md and spec/comment-policy.md freeze the exact Task 33 whitespace, non-significant indentation, ordinary line/block comment, documentation-comment, and non-nesting block-comment rules. compiler/stage0/arc0/lexer.py retains DOC_COMMENT tokens and reports ARC101 for unterminated blocks; ast.py/parser.py preserve and attach documentation values; tests/test_task_33_lexical_policy.py and the existing compiler suite pass before this audit is emitted.",
            "This freezes the source/AST lexical boundary for the Stage 0 subset. It does not claim a complete Unicode lexical corpus, a documentation generator, native compilation, permanent Python, evaluator/native equivalence, or self-hosting.",
        )
    else:
        apply_range(records, 33, 33, "implemented_not_verified", "The Task 33 lexer/parser slice and policy record exist.", "The focused lexical-policy verification has not passed, so the complete whitespace/comment freeze is not verified.")
    apply_range(records, 34, 34, "verified", "Parser, formatter, examples, and tests enforce semicolons for the supported declarations/statements/blocks.")
    if task_35_verified:
        apply_range(
            records,
            35,
            35,
            "verified",
            "docs/task-035-identifier-policy.md and spec/identifier-policy.md freeze the ASCII-only identifier start/continuation rules, case sensitivity, Unicode rejection policy, exact reserved and contextual keyword inventories, backtick boundary, and camelCase/PascalCase naming conventions. compiler/stage0/arc0/lexer.py centralizes RESERVED_WORDS, CONTEXTUAL_KEYWORDS, KEYWORDS, and ASCII identifier scanning; parser.py rejects reserved words in type/name positions. tests/test_task_35_identifier_policy.py and the existing compiler suite pass before this audit is emitted.",
            "This freezes the Arc 0.1 source/lexer/parser boundary. It does not claim Unicode normalization/spoofing support, web-domain parsing, native compilation, permanent Python, evaluator/native equivalence, or self-hosting.",
        )
    else:
        apply_range(records, 35, 35, "partially_implemented", "Lexer recognizes the tested ASCII identifier/keyword subset.", "The complete ASCII-only Unicode policy, reserved/contextual keyword inventory, naming record, and focused verification are incomplete.")
    if task_36_verified:
        apply_range(
            records,
            36,
            36,
            "verified",
            "docs/task-036-string-and-unicode-policy.md and spec/string-policy.md freeze double-quoted strings, the closed escape set, single-scalar characters, r\"...\" raw strings, balanced interpolation with doubled literal braces, and Unicode-scalar string indexing. compiler/stage0/arc0/lexer.py carries raw/interpolated token state, validates Unicode scalar escapes and interpolation balance, evaluator.py preserves the reference-evaluator boundary, semantics.py types string indexing as char, lowering.py and ir.py verify string index loads as char, and formatter.py round-trips raw mode. tests/test_task_36_string_policy.py passes the focused lexer/evaluator/formatter/type/IR checks alongside the compiler and IR suites.",
            "This freezes the Arc 0.1 string boundary in the Stage 0 bootstrap. It does not claim byte/grapheme APIs, native compilation, permanent Python, evaluator/native equivalence, or self-hosting.",
        )
    else:
        apply_range(records, 36, 36, "partially_implemented", "Basic strings, interpolation, and malformed-string diagnostics exist in lexer/evaluator/tests.", "The frozen raw-string, balanced-interpolation, Unicode-scalar escape/indexing policy and focused verification are incomplete.")
    if task_37_verified:
        apply_range(
            records,
            37,
            37,
            "verified",
            "docs/task-037-numeric-literal-policy.md and spec/numeric-literal-policy.md freeze decimal, binary, octal, hexadecimal, separator, decimal floating/exponent, fixed-width suffix, unary-sign, contextual/default-type, range, and invalid-literal rules. compiler/stage0/arc0/lexer.py validates complete numeric candidates and records base/suffix metadata; tokens.py, ast.py, parser.py, and formatter.py preserve the spelling; semantics.py enforces the Stage 0 range and suffix boundaries. tests/test_task_37_numeric_policy.py passes the focused lexer/parser/checker/evaluator/formatter tests alongside the compiler and IR suites.",
            "This freezes and verifies the numeric source boundary in the temporary Python Stage 0 bootstrap. Non-default fixed-width suffix semantics remain an explicit later type-system task; the reference evaluator remains separate from native compilation, and no self-hosting claim follows.",
        )
    else:
        apply_range(records, 37, 37, "partially_implemented", "Basic decimal numeric values and malformed-number diagnostics exist in lexer/evaluator/tests.", "Approved bases, separators, suffixes, exponents, and complete invalid-literal coverage are incomplete.")
    if task_38_verified:
        apply_range(
            records,
            38,
            38,
            "verified",
            "docs/task-038-main-entry-and-exit-contract.md and spec/runtime-semantics.md freeze the exact public int main() signature, zero-argument invocation, integer result, and process exit-code contract. compiler/stage0/arc0/semantics.py enforces ARC303–ARC306; evaluator.py returns EvaluationResult.exit_code; cli.py propagates the reference result for run; tests/test_task_38_main_contract.py passes positive/negative signature, evaluator, and CLI status checks alongside compiler and CLI tests.",
            "This verifies the contract against the temporary Python Stage 0 reference evaluator and CLI. It does not claim native compilation, a permanent Python implementation, evaluator/native equivalence, or self-hosting.",
        )
    else:
        apply_range(records, 38, 38, "implemented_not_verified", "The checker enforces public int main() and the evaluator returns the process exit code for the supported subset.", "The exact contract record and focused verification are incomplete.")
    if task_39_verified:
        apply_range(
            records,
            39,
            39,
            "verified",
            "docs/task-039-primitive-type-policy.md and spec/type-system.md freeze bool, i8/i16/i32/i64/i128, u8/u16/u32/u64/u128, f32, f64, and string. semantics.py registers the exact primitive inventory, preserves int/float as i64/f64 aliases, classifies integer/floating families, parser.py and spec/Arc.ebnf accept the frozen names, and tests/test_task_39_primitive_types.py passes the inventory, signature, alias, and exact-main checks.",
            "This verifies the Arc 0.1 primitive type inventory and Stage 0 front-end identity boundary. Width-specific arithmetic/range/rounding/native ABI behavior remains later semantic/backend work; the reference evaluator is separate, Python remains temporary, and no native or self-hosting claim follows.",
        )
    else:
        apply_range(records, 39, 39, "partially_implemented", "The Stage 0 subset has int, float, bool, string, char, and void representations.", "Fixed-width signed/unsigned integers, f32/f64 distinctions, and the complete 0.1 type inventory are incomplete.")
    if task_40_verified:
        apply_range(
            records,
            40,
            40,
            "verified",
            "docs/task-040-type-membership-decisions.md and spec/type-system.md decide each Task 40 subject: char is included as a Unicode scalar, void is included as the canonical no-value result, byte is deferred in favor of u8, unit is deferred as a separate spelling, and null is deferred. Existing semantics.py/parser.py/Arc.ebnf evidence the included/deferred boundary; tests/test_task_40_type_membership.py passes the record-coverage, positive char/void, negative byte/unit/null, and grammar-boundary checks.",
            "This verifies the Arc 0.1 source/type decision and the temporary Python Stage 0 boundary. It does not claim native compilation, a permanent Python implementation, evaluator/native equivalence, or self-hosting.",
        )
    else:
        apply_range(records, 40, 40, "implemented_not_verified", "The subset decision and semantics include char and void; byte/null are deferred.", "The complete type decision is not an edition-complete conformance result.")
    if task_41_verified:
        apply_range(
            records,
            41,
            41,
            "verified",
            "docs/task-041-binding-policy.md and spec/binding-policy.md freeze initialized var/const declarations, explicit annotations, mutable versus immutable reassignment, initialization-before-declaration, same-scope duplicate rejection, and nested-scope shadowing. compiler/stage0/arc0/parser.py and ast.py preserve the declaration form; semantics.py enforces exact initializer compatibility, ARC320 duplicate rejection, and ARC345 immutable-assignment rejection; evaluator.py preserves lexical environments and mutability; tests/test_task_41_binding_policy.py passes the public-record, missing-initializer, reassignment, duplicate, shadowing, and evaluator-result checks.",
            "This verifies the Arc 0.1 binding/source boundary in the temporary Python Stage 0 and separate reference evaluator. It does not claim native compilation, a permanent Python implementation, evaluator/native equivalence, self-hosting, or the later Tasks 49–50 complete initialization/name-resolution corpus.",
        )
    else:
        apply_range(records, 41, 41, "implemented_not_verified", "var/const, annotations, local inference, reassignment, and shadowing behavior exist in the bootstrap subset.", "The frozen binding record and focused verification are incomplete.")
    if task_42_verified:
        apply_range(
            records,
            42,
            42,
            "verified",
            "docs/task-042-type-annotation-policy.md and spec/type-annotation-policy.md freeze explicit function parameter/return and type-first annotations, optional var/const annotations, initializer-driven local inference, exact alias/array compatibility, explicit empty-array context, and the no-numeric-widening boundary. parser.py and spec/Arc.ebnf enforce declaration sites; semantics.py resolves annotated expected types before checking initializers, infers only unannotated var/const bindings, rejects ARC325 uncontextualized empty arrays and ARC318 mismatches, and tests/test_task_42_type_annotation_policy.py passes the record, positive annotation/inference, no-widening, empty-array, and missing-function-annotation checks.",
            "This verifies the Arc 0.1 annotation/source boundary in the temporary Python Stage 0 and separate reference evaluator. It does not claim native compilation, a permanent Python implementation, evaluator/native equivalence, self-hosting, or later generic/whole-program inference.",
        )
    else:
        apply_range(records, 42, 42, "implemented_not_verified", "Explicit annotations and limited local inference exist in the bootstrap subset.", "The Task 42 annotation/inference record and focused verification are incomplete.")
    if task_43_verified:
        apply_range(
            records,
            43,
            43,
            "verified",
            "docs/task-043-operator-policy.md and spec/operator-policy.md freeze the Arc 0.1 arithmetic, comparison, equality, logical, bitwise, shift, assignment, and compound-assignment vocabulary. compiler/stage0/arc0/operator_policy.py centralizes the selected forms and the explicit Stage 0 implementation boundary; parser.py imports the Stage 0 assignment/unary inventory; the separate evaluator and existing checker/lowering cover the implemented subset; tests/test_task_43_operator_policy.py passes the exact-definition, inventory, public-reference-path, and negative bitwise/shift boundary checks.",
            "Bitwise and shift forms are selected for Arc 0.1 but are not yet implemented by the temporary Stage 0 parser/evaluator/lowering; later implementation tasks must add their typing, runtime, and native-lowering evidence. This policy freeze is not native compilation, permanent Python, evaluator/native equivalence, or self-hosting.",
        )
    else:
        apply_range(records, 43, 43, "partially_implemented", "Core arithmetic, comparison, logical, assignment, compound-assignment, and policy-source scaffolding exist.", "The complete Task 43 operator freeze and focused verification are incomplete.")
    if task_44_verified:
        apply_range(
            records,
            44,
            44,
            "verified",
            "docs/task-044-precedence-policy.md and spec/evaluation-order.md publish the complete Arc 0.1 selected-operator precedence and associativity table, including explicit postfix/prefix rows, arithmetic/comparison/equality/bitwise/shift/logical rows, right-associative assignment and compound assignment, the exact `**` exclusion decision, and the implementation boundary. compiler/stage0/arc0/operator_policy.py centralizes the source precedence/associativity map; parser.py derives its Stage 0 binary precedence from that map; tests/test_task_44_precedence_policy.py passes source/spec coverage, parser alignment, public reference-path grouping, right-associative assignment, and the negative `**` boundary checks.",
            "Bitwise and shift forms are selected in the Arc 0.1 table but remain later Stage 0 implementation work. This policy/parser freeze is not native compilation, permanent Python, evaluator/native equivalence, or self-hosting.",
        )
    else:
        apply_range(records, 44, 44, "partially_implemented", "Core expression precedence parsing and evaluation-order notes exist.", "The complete authoritative operator-precedence and associativity table and focused verification are incomplete.")
    if task_45_verified:
        apply_range(
            records,
            45,
            45,
            "verified",
            "docs/task-045-evaluation-order-policy.md and spec/evaluation-order.md freeze left-to-right evaluation for operands, array elements, arguments, index collection/index pairs, field-access objects, and statically named calls. compiler/stage0/arc0/evaluator.py evaluates those surfaces in order; lowering.py emits the corresponding typed IR operands in order; tests/test_task_45_evaluation_order.py passes the exact-definition/coverage checks, reference-evaluator observable sequence, equivalent test-only IR execution, and call/member instruction-order assertions.",
            "The contract is verified for the named-call, `.length`, and supported expression subset. Short-circuit semantics remain Task 46; assignment lvalue/definite-initialization rules remain Task 49. This is not native compilation, permanent Python, evaluator/native equivalence, or self-hosting.",
        )
    else:
        apply_range(records, 45, 45, "implemented_not_verified", "The evaluator and lowering already evaluate supported operands, arguments, member objects, and calls in source order.", "The exact Task 45 record and dedicated observable evaluator/IR verification are incomplete.")
    apply_range(records, 46, 46, "verified", "Evaluator and tests enforce short-circuit logical conditions/value lowering.")
    if task_47_verified:
        apply_range(
            records,
            47,
            47,
            "verified",
            "docs/task-047-numeric-semantics-policy.md and spec/numeric-semantics.md freeze signed 64-bit checked integer overflow, truncation-toward-zero division, dividend-signed remainder, distinct ARC423/ARC424 zero diagnostics, the INT_MIN/-1 edge cases, and the absence of implicit wrapping. compiler/stage0/arc0/evaluator.py enforces the policy through checked_int and numeric; tests/test_task_47_numeric_semantics.py passes source-level boundary, division, remainder, and zero-diagnostic checks.",
            "This verifies the Arc 0.1 integer policy through the temporary Python Stage 0 reference evaluator. It does not claim native compilation, a permanent Python compiler, evaluator/native equivalence, or self-hosting. Task 48 is a separate floating-point milestone and is independently verified by its own record and focused tests.",
        )
    else:
        apply_range(records, 47, 47, "partially_implemented", "Checked integer operations and basic numeric runtime failures exist in the reference evaluator.", "The exact Task 47 policy record and focused overflow/division/remainder verification are incomplete.")
    if task_48_verified:
        apply_range(
            records,
            48,
            48,
            "verified",
            "docs/task-048-floating-point-policy.md and spec/numeric-semantics.md freeze binary64/f32 format boundaries, round-to-nearest ties-to-even, signed zero, NaN unordered comparisons and propagation, infinity ordering, checked float conversions with ARC427/ARC430, canonical special-value formatting, and the checked ARC423/ARC424 zero-divisor policy. compiler/stage0/arc0/evaluator.py implements the current reference-path subset; tests/test_task_48_floating_semantics.py plus compiler/IR regression tests pass.",
            "This verifies the floating-point policy through the temporary Python Stage 0 reference evaluator. The typed IR still erases f32 width, no native backend is claimed, and the evaluator remains separate from compiler/native compilation and the future self-hosted Arc compiler.",
        )
    else:
        apply_range(records, 48, 48, "partially_implemented", "Basic floating operations and conversions exist in the reference evaluator.", "The complete Task 48 format, NaN/infinity, conversion, comparison, and focused verification record is incomplete.")
    if task_49_verified:
        apply_range(
            records,
            49,
            49,
            "verified",
            "docs/task-049-assignment-initialization-policy.md and spec/binding-policy.md freeze right-associative assignment, named and array-index lvalues, mutable versus immutable bindings, required declaration initializers, self-read-before-initialization diagnostic ARC353, parser ARC254 invalid-target handling, ARC344/ARC345 target diagnostics, and ARC346 read-only member/string assignment boundaries. compiler/stage0/arc0/semantics.py tracks active initializers; evaluator.py executes the accepted named/index subset; tests/test_task_49_assignment_initialization.py plus compiler/IR regression tests pass.",
            "This verifies the Arc 0.1 assignment and initialization policy through the temporary Python Stage 0 front-end/reference evaluator. Task 50 retains the broader declaration-before-use/name-resolution precedence corpus; no native backend, permanent Python compiler, evaluator/native equivalence, or self-hosting claim is made.",
        )
    else:
        apply_range(records, 49, 49, "partially_implemented", "Scopes, assignments, and type/name checks exist.", "The complete assignment/lvalue, definite-initialization, and read-before-initialization policy and focused verification are incomplete.")
    if task_50_verified:
        apply_range(
            records,
            50,
            50,
            "verified",
            "docs/task-050-scope-visibility-policy.md and spec/binding-policy.md freeze lexical scope nesting, module visibility markers, sequential value declaration-before-use, module-wide function forward calls/recursion, nearest-first value lookup, intrinsic call precedence, separate value/function namespaces, and ARC323/ARC324/ARC340 name diagnostics. compiler/stage0/arc0/semantics.py uses nested Scope lookup and a function-signature pre-pass; evaluator.py mirrors Environment/function lookup; tests/test_task_50_scope_visibility.py plus compiler/IR regression tests pass.",
            "This verifies the Arc 0.1 single-module scope and lookup policy through the temporary Python Stage 0 front-end/reference evaluator. Imports and cross-module visibility remain later work; no native backend, permanent Python compiler, evaluator/native equivalence, or self-hosting claim is made.",
        )
    else:
        apply_range(records, 50, 50, "partially_implemented", "Scopes and type/name checks exist.", "The complete visibility, declaration-before-use, and name-resolution precedence policy and focused verification are incomplete.")
    if task_51_verified:
        apply_range(
            records,
            51,
            51,
            "verified",
            "docs/task-051-block-syntax-policy.md and spec/block-policy.md freeze `{`/`}` block delimiters, recursive standalone nested blocks, the completed-block `};` rule, nested lexical scope boundaries, and ARC221/ARC222/ARC261 diagnostics. spec/Arc.ebnf includes `Block \";\"` as a statement; compiler/stage0/arc0/parser.py, semantics.py, evaluator.py, formatter.py, and the existing lowering.py agree on the Block AST path. tests/test_task_51_block_syntax.py plus compiler/IR regression tests pass.",
            "This verifies the frozen Arc 0.1 Stage 0 block subset through the temporary Python front-end and separate reference evaluator. It does not claim native compilation, permanent Python, evaluator/native equivalence, or self-hosting; the complete Arc 0.1 conformance corpus remains later work.",
        )
    else:
        apply_range(records, 51, 51, "implemented_not_verified", "Parser/evaluator/tests implement blocks, conditionals, switch, loops, functions, calls, and returns for the initial subset.", "The exact Task 51 block policy and focused verification are incomplete.")
    if task_52_verified:
        apply_range(
            records,
            52,
            52,
            "verified",
            "docs/task-052-conditional-policy.md and spec/control-flow-policy.md freeze `if`, `else if`, `else`, left-to-right first-match behavior, nested conditionals, boolean condition typing, the complete-conditional semicolon, and ARC223/ARC348 branch diagnostics. spec/Arc.ebnf already records the same conditional production; compiler/stage0/arc0/parser.py, semantics.py, evaluator.py, formatter.py, and lowering.py agree on the IfStmt path. tests/test_task_52_conditionals.py plus compiler/IR regression tests pass.",
            "This verifies the frozen Arc 0.1 Stage 0 conditional subset through the temporary Python front-end and separate reference evaluator. It does not claim native compilation, permanent Python, evaluator/native equivalence, or self-hosting; the complete Arc 0.1 conformance corpus remains later work.",
        )
    else:
        apply_range(records, 52, 52, "implemented_not_verified", "Parser/evaluator/tests implement blocks, conditionals, switch, loops, functions, calls, and returns for the initial subset.", "The exact Task 52 conditional policy and focused verification are incomplete.")
    if task_53_verified:
        apply_range(
            records,
            53,
            53,
            "verified",
            "docs/task-053-switch-policy.md and spec/control-flow-policy.md freeze `switch`, ordered `option` clauses, a trailing single `default`, exact pattern matching, guards, duplicate-option/default errors, option-after-default ARC262, no implicit fall-through, and ARC230/ARC233/ARC313/ARC314/ARC348 diagnostics. spec/Arc.ebnf records the same production; compiler/stage0/arc0/parser.py, semantics.py, evaluator.py, formatter.py, and lowering.py agree on the SwitchStmt path. tests/test_task_53_switch_policy.py plus compiler/IR regression tests pass.",
            "This verifies the frozen Arc 0.1 Stage 0 switch subset through the temporary Python front-end and separate reference evaluator. It does not claim native compilation, permanent Python, evaluator/native equivalence, or self-hosting; the complete Arc 0.1 conformance corpus remains later work.",
        )
    else:
        apply_range(records, 53, 53, "implemented_not_verified", "Parser/evaluator/tests implement blocks, conditionals, switch, loops, functions, calls, and returns for the initial subset.", "The exact Task 53 switch policy and focused verification are incomplete.")
    if task_54_verified:
        apply_range(
            records,
            54,
            54,
            "verified",
            "docs/task-054-loop-policy.md and spec/control-flow-policy.md freeze counting `repeat` ranges with inclusive endpoints, default/custom steps and ARC405/ARC406 boundary errors, `repeat each` snapshot/immutable bindings, pre-tested `while`, post-tested `do while`, nearest-loop `break`/`continue`, required loop semicolons, and ARC240/ARC244/ARC247/ARC251/ARC316/ARC348 diagnostics. spec/Arc.ebnf records the same loop grammar; compiler/stage0/arc0/parser.py, semantics.py, evaluator.py, formatter.py, and lowering.py agree on the loop paths. tests/test_task_54_loops.py plus compiler/IR regression tests pass, including the signed-boundary terminal guard.",
            "This verifies the frozen Arc 0.1 Stage 0 loop subset through the temporary Python front-end and separate reference evaluator. It does not claim native compilation, permanent Python, evaluator/native equivalence, or self-hosting; the complete Arc 0.1 conformance corpus remains later work.",
        )
    else:
        apply_range(records, 54, 54, "implemented_not_verified", "Parser/evaluator/tests implement blocks, conditionals, switch, loops, functions, calls, and returns for the initial subset.", "The exact Task 54 loop policy and focused verification are incomplete.")
    if task_55_verified:
        apply_range(
            records,
            55,
            55,
            "verified",
            "docs/task-055-function-policy.md and spec/function-policy.md freeze type-first declarations, visibility, `Type name` parameter order, explicit return types, complete `};` declarations, positional named calls, forward signature registration, void/non-void return behavior, and ARC200/ARC208/ARC302/ARC307/ARC308/ARC310/ARC311/ARC312/ARC323/ARC340/ARC341/ARC342 diagnostics. spec/Arc.ebnf and spec/type-system.md record the same function boundary; compiler/stage0/arc0/parser.py, semantics.py, evaluator.py, formatter.py, and lowering.py agree on the FunctionDecl/Call/ReturnStmt paths. tests/test_task_55_functions.py plus compiler/IR regression tests pass.",
            "This verifies the frozen Arc 0.1 Stage 0 function subset through the temporary Python front-end and separate reference evaluator. It does not claim native compilation, permanent Python, evaluator/native equivalence, or self-hosting; overloads, methods, defaults, variadics, and the complete Arc 0.1 conformance corpus remain later work.",
        )
    else:
        apply_range(records, 55, 55, "implemented_not_verified", "Parser/evaluator/tests implement blocks, conditionals, switch, loops, functions, calls, and returns for the initial subset.", "The exact Task 55 function policy and focused verification are incomplete.")
    apply_range(records, 56, 56, "deferred", "docs/task-056-overloading-policy.md and spec/function-policy.md record the exact Task 56 definition and the authorized deferral: Arc 0.1 uses unique function names, duplicate declarations report ARC302, and no deterministic overload-resolution policy is frozen. tests/test_task_56_overloading_policy.py verifies the record, status, duplicate-signature rejection, and the preserved Task 55 call boundary.")
    if task_57_verified:
        apply_range(
            records,
            57,
            57,
            "verified",
            "docs/task-057-recursion-policy.md and spec/runtime-semantics.md freeze direct and mutual recursion, fresh call environments, depth restoration, the default Stage 0 recursion_limit=256, and ARC417 before callee entry at the bounded depth. compiler/stage0/arc0/evaluator.py and pipeline.py implement the documented temporary reference-evaluator boundary; tests/test_task_57_recursion_policy.py passes terminating, mutual, frame-restoration, and bounded-failure cases.",
            "This verifies the temporary Python Stage 0/reference-evaluator recursion guard, not a native machine-stack, ABI, operating-system, permanent-Python, evaluator/native-equivalence, or self-hosting contract.",
        )
    else:
        apply_range(records, 57, 57, "partially_implemented", "Evaluator has recursion and step limits.", "The exact Task 57 recursion policy and focused verification are incomplete.")
    if task_58_verified:
        apply_range(
            records,
            58,
            58,
            "verified",
            "docs/task-058-io-policy.md and spec/runtime-semantics.md freeze the smallest Stage 0 `print(value)` and `input([string prompt])` APIs, newline/prompt behavior, ARC337/ARC338/ARC339 compile-time diagnostics, ARC441 input-provider failures, ARC442 output-sink failures, and the separate reference-evaluator boundary. compiler/stage0/arc0/evaluator.py implements the deterministic runtime errors; compiler/stage0/arc0/semantics.py preserves the checker diagnostics; tests/test_task_58_io_policy.py plus compiler/IR regression tests pass.",
            "This verifies the temporary Python Stage 0/reference-evaluator I/O boundary, not native compilation, permanent Python, evaluator/native equivalence, or Arc self-hosting. Task 59 separately freezes compile-time versus runtime reporting conventions.",
        )
    else:
        apply_range(records, 58, 58, "partially_implemented", "Evaluator has print/input behavior.", "The complete Task 58 I/O API and error surface is not yet verified.")
    if task_59_verified:
        apply_range(
            records,
            59,
            59,
            "verified",
            "docs/task-059-error-reporting-policy.md and spec/runtime-semantics.md freeze source-loading/invocation exit 2, compile-time diagnostic exit 1, runtime failure exit 1, successful `check` exit 0, successful `run` propagation of the `public int main()` result, text/JSON representations, stderr/stdout channels, source spans, and the separate `run_source` structured boundary. compiler/stage0/arc0/cli.py and pipeline.py implement the documented mapping; tests/test_task_59_error_reporting.py, test_cli.py, test_source_loader.py, and test_task_38_main_contract.py pass.",
            "This verifies the temporary Python Stage 0/reference-evaluator reporting boundary, not native compilation, permanent Python, evaluator/native equivalence, or Arc self-hosting. The complete Arc 0.1 diagnostic catalogue and native ABI remain later work.",
        )
    else:
        apply_range(records, 59, 59, "implemented_not_verified", "Stable diagnostics and runtime failures exist for the tested subset.", "The exact Task 59 compile-time/runtime error and exit/reporting policy is not yet verified.")
    if task_60_verified:
        apply_range(
            records,
            60,
            60,
            "verified",
            "docs/task-060-source-module-policy.md and spec/source-module-policy.md freeze Arc 0.1 as one source file and one compilation unit per invocation, reject a second CLI source path with invocation exit 2, and reject unsupported import syntax without implicit module discovery. compiler/stage0/arc0/cli.py, source.py, and pipeline.py provide the existing one-path/one-source boundary; tests/test_task_60_source_module_policy.py plus CLI/source-loader regressions pass.",
            "This verifies the temporary Python Stage 0 one-source boundary and separate reference evaluator only. Multi-file projects, imports, exports, module resolution, manifests, and cross-file linking remain later Phase N work; no native backend, permanent Python, evaluator/native equivalence, or self-hosting claim is made.",
        )
    else:
        apply_range(records, 60, 60, "implemented_not_verified", "The Stage 0 CLI and pipeline accept one source path/unit.", "The exact Task 60 source-module policy and focused verification are incomplete.")
    if task_61_verified:
        apply_range(
            records,
            61,
            61,
            "verified",
            "docs/task-061-grammar.md and spec/Arc.ebnf define the complete frozen Arc 0.1 single-source grammar from CompilationUnit through declarations, statements, control flow, all selected expression precedence levels and operators, types, arrays, literals, interpolation, identifiers, whitespace, and comments. tests/test_task_61_grammar.py plus compiler and IR regressions pass.",
            "This verifies an Arc-owned grammar artifact and its temporary Python Stage 0/parser regression boundary; selected bitwise/shift forms remain policy syntax whose Stage 0 implementation is later work. Modules/imports/exports, advanced declarations, native compilation, permanent Python, evaluator/native equivalence, and self-hosting remain later scope.",
        )
    else:
        apply_range(records, 61, 61, "implemented_not_verified", "spec/Arc.ebnf exists for the initial syntax subset.", "The complete Arc 0.1 grammar and focused verification are incomplete.")
    if task_62_verified:
        apply_range(
            records,
            62,
            62,
            "verified",
            "spec/lexical-rules.md defines the Arc 0.1 source boundary, scanning order, token model and kinds, whitespace/comments, identifiers and keyword inventories, operators and punctuation, numeric/string/character metadata, source spans, valid/invalid examples, and stable diagnostic categories. tests/test_task_62_lexical_rules.py plus Task 33, 35, and 37 lexer-policy regressions pass.",
            "This verifies the Arc-owned lexical specification and temporary Python Stage 0 lexer boundary only. Native compilation, permanent Python removal, evaluator/native equivalence, bitwise/shift execution, byte-perfect native spans, and self-hosting remain later work.",
        )
    else:
        apply_range(records, 62, 62, "implemented_not_verified", "spec/lexical-rules.md and the Stage 0 lexer exist for the tested subset.", "The complete Arc 0.1 token definitions, examples, and focused verification are incomplete.")
    if task_63_verified:
        apply_range(
            records,
            63,
            63,
            "verified",
            "spec/type-system.md defines every Arc 0.1 type and conversion rule, including primitive widths, aliases, char/void membership, byte/unit/null deferrals, arrays, annotations/inference, expression typing, explicit conversion classes, diagnostics, examples, and the temporary Stage 0 boundary. docs/task-063-type-system.md records the requirement matrix; tests/test_task_63_type_system.py plus Task 39, 40, 42, 47, and 48 policy regressions pass.",
            "This verifies the Arc-owned type-system specification and the bounded temporary Python Stage 0/reference-evaluator evidence. Fixed-width runtime/native representation, evaluator/native equivalence, permanent Python removal, native compilation, and Arc self-hosting remain later work.",
        )
    else:
        apply_range(records, 63, 63, "implemented_not_verified", "spec/type-system.md and the Stage 0 type checker exist for the tested subset.", "The complete Arc 0.1 type and conversion specification and focused verification are incomplete.")
    if task_64_verified:
        apply_range(
            records,
            64,
            64,
            "verified",
            "spec/evaluation-order.md and docs/task-064-evaluation-order.md publish the Arc 0.1 precedence/associativity table and exact expression-sequencing contract for operands, unary/binary forms, short-circuiting, arrays, calls/arguments, indexing, members, conversions, declaration initializers, and control-flow expression boundaries. compiler/stage0/arc0/operator_policy.py and parser.py provide source alignment; tests/test_task_64_evaluation_order.py compares the separate reference evaluator with equivalent typed IR and verifies the explicit ** exclusion; Task 44/45 regressions and compiler/IR tests pass.",
            "This verifies the language contract and supported temporary Stage 0/reference-evaluator/typed-IR subset. Selected bitwise/shift execution, fixed-width native behavior, native compilation, permanent Python removal, evaluator/native equivalence, Arc self-hosting, and the complete later conformance corpus remain incomplete.",
        )
    else:
        apply_range(records, 64, 64, "implemented_not_verified", "spec/evaluation-order.md and the existing Task 44/45 extracts cover the current precedence and evaluation-order subset.", "The dedicated Task 64 record, focused behavior comparison, and complete verification gates are incomplete.")
    if task_65_verified:
        apply_range(
            records,
            65,
            65,
            "verified",
            "spec/numeric-semantics.md and docs/task-065-numeric-semantics.md define the complete Arc 0.1 fixed-width signed/unsigned integer inventory, ranges, checked arithmetic and no-implicit-wrapping rule, division/remainder and zero-divisor behavior, IEEE-754 f32/f64 policy, NaN/infinity/signed-zero handling, and explicit conversion boundaries. compiler/stage0/arc0/semantics.py provides the named width registry and aliases; tests/test_task_65_numeric_semantics.py plus Task 39, 47, 48, 63, compiler, and IR regressions pass.",
            "This verifies the normative policy and supported temporary Stage 0/reference-evaluator subset. Width-preserving native arithmetic, native f32/ABI behavior, evaluator/native equivalence, native compilation, permanent Python removal, Arc self-hosting, and future narrow-width runtime diagnostics remain incomplete.",
        )
    else:
        apply_range(records, 65, 65, "implemented_not_verified", "spec/numeric-semantics.md and the existing Task 47/48 numeric extracts exist for the current subset.", "The dedicated Task 65 record, complete fixed-width inventory verification, and full numeric evidence gates are incomplete.")
    if task_66_verified:
        apply_range(
            records,
            66,
            66,
            "verified",
            "spec/runtime-semantics.md and docs/task-066-runtime-semantics.md define the Arc 0.1 startup sequence, top-level initialization, public int main invocation, print/output behavior, EvaluationResult exit status, source/compile/runtime status mapping, structured RuntimeFailure separation, stable runtime codes, output/error channels, and the temporary Stage 0/reference-evaluator boundary. tests/test_task_66_runtime_semantics.py plus Task 38, 57, 58, 59, CLI, compiler, and IR regressions pass.",
            "This verifies the normative observable runtime contract and supported temporary Stage 0/reference-evaluator subset. Native startup ABI, native runtime/output implementation, evaluator/native equivalence, permanent Python removal, native compilation, and Arc self-hosting remain incomplete.",
        )
    else:
        apply_range(records, 66, 66, "implemented_not_verified", "spec/runtime-semantics.md and the Stage 0 runtime boundary exist.", "The dedicated Task 66 record, focused runtime verification, and complete evidence gates are incomplete.")
    if task_67_verified:
        apply_range(
            records,
            67,
            67,
            "verified",
            "fixtures/valid contains 100 unique Arc source fixtures and docs/task-067-valid-fixtures.json maps every production extracted from spec/Arc.ebnf to concrete fixture paths. docs/task-067-valid-fixtures.md records the Stage 0-valid versus grammar-only boundary; tests/test_task_67_valid_fixtures.py verifies the inventory, full grammar-production coverage, successful compilation of 91 Stage 0 fixtures, and lexical validity of the 9 policy-only fixtures. Task 61 grammar and compiler regressions pass.",
            "This verifies source-level Arc 0.1 fixture coverage and the bounded temporary Python Stage 0 subset. Grammar-only bitwise/shift/fixed-width fixtures remain outside current Stage 0 execution; native compilation, permanent Python removal, evaluator/native equivalence, and Arc self-hosting remain incomplete.",
        )
    else:
        apply_range(records, 67, 67, "not_started", "Only three valid examples and five invalid fixtures exist; the required 100+ corpus is outstanding.", "The dedicated Task 67 fixture inventory, manifest, and complete verification are incomplete.")
    if task_68_verified:
        apply_range(
            records,
            68,
            68,
            "verified",
            "fixtures/invalid contains 100 numbered invalid Arc fixtures and docs/task-068-invalid-fixtures.json records exactly one expected diagnostic code, severity, and source range for each. docs/task-068-invalid-fixtures.md defines the negative-front-end boundary; tests/test_task_68_invalid_fixtures.py verifies the exact 100-file inventory and every compiler diagnostic/span, with lexer/parser/compiler regressions passing.",
            "This verifies the required invalid fixture corpus against the current temporary Python Stage 0 diagnostic boundary. It does not claim native compilation, permanent Python removal, evaluator/native equivalence, or Arc self-hosting.",
        )
    else:
        apply_range(records, 68, 68, "implemented_not_verified", "fixtures/invalid contains 100 numbered invalid fixtures; docs/task-068-invalid-fixtures.json records their expected diagnostics; docs/task-068-invalid-fixtures.md and tests/test_task_68_invalid_fixtures.py define and exercise the exact category/source-span gate.", "The complete suite, independent clean clone, Git parity, synchronized records, and final verification cycle are incomplete.")
    if task_69_verified:
        apply_range(
            records,
            69,
            69,
            "verified",
            "docs/task-069-precedence-associativity.json enumerates all 34 selected binary/prefix/postfix forms, all 561 precedence pairs, and all 34 associativity rules. docs/task-069-precedence-associativity.md records the policy/Stage 0 boundary; tests/test_task_69_precedence_associativity.py covers the complete manifest, 105 supported non-assignment parser pairs, 15 assignment pairs, 9 prefix chains, and 4 postfix chains, with Task 44/64 precedence regressions passing.",
            "This verifies source-level precedence and associativity against the temporary Python Stage 0 parser subset and normative policy rows. It does not claim native compilation, permanent Python removal, evaluator/native equivalence, or Arc self-hosting.",
        )
    else:
        apply_range(
            records,
            69,
            69,
            "implemented_not_verified",
            "docs/task-069-precedence-associativity.json enumerates all 34 selected forms, 561 precedence pairs, and 34 associativity rules; tests/test_task_69_precedence_associativity.py covers the manifest and the supported parser matrix.",
            "The focused matrix exists and passes, but the complete repository, clean-clone, synchronized-record, and remote-parity verification cycle is incomplete.",
        )
    if task_70_verified:
        apply_range(
            records,
            70,
            70,
            "verified",
            "fixtures/task70 contains 25 nested conditional, loop, switch, recursion, and scope fixtures, with docs/task-070-nested-fixtures.json recording each expected category, output, and exit code. docs/task-070-nested-fixtures.md records the complete local and public clean-clone gates; tests/test_task_70_nested_fixtures.py compiles, runs, and verifies lowered IR for every fixture.",
            "This verifies the required nested fixture corpus against the temporary Python Stage 0/reference-evaluator/typed-IR subset. It does not claim native compilation, permanent Python removal, evaluator/native equivalence, or Arc self-hosting.",
        )
    else:
        apply_range(
            records,
            70,
            70,
            "implemented_not_verified",
            "fixtures/task70 contains 25 nested conditional, loop, switch, recursion, and scope fixtures; docs/task-070-nested-fixtures.json records expected results; tests/test_task_70_nested_fixtures.py compiles, runs, and lowers every fixture.",
            "The focused fixture gate passes, but the complete repository, clean-clone, synchronized-record, and remote-parity verification cycle is incomplete.",
        )
    if task_71_verified:
        apply_range(
            records,
            71,
            71,
            "verified",
            "docs/task-071-language-decisions.json contains 36 individual LDR records covering the Arc 0.1 disputed/deferred inventory and future-edition deferrals; docs/task-071-language-decisions.md and decisions/0014-task-071-language-decisions.md preserve all required problem/options/rule/rejection/compatibility/security/performance/example/test fields; tests/test_task_71_language_decisions.py verifies the manifest and every record section.",
            "This verifies decision-record coverage through source/specification artifacts and tests bounded by the temporary Python Stage 0 bootstrap and separate reference evaluator. It does not implement deferred features, perform Task 72 grammar ambiguity review, claim native compilation, make Python permanent, merge the reference evaluator with the compiler, or claim Arc self-hosting.",
        )
    else:
        apply_range(
            records,
            71,
            71,
            "implemented_not_verified",
            "docs/task-071-language-decisions.json contains 36 individual LDR records; docs/task-071-language-decisions.md and decisions/0014-task-071-language-decisions.md record the required decision fields; tests/test_task_71_language_decisions.py verifies the manifest and every record section.",
            "The focused decision-ledger gate passes, but the complete repository, clean-clone, synchronized-record, and remote-parity verification cycle is incomplete.",
        )
    if task_72_verified:
        apply_range(
            records,
            72,
            72,
            "verified",
            "scripts/check_grammar_determinism.py analyzes spec/Arc.ebnf; docs/task-072-grammar-determinism.json records 88 productions, 53 syntactic productions, two explicitly resolved FIRST-set overlaps, seven parser decision rows, four lexical boundary rows, and 14 repeated parser cases; docs/task-072-grammar-determinism.md and decisions/0015-task-072-grammar-determinism.md preserve the review; tests/test_task_72_grammar_determinism.py passes the structural and determinism gates.",
            "This verifies the current Arc 0.1 grammar and temporary Python Stage 0 parser boundary. It does not claim native compilation, permanent Python, evaluator/native equivalence, or Arc self-hosting; Task 73 edition freeze remains separate.",
        )
    else:
        apply_range(
            records,
            72,
            72,
            "partially_implemented",
            "scripts/check_grammar_determinism.py analyzes spec/Arc.ebnf; docs/task-072-grammar-determinism.json, docs/task-072-grammar-determinism.md, and decisions/0015-task-072-grammar-determinism.md preserve the 88-production review; tests/test_task_72_grammar_determinism.py passes the focused structural and determinism checks.",
            "The focused grammar review gate passes, but the complete repository, clean-clone, synchronized-record, and remote-parity verification cycle is incomplete. The current implementation remains bounded by the temporary Python Stage 0 parser; it does not claim native compilation, permanent Python, evaluator/native equivalence, or Arc self-hosting.",
        )
    if task_73_verified:
        apply_range(
            records,
            73,
            73,
            "verified",
            "spec/arc-0.1-edition.json freezes the Arc 0.1 edition identity, canonical hashes for 16 authoritative grammar/policy sources, the deferred syntax inventory, and the required review steps; docs/task-073-edition-freeze.md and decisions/0016-task-073-arc-0-1-edition-freeze.md record the exact freeze; scripts/check_edition_freeze.py rejects changed frozen sources with ARC_EDITION_UNREVIEWED; tests/test_task_73_edition_freeze.py verifies the clean gate and mutation rejection; and the CI workflow invokes the gate.",
            "This verifies the edition-freeze and rejection policy while the first complete Arc 0.1 conformance suite remains explicitly not_yet_passed. It does not claim full Arc 1.6 conformance, native compilation, permanent Python, evaluator/native equivalence, or Arc self-hosting; Task 74 remains separate.",
        )
    else:
        apply_range(
            records,
            73,
            73,
            "partially_implemented",
            "spec/arc-0.1-edition.json, docs/task-073-edition-freeze.md, decisions/0016-task-073-arc-0-1-edition-freeze.md, scripts/check_edition_freeze.py, the CI gate, and tests/test_task_73_edition_freeze.py implement the edition-freeze boundary and focused rejection checks.",
            "The focused edition-freeze gate passes, but the complete repository, clean-clone, synchronized-record, and remote-parity verification cycle is incomplete. The first complete Arc 0.1 conformance suite remains not_yet_passed; no native, permanent-Python, evaluator/native-equivalence, or self-hosting claim is made.",
        )

    if task_74_verified:
        apply_range(
            records,
            74,
            74,
            "verified",
            "docs/task-074-bootstrap-choice.md and decisions/0017-task-074-bootstrap-choice.md finalize the temporary Python 3.13.17 implementation-language seed compiler choice, evaluate and reject a deliberately larger assembly seed compiler, preserve the no-transpilation boundary, and link the prior bootstrap decisions; tests/test_task_74_bootstrap_choice.py verifies the exact definition, alternatives, dependency register, evaluator separation, and self-hosting boundary.",
            "The choice is verified as a temporary bootstrap decision. It does not claim native output, a permanent Python compiler, evaluator/native equivalence, or Arc self-hosting; the documented Arc-written replacement and bootstrap exit criteria remain later work.",
        )
    else:
        apply_range(
            records,
            74,
            74,
            "implemented_not_verified",
            "docs/task-074-bootstrap-choice.md and decisions/0017-task-074-bootstrap-choice.md document the temporary Python 3.13.17 implementation-language seed compiler choice, evaluate and reject a deliberately larger assembly seed compiler, preserve the no-transpilation boundary, and link the prior bootstrap decisions; tests/test_task_74_bootstrap_choice.py provides the focused gate.",
            "The focused bootstrap-choice gate passes, but the complete repository, clean-clone, synchronized-record, and remote-parity verification cycle is incomplete. No native, permanent-Python, evaluator/native-equivalence, or Arc self-hosting claim is made.",
        )
    if task_75_verified:
        apply_range(
            records,
            75,
            75,
            "verified",
            "docs/task-075-stage0-toolchain.md and decisions/0018-task-075-stage0-toolchain.md pin Python 3.13.17, its exact executable path, standard-library-only policy, official winget package/version/install procedure, installer SHA-256, deterministic Stage 0 build commands, and expected native-unavailable boundary; docs/toolchain-lock.json, docs/build-stage0.md, tests/test_task_75_toolchain_pin.py, and the focused gate verify the record.",
            "This verifies the temporary Stage 0 toolchain pin and procedure only. It does not claim native output, a permanent Python compiler, evaluator/native equivalence, or Arc self-hosting; the documented Arc-written replacement and native bootstrap exit criteria remain later work.",
        )
    else:
        apply_range(
            records,
            75,
            75,
            "implemented_not_verified",
            "docs/task-075-stage0-toolchain.md and decisions/0018-task-075-stage0-toolchain.md record the Python 3.13.17 pin, official winget metadata, exact installation/build procedure, and temporary Stage 0 boundaries; tests/test_task_75_toolchain_pin.py provides the focused gate.",
            "The focused Task 75 gate may pass, but the complete repository, clean-clone, synchronized-record, and remote-parity verification cycle is incomplete. No native, permanent-Python, evaluator/native-equivalence, or Arc self-hosting claim is made.",
        )
    if task_76_verified:
        apply_range(
            records,
            76,
            76,
            "verified",
            "docs/task-076-stage0-arc-boundary.md and decisions/0019-task-076-stage0-arc-boundary.md define the allowed Stage 0 compiler-hosting role and prohibit transpiling Arc source into another high-level language. Existing bootstrap policy/selection decisions and docs/bootstrap-dependency-register.json provide the dependency and replacement boundaries; tests/test_task_76_stage0_arc_boundary.py verifies the exact definition, manifest boundary, evaluator separation, and self-hosting/native limitations.",
            "This verifies the Stage 0/Arc boundary only. It does not claim native output, a permanent Python compiler, evaluator/native equivalence, or Arc self-hosting; the Arc-written replacement and native bootstrap exit criteria remain later work.",
        )
    else:
        apply_range(
            records,
            76,
            76,
            "implemented_not_verified",
            "docs/task-076-stage0-arc-boundary.md and decisions/0019-task-076-stage0-arc-boundary.md define the allowed Stage 0 compiler-hosting role and prohibit transpiling Arc source into another high-level language; tests/test_task_76_stage0_arc_boundary.py provides the focused gate.",
            "The focused Task 76 gate may pass, but the complete repository, clean-clone, synchronized-record, and remote-parity verification cycle is incomplete. No native, permanent-Python, evaluator/native-equivalence, or Arc self-hosting claim is made.",
        )
    if task_77_verified:
        apply_range(
            records,
            77,
            77,
            "verified",
            "docs/task-077-stage0-project.md and decisions/0020-task-077-stage0-project.md document the existing compiler/stage0/arc0 bootstrap project and scripts/build_stage0.py deterministic manifest entry point. The project package, README, source inventory, bootstrap manifest, and explicit --check behavior are verified by tests/test_task_77_stage0_project.py and tests/test_build_stage0.py.",
            "This verifies the temporary Stage 0 project and build-script boundary only. It does not claim native output, a permanent Python compiler, evaluator/native equivalence, or Arc self-hosting; later native build and Arc-written replacement criteria remain incomplete.",
        )
    else:
        apply_range(
            records,
            77,
            77,
            "implemented_not_verified",
            "docs/task-077-stage0-project.md and decisions/0020-task-077-stage0-project.md document the existing compiler/stage0/arc0 bootstrap project and scripts/build_stage0.py deterministic manifest entry point; tests/test_task_77_stage0_project.py provides the focused gate.",
            "The focused Task 77 gate may pass, but the complete repository, clean-clone, synchronized-record, and remote-parity verification cycle is incomplete. No native, permanent-Python, evaluator/native-equivalence, or Arc self-hosting claim is made.",
        )
    if task_78_verified:
        apply_range(
            records,
            78,
            78,
            "verified",
            "docs/task-078-cli-arguments.md and decisions/0021-task-078-cli-arguments.md define the public Stage 0 command-line contract. compiler/stage0/arc0/cli.py explicitly parses check, tokens, ast, build, run, and version, requires source paths for source commands, supports --json before or after the command, preserves ir/fmt, and is covered by tests/test_task_78_cli_arguments.py plus tests/test_cli.py.",
            "This verifies argument parsing and safe Stage 0 command behavior only. build remains native-unavailable, run remains the separate reference evaluator, Python remains temporary, and Arc self-hosting is not claimed.",
        )
    else:
        apply_range(
            records,
            78,
            78,
            "implemented_not_verified",
            "docs/task-078-cli-arguments.md and decisions/0021-task-078-cli-arguments.md define the public Stage 0 command-line contract. compiler/stage0/arc0/cli.py explicitly parses check, tokens, ast, build, run, and version, requires source paths for source commands, supports --json before or after the command, preserves ir/fmt, and tests/test_task_78_cli_arguments.py provides the focused gate.",
            "The focused Task 78 gate may pass, but the complete repository, clean-clone, synchronized-record, and remote-parity verification cycle is incomplete. build remains native-unavailable; run remains the separate reference evaluator; and no permanent-Python, native, evaluator/native-equivalence, or Arc self-hosting claim is made.",
        )
    if task_79_verified:
        apply_range(
            records,
            79,
            79,
            "verified",
            "docs/task-079-source-file-loading.md and decisions/0022-task-079-source-file-loading.md define the exact source-loading contract. compiler/stage0/arc0/source.py reads bytes, validates strict UTF-8, preserves source identity, and reports clear ARC002/ARC003/ARC004 errors; compiler/stage0/arc0/cli.py surfaces those errors without tracebacks; tests/test_task_79_source_file_loading.py provides the dedicated acceptance gate.",
            "This verifies the source-file-loading boundary only. Task 32 newline policy and the historical Task 791 loader slice remain separately recorded; Python remains temporary, native output is not claimed, the reference evaluator remains separate, and Arc self-hosting remains incomplete.",
        )
    else:
        apply_range(
            records,
            79,
            79,
            "implemented_not_verified",
            "compiler/stage0/arc0/source.py and the existing source-loader tests implement strict UTF-8 loading and stable file-read errors; docs/task-079-source-file-loading.md, decisions/0022-task-079-source-file-loading.md, and tests/test_task_79_source_file_loading.py provide the dedicated Task 79 record, ADR, and acceptance gate.",
            "Task 79's dedicated record and focused acceptance verification are incomplete; the earlier Task 791 slice must not be treated as sequential proof.",
        )
    if task_80_verified:
        apply_range(
            records,
            80,
            80,
            "verified",
            "docs/task-080-source-mapping.md and decisions/0023-task-080-source-mapping.md define source identity and mapping. compiler/stage0/arc0/source.py provides line_starts, byte_line_starts, UTF-8 character/byte boundary conversion, line_column_at, and SourceSpan byte endpoints while retaining character-index slicing; tests/test_task_80_source_mapping.py provides the dedicated acceptance gate.",
            "This verifies source mapping for the Stage 0 front end only. Later Part XL Task 792 remains separately classified; Python remains temporary, native output is not claimed, the reference evaluator remains separate, and Arc self-hosting remains incomplete.",
        )
    else:
        apply_range(
            records,
            80,
            80,
            "implemented_not_verified",
            "compiler/stage0/arc0/source.py now has explicit source identity, line/column lookup, UTF-8 byte-boundary maps, and SourceSpan byte endpoints; docs/task-080-source-mapping.md, decisions/0023-task-080-source-mapping.md, and tests/test_task_80_source_mapping.py provide the dedicated record, ADR, and acceptance gate.",
            "Task 80's complete repository, clean-clone, synchronized-record, and remote-parity verification cycle is incomplete; later Task 792 evidence is not being used as a sequence skip.",
        )
    if task_81_verified:
        apply_range(
            records,
            81,
            81,
            "verified",
            "docs/task-081-diagnostics.md and decisions/0024-task-081-diagnostics.md define the diagnostic contract. compiler/stage0/arc0/diagnostics.py provides explicit DiagnosticCategory and DiagnosticSeverity enums, ARCnnn code validation/range classification, and deterministic text/JSON formatting; tests/test_task_81_diagnostics.py provides the dedicated acceptance gate.",
            "This verifies the Stage 0 diagnostic contract only. Task 82 compiler-result/error handling remains separately classified; Python remains temporary, native output is not claimed, the reference evaluator remains separate, and Arc self-hosting remains incomplete.",
        )
    else:
        apply_range(
            records,
            81,
            81,
            "implemented_not_verified",
            "compiler/stage0/arc0/diagnostics.py has the existing diagnostic seam and the Task 81 implementation now adds explicit category/severity/code metadata and stable formatting; docs/task-081-diagnostics.md, decisions/0024-task-081-diagnostics.md, and tests/test_task_81_diagnostics.py provide the dedicated record, ADR, and acceptance gate.",
            "Task 81's complete repository, clean-clone, synchronized-record, and remote-parity verification cycle is incomplete; Task 82 is not being started out of sequence.",
        )
    if task_82_verified:
        apply_range(
            records,
            82,
            82,
            "verified",
            "docs/task-082-compiler-results.md and decisions/0025-task-082-compiler-results.md define the result/error contract. compiler/stage0/arc0/pipeline.py provides CompilerResult and CompileResult values; compiler/stage0/arc0/diagnostics.py provides CompilerError; tests/test_task_82_compiler_results.py verifies structured failures, success values, controlled library behavior, and CLI status mapping.",
            "This verifies the Stage 0 compiler result/error boundary only. Task 83 configuration remains separate; Python remains temporary, native output is not claimed, the reference evaluator remains separate, and Arc self-hosting remains incomplete.",
        )
    else:
        apply_range(
            records,
            82,
            82,
            "implemented_not_verified",
            "compiler/stage0/arc0/pipeline.py now provides CompilerResult/CompileResult values and compiler/stage0/arc0/diagnostics.py provides CompilerError; docs/task-082-compiler-results.md, decisions/0025-task-082-compiler-results.md, and tests/test_task_82_compiler_results.py provide the dedicated record, ADR, and acceptance gate.",
            "Task 82's complete repository, clean-clone, synchronized-record, and remote-parity verification cycle is incomplete; Task 83 is not being started out of sequence.",
        )
    if task_83_verified:
        apply_range(
            records,
            83,
            83,
            "verified",
            "docs/task-083-compiler-config.md and decisions/0026-task-083-compiler-config.md define the configuration contract. compiler/stage0/arc0/config.py provides immutable CompilerConfig values for edition, target, optimization mode, output path, and diagnostics format; compiler/stage0/arc0/cli.py accepts the shared options before or after commands; tests/test_task_83_compiler_config.py verifies defaults, normalization, validation, and report integration.",
            "This verifies the Stage 0 configuration boundary only. Task 84 build-log/diagnostic integration remains separate; Python remains temporary, native output is not claimed, the reference evaluator remains separate, and Arc self-hosting remains incomplete.",
        )
    else:
        apply_range(
            records,
            83,
            83,
            "implemented_not_verified",
            "compiler/stage0/arc0/config.py now provides immutable CompilerConfig values and compiler/stage0/arc0/cli.py accepts the shared configuration options; docs/task-083-compiler-config.md, decisions/0026-task-083-compiler-config.md, and tests/test_task_83_compiler_config.py provide the dedicated record, ADR, and acceptance gate.",
            "Task 83's complete repository, clean-clone, synchronized-record, and remote-parity verification cycle is incomplete; Task 84 is not being started out of sequence.",
        )
    if task_84_verified:
        apply_range(
            records,
            84,
            84,
            "verified",
            "docs/task-084-build-logs.md and decisions/0027-task-084-build-logs.md define the deterministic build-log and editor-diagnostic contracts. compiler/stage0/arc0/buildlog.py provides timestamp-free ordered BuildEvent/BuildLog values; compiler/stage0/arc0/diagnostics.py provides the arc-editor-diagnostics-v1 envelope; compiler/stage0/arc0/cli.py emits structured build output for explicit --diagnostics-format json while preserving legacy --json; and tests/test_task_84_build_logs.py verifies deterministic serialization, configuration reporting, editor output, CLI behavior, and compatibility.",
            "This verifies the temporary Python Stage 0 reporting boundary only. The native backend remains unavailable, the reference evaluator remains separate, Python remains temporary, and Arc self-hosting remains incomplete.",
        )
    else:
        apply_range(
            records,
            84,
            84,
            "implemented_not_verified",
            "compiler/stage0/arc0/buildlog.py, compiler/stage0/arc0/diagnostics.py, compiler/stage0/arc0/cli.py, docs/task-084-build-logs.md, decisions/0027-task-084-build-logs.md, and tests/test_task_84_build_logs.py provide the deterministic build-log and editor-diagnostic implementation boundary.",
            "This is the Stage 0 reporting boundary; the complete Task 84 focused, repository, clean-clone, synchronized-record, and remote-parity verification cycle is incomplete.",
        )
    if task_85_verified:
        apply_range(
            records,
            85,
            85,
            "verified",
            "docs/task-085-frontend-tests.md and decisions/0028-task-085-frontend-tests.md define the required public-seam coverage. tests/test_task_85_frontend_tests.py passes 6/6 and exercises command-line parsing, UTF-8 file loading/errors, character/byte source mapping, and stable text-independent diagnostic formatting; the earlier Task 78–81 focused suites remain covered separately.",
            "This verifies the Stage 0 front-end test boundary only. It does not claim native compilation, a permanent Python implementation, evaluator/compiler equivalence, or Arc self-hosting.",
        )
    else:
        apply_range(
            records,
            85,
            85,
            "implemented_not_verified",
            "docs/task-085-frontend-tests.md, decisions/0028-task-085-frontend-tests.md, and tests/test_task_85_frontend_tests.py provide a dedicated cross-seam unit-test implementation for CLI parsing, file loading, source mapping, and diagnostic formatting.",
            "This is the Stage 0 front-end test boundary; the complete Task 85 focused, repository, clean-clone, synchronized-record, and remote-parity verification cycle is incomplete.",
        )
    if task_86_verified:
        apply_range(
            records,
            86,
            86,
            "verified",
            "docs/task-086-clean-checkout-build.md and decisions/0029-task-086-clean-checkout-build.md define the clean-checkout build requirement. scripts/check_clean_checkout_stage0.py performs a real Git clone, validates a repeated arc-stage0-build-manifest-v1 result, runs the declared python -m compiler.stage0.arc0 entry point, checks a valid Arc example, and requires clean status before and after; tests/test_task_86_clean_checkout.py passes the focused acceptance gate.",
            "This verifies the temporary Python Stage 0 entry-point/build boundary only. It does not claim native output, a permanent Python compiler, reference-evaluator/native equivalence, or Arc self-hosting.",
        )
    else:
        apply_range(
            records,
            86,
            86,
            "implemented_not_verified",
            "scripts/check_clean_checkout_stage0.py, tests/test_task_86_clean_checkout.py, docs/task-086-clean-checkout-build.md, and decisions/0029-task-086-clean-checkout-build.md implement the dedicated clean-checkout Stage 0 build-test boundary.",
            "The focused acceptance gate exists at the temporary Stage 0 clean-checkout boundary, but the complete Task 86 suite, synchronized records, commit, push, and public remote-clone evidence are incomplete.",
        )

    if task_87_verified:
        apply_range(
            records,
            87,
            87,
            "verified",
            "docs/task-087-token-enum.md and decisions/0030-task-087-token-enum.md define the exact Task 87 contract. compiler/stage0/arc0/tokens.py provides the string-compatible TokenKind enum, explicit grammar spellings, keyword/type/operator/punctuation inventories, spelling lookup, and legacy-kind normalization; tests/test_task_87_token_enum.py passes 5/5.",
            "This verifies the token-vocabulary boundary only. It does not claim that every later lexical feature is already scanned, native output exists, Python is permanent, the reference evaluator is a compiler, or Arc is self-hosting.",
        )
    else:
        apply_range(
            records,
            87,
            87,
            "implemented_not_verified",
            "compiler/stage0/arc0/tokens.py and tests/test_task_87_token_enum.py provide the Task 87 token-enum implementation and focused contract.",
            "The complete Task 87 focused, generated-audit, synchronized-record, commit, push, and public remote-parity verification cycle is incomplete.",
        )
    if task_88_verified:
        apply_range(
            records,
            88,
            88,
            "verified",
            "docs/task-088-whitespace-newlines.md and decisions/0031-task-088-whitespace-newlines.md define the exact Task 88 contract. compiler/stage0/arc0/lexer.py explicitly scans contiguous space/tab/LF runs through the cursor advance boundary; compiler/stage0/arc0/source.py preserves the authoritative LF/CRLF normalization and bare-CR rejection; tests/test_task_88_whitespace_newlines.py passes 4/4.",
            "This verifies whitespace/newline scanning and source-position preservation only. It does not claim comment, identifier, literal, native-output, permanent-Python, evaluator/compiler, or self-hosting completion.",
        )
    else:
        apply_range(
            records,
            88,
            88,
            "implemented_not_verified",
            "compiler/stage0/arc0/lexer.py, docs/task-088-whitespace-newlines.md, decisions/0031-task-088-whitespace-newlines.md, and tests/test_task_88_whitespace_newlines.py provide the Task 88 whitespace/newline implementation and focused contract.",
            "The complete Task 88 focused, generated-audit, synchronized-record, commit, push, and public remote-parity verification cycle is incomplete.",
        )
    if task_89_verified:
        apply_range(
            records,
            89,
            89,
            "verified",
            "docs/task-089-comments.md and decisions/0032-task-089-comments.md define the exact Task 89 contract. compiler/stage0/arc0/lexer.py implements ordinary // comments through LF/EOF and non-nesting /* ... */ comments through the first */; unterminated blocks report ARC101 at the opening delimiter; tests/test_task_89_comments.py passes 5/5.",
            "This verifies single-line and block-comment scanning plus unterminated-comment diagnostics only. It does not claim documentation generation, later lexical categories, native output, permanent Python, evaluator/compiler equivalence, or Arc self-hosting.",
        )
    else:
        apply_range(
            records,
            89,
            89,
            "implemented_not_verified",
            "compiler/stage0/arc0/lexer.py, spec/comment-policy.md, docs/task-089-comments.md, decisions/0032-task-089-comments.md, and tests/test_task_89_comments.py provide the Task 89 comment-scanning implementation and focused contract.",
            "The complete Task 89 comment-scanning focused, generated-audit, synchronized-record, commit, push, and public remote-parity verification cycle is incomplete.",
        )
    if task_90_verified:
        apply_range(
            records,
            90,
            90,
            "verified",
            "docs/task-090-identifiers-keywords.md and decisions/0033-task-090-identifiers-keywords.md define the exact Task 90 contract. compiler/stage0/arc0/lexer.py implements ASCII identifier scanning and exact case-sensitive KEYWORD/IDENT classification from the centralized inventories; tests/test_task_90_identifiers_keywords.py passes 5/5.",
            "This verifies identifier and case-sensitive keyword recognition only. It does not claim numeric, string, operator, parser, native-output, permanent-Python, evaluator/compiler, or self-hosting completion.",
        )
    else:
        apply_range(
            records,
            90,
            90,
            "implemented_not_verified",
            "compiler/stage0/arc0/lexer.py, spec/identifier-policy.md, docs/task-090-identifiers-keywords.md, decisions/0033-task-090-identifiers-keywords.md, and tests/test_task_90_identifiers_keywords.py provide the Task 90 identifier/keyword implementation and focused contract.",
            "The complete Task 90 identifier/keyword focused, generated-audit, synchronized-record, commit, push, and public remote-parity verification cycle is incomplete.",
        )
    if task_91_verified:
        apply_range(
            records,
            91,
            91,
            "verified",
            "docs/task-091-numeric-literals.md and decisions/0034-task-091-numeric-literals.md define the exact Task 91 contract. compiler/stage0/arc0/lexer.py implements decimal, binary, octal, hexadecimal, decimal floating-point, exponent, separator, and frozen suffix scanning with value/base/suffix metadata and complete-candidate ARC109/ARC110 validation; tests/test_task_91_numeric_literals.py passes 6/6 and tests/test_task_37_numeric_policy.py preserves the earlier numeric policy regression boundary.",
            "This verifies numeric literal scanning and metadata only. It does not claim string, operator, parser, native-output, permanent-Python, evaluator/compiler, or self-hosting completion.",
        )
    else:
        apply_range(
            records,
            91,
            91,
            "implemented_not_verified",
            "compiler/stage0/arc0/lexer.py, spec/numeric-literal-policy.md, docs/task-091-numeric-literals.md, decisions/0034-task-091-numeric-literals.md, and tests/test_task_91_numeric_literals.py provide the Task 91 numeric-literal implementation and focused contract.",
            "The complete Task 91 numeric-literal focused, generated-audit, synchronized-record, commit, push, and public remote-parity verification cycle is incomplete.",
        )
    if task_92_verified:
        apply_range(
            records,
            92,
            92,
            "verified",
            "docs/task-092-string-literals.md and decisions/0035-task-092-string-literals.md define the exact Task 92 contract. compiler/stage0/arc0/lexer.py implements normal/raw string scanning, the frozen simple and Unicode scalar escapes, stable ARC102/ARC103/ARC104/ARC105 diagnostics, and value/lexeme/interpolation preservation; tests/test_task_92_string_literals.py passes 6/6 and tests/test_task_36_string_policy.py preserves the earlier string-policy regression boundary.",
            "This verifies string literal and escape scanning plus invalid/unterminated diagnostics only. It does not claim punctuation, operators, parser, native-output, permanent-Python, evaluator/compiler, or self-hosting completion.",
        )
    else:
        apply_range(
            records,
            92,
            92,
            "implemented_not_verified",
            "compiler/stage0/arc0/lexer.py, spec/string-policy.md, docs/task-092-string-literals.md, decisions/0035-task-092-string-literals.md, and tests/test_task_92_string_literals.py provide the Task 92 string-literal implementation and focused contract.",
            "The complete Task 92 string-literal focused, generated-audit, synchronized-record, commit, push, and public remote-parity verification cycle is incomplete.",
        )
    if task_93_verified:
        apply_range(
            records,
            93,
            93,
            "verified",
            "docs/task-093-punctuation.md and decisions/0036-task-093-punctuation.md define the exact Task 93 contract. compiler/stage0/arc0/lexer.py emits every frozen punctuation/grouping spelling as its exact kind and lexeme while preserving source positions and keeping literal/comment seams separate; tests/test_task_93_punctuation.py passes 5/5 and tests/test_task_87_token_enum.py preserves the token-inventory boundary.",
            "This verifies punctuation and grouping scanning only. It does not claim operator, parser, native-output, permanent-Python, evaluator/compiler, or self-hosting completion.",
        )
    else:
        apply_range(
            records,
            93,
            93,
            "implemented_not_verified",
            "compiler/stage0/arc0/lexer.py, spec/lexical-rules.md, docs/task-093-punctuation.md, decisions/0036-task-093-punctuation.md, and tests/test_task_93_punctuation.py provide the Task 93 punctuation implementation and focused contract.",
            "The complete Task 93 punctuation focused, generated-audit, synchronized-record, commit, push, and public remote-parity verification cycle is incomplete.",
        )
    if task_94_verified:
        apply_range(
            records,
            94,
            94,
            "verified",
            "docs/task-094-operator-tokens.md and decisions/0037-task-094-operator-tokens.md define the exact Task 94 contract. compiler/stage0/arc0/lexer.py emits every selected Arc 0.1 arithmetic, comparison, equality, logical, bitwise, shift, assignment, and compound-assignment spelling as one exact token; `and` and `or` remain case-sensitive keyword aliases; tests/test_task_94_operator_tokens.py passes 5/5.",
            "This verifies selected operator tokenization only. It does not claim complete operator typing, evaluation, precedence, parser, native-output, permanent-Python, evaluator/compiler, or self-hosting completion.",
        )
    else:
        apply_range(
            records,
            94,
            94,
            "implemented_not_verified",
            "compiler/stage0/arc0/lexer.py, compiler/stage0/arc0/operator_policy.py, spec/operator-policy.md, spec/lexical-rules.md, docs/task-094-operator-tokens.md, decisions/0037-task-094-operator-tokens.md, and tests/test_task_94_operator_tokens.py provide the selected Arc 0.1 operator-token implementation and focused contract.",
            "The complete Task 94 operator-token focused, generated-audit, synchronized-record, commit, push, and public remote-parity verification cycle is incomplete.",
        )
    if task_95_verified:
        apply_range(
            records,
            95,
            95,
            "verified",
            "docs/task-095-token-spans.md and decisions/0038-task-095-token-spans.md define the exact Task 95 contract. compiler/stage0/arc0/source.py, compiler/stage0/arc0/tokens.py, and compiler/stage0/arc0/lexer.py attach character, line/column, UTF-8 byte, source-identity, and lexeme spans to every emitted token including exact zero-width EOF; tests/test_task_95_token_spans.py passes 5/5. Verified-state revision db7fc7d789f6672bc3e87102b9f188ea5f982ab9 independently reproduces with 136/136 checks, a clean clone/tree, 462 tests with two expected skips, and documentation links checked=197 local_links=53 errors=0.",
            "This verifies token spans and source mapping only. It does not claim token-stream golden snapshots, full lexical corpus/fuzzing, parser, native-output, permanent-Python, evaluator/compiler, or self-hosting completion.",
        )
    else:
        apply_range(
            records,
            95,
            95,
            "implemented_not_verified",
            "compiler/stage0/arc0/source.py, compiler/stage0/arc0/tokens.py, compiler/stage0/arc0/lexer.py, docs/task-095-token-spans.md, decisions/0038-task-095-token-spans.md, and tests/test_task_95_token_spans.py provide the Task 95 token-span implementation and focused contract.",
            "The complete Task 95 byte-precise source-mapping focused, generated-audit, synchronized-record, commit, push, and public remote-parity verification cycle is incomplete.",
        )
    if task_96_verified:
        apply_range(
            records,
            96,
            96,
            "verified",
            "docs/task-096-token-stream-snapshots.md and decisions/0039-task-096-token-stream-snapshots.md define the exact Task 96 contract. compiler/stage0/arc0/snapshots.py emits canonical arc-token-stream-v1 JSON containing source identity, token metadata, character/UTF-8 spans, and line/column positions; tests/test_task_96_token_snapshots.py compares every checked-in fixture with its golden snapshot and passes 3/3. Implementation commit e4eb397f80e85ca432ed44784131a4f7207dcba8, verified-state commit a0d4a953822d8d5bba24d04222dc806def436441, and final evidence commit b1d592a0cce9112989752c70ccfd86e6b293c880 are pushed; the final public Dev-Akie/Arc remote-clone gate independently reproduces 137/137 checks, a clean clone/tree, 465 remote tests with two expected skips, and zero failures.",
            "This verifies deterministic lexer token-stream snapshots only. It does not claim the complete lexical corpus, fuzzing, tokens CLI, parser/IR snapshots, native-output, permanent-Python, evaluator/compiler, or self-hosting completion.",
        )
    else:
        apply_range(
            records,
            96,
            96,
            "implemented_not_verified",
            "compiler/stage0/arc0/snapshots.py, tests/golden/token_streams/, docs/task-096-token-stream-snapshots.md, decisions/0039-task-096-token-stream-snapshots.md, and tests/test_task_96_token_snapshots.py provide the deterministic token-stream snapshot implementation and focused contract.",
            "The complete Task 96 token-snapshot focused, generated-audit, synchronized-record, commit, push, and public remote-parity verification cycle is incomplete.",
        )
    if task_97_verified:
        apply_range(
            records,
            97,
            97,
            "verified",
            "docs/task-097-lexical-positive-tests.md, docs/task-097-lexical-positive-tests.json, decisions/0040-task-097-lexical-positive-tests.md, tests/golden/lexical_positive/, and tests/test_task_97_lexical_positive.py define the exact positive lexical corpus. The focused suite passes 9/9; the lexical/compiler compatibility slice passes 80/80; the contributor-gated suite passes 474 tests with one expected skip; the roadmap audit passes 4/4; board checks pass 14/14; documentation links pass checked=201 local_links=53 errors=0; implementation commit 06fb1bcacf07f84e62f268c696f22715529ecae4 and verified-state commit 1b8ddc5e2293c4fecbaf0f90592646b4e00b376c are pushed. The final independent public remote-clone gate reports all_checks_passed=true, check_count=138, clean clone/tree, and 474 remote tests in 58.665s with two expected skips.",
            "This verifies positive lexical lexer/source-boundary coverage only. It does not claim Task 98 negative tests, Task 99 fuzzing, Task 100 tokens CLI, Task 101 full corpus determinism, parser, native-output, permanent-Python, evaluator/compiler, or self-hosting completion.",
        )
    else:
        apply_range(
            records,
            97,
            97,
            "implemented_not_verified",
            "docs/task-097-lexical-positive-tests.md, docs/task-097-lexical-positive-tests.json, decisions/0040-task-097-lexical-positive-tests.md, tests/golden/lexical_positive/, and tests/test_task_97_lexical_positive.py provide the positive lexical corpus and focused contract.",
            "The complete Task 97 positive lexical-corpus focused, generated-audit, synchronized-record, commit, push, and public remote-parity verification cycle is incomplete.",
        )
    if task_98_verified:
        apply_range(
            records,
            98,
            98,
            "verified",
            "docs/task-098-lexical-negative-tests.md, docs/task-098-lexical-negative-tests.json, decisions/0041-task-098-lexical-negative-tests.md, tests/golden/lexical_negative/, and tests/test_task_98_lexical_negative.py define the four-category negative lexical corpus. The focused suite passes 5/5; the lexical/compiler compatibility slice passes 85/85; the contributor-gated suite passes 479 tests with one expected skip; roadmap/board checks pass 14/14; documentation links pass checked=203 local_links=53 errors=0; implementation commit bea050c07c9e8e11745f7f73c5e0a3ab28870474 and verified-state commit 4f6730c7a1a0ce27aeb377f0b1bc27924a1680ca are pushed. The final independent public remote-clone gate reports all_checks_passed=true, check_count=139, clean clone/tree, and 479 remote tests in 60.478s with two expected skips.",
            "This verifies negative lexical coverage only. It does not claim Task 99 fuzzing, Task 100 tokens CLI, Task 101 full corpus determinism, parser, native-output, permanent-Python, evaluator/compiler, or self-hosting completion.",
        )
    else:
        apply_range(
            records,
            98,
            98,
            "implemented_not_verified",
            "docs/task-098-lexical-negative-tests.md, docs/task-098-lexical-negative-tests.json, decisions/0041-task-098-lexical-negative-tests.md, tests/golden/lexical_negative/, and tests/test_task_98_lexical_negative.py provide the four-category negative lexical corpus and focused contract. The focused suite passes 5/5; the lexical/compiler compatibility slice passes 85/85; the contributor-gated complete suite passes 479 tests with one expected skip; roadmap/board checks pass 14/14; documentation links pass checked=203 local_links=53 errors=0; toolchain, compileall, and diff gates pass with native status honestly blocked.",
            "The complete Task 98 negative lexical focused, generated-audit, synchronized-record, commit, push, and public remote-parity verification cycle is incomplete.",
        )
    if task_99_verified:
        apply_range(
            records,
            99,
            99,
            "verified",
            "docs/task-099-lexer-fuzz.md, docs/task-099-lexer-fuzz.json, decisions/0042-task-099-lexer-fuzz.md, tests/fuzz/lexer_fuzz.py, tests/fuzz/__init__.py, and tests/test_task_99_lexer_fuzz.py define a bounded deterministic campaign for arbitrary bytes and Unicode scalar input at the public SourceFile-Lexer-DiagnosticBag seam. The focused contract passes 4/4 over 128 byte and 128 Unicode cases with zero failures; the complete local suite passes 483 tests in 512.215s; documentation links pass checked=205 local_links=53 errors=0; and toolchain, compileall, and diff gates pass with native status honestly blocked. Implementation commit 91af14637c9622e114bcdac05c78c4f7d7b93a0d, local-evidence commit 087cb1224dd0fefb254b6d938015cb7a59648893, and verified-state commit b41347870b4bb096dc2cd52c0f490436b80f6d85 are pushed. The independent public remote-clone gate at the verified state reports all_checks_passed=true, 140 checks, a clean clone/tree, 483 tests in 59.151s with two expected skips, Task 99 focused 4/4, a passing generated 770-record audit, and documentation checked=205 local_links=53 errors=0.",
            "This verifies bounded lexer robustness only. It does not claim an unbounded fuzz campaign, parser/compiler/runtime fuzzing, token inspection, full fixture determinism, native-output, permanent-Python, evaluator/compiler, or self-hosting completion.",
        )
    else:
        apply_range(
            records,
            99,
            99,
            "implemented_not_verified",
            "docs/task-099-lexer-fuzz.md, docs/task-099-lexer-fuzz.json, decisions/0042-task-099-lexer-fuzz.md, tests/fuzz/lexer_fuzz.py, tests/fuzz/__init__.py, and tests/test_task_99_lexer_fuzz.py provide the bounded arbitrary-byte/Unicode lexer-fuzz harness. The focused contract passes 4/4 and checks token/diagnostic source-span bounds, EOF uniqueness, and exception-free execution; the complete local discovery suite passes 483 tests in 512.215s with zero failures; documentation links pass checked=205 local_links=53 errors=0; and toolchain, compileall, and diff gates pass with native status honestly blocked.",
            "The complete Task 99 fuzz focused, generated-audit, synchronized-record, commit, push, and public remote-parity verification cycle is incomplete.",
        )
    apply_range(records, 100, 100, "verified", "The tokens CLI displays token kind, lexeme, and source span and is covered by tests.")
    if task_101_verified:
        apply_range(
            records,
            101,
            101,
            "verified",
            "scripts/check_fixture_tokenization_determinism.py, docs/task-101-tokenization-determinism.json, docs/task-101-tokenization-determinism.md, and tests/test_task_101_tokenization_determinism.py verify deterministic tokenization of all 100 valid and 105 invalid fixtures. The focused contract passes 4/4; the runner performs two independent canonical lexer passes over 205 fixtures, observes 4,575 tokens and 30 diagnostics, reports zero mismatches/load failures/invariant failures, and matches the committed SHA-256 corpus digests. The complete contributor-gated suite, generated audit, documentation, toolchain, compileall, diff, and public remote-clone evidence are recorded in the task record.",
            "This verifies deterministic lexer tokenization and diagnostics only. It does not claim parser/compiler determinism, native output, permanent Python, evaluator/compiler equivalence, or Arc self-hosting.",
        )
    else:
        apply_range(
            records,
            101,
            101,
            "implemented_not_verified",
            "scripts/check_fixture_tokenization_determinism.py, docs/task-101-tokenization-determinism.json, docs/task-101-tokenization-determinism.md, and tests/test_task_101_tokenization_determinism.py provide the complete valid/invalid fixture-corpus determinism harness. The focused contract passes 4/4 and covers all 100 valid plus 105 invalid fixtures with two canonical lexer passes.",
            "The complete Task 101 focused, generated-audit, synchronized-record, commit, push, and public remote-parity verification cycle is incomplete.",
        )

    if task_102_verified:
        apply_range(
            records,
            102,
            102,
            "verified",
            "compiler/stage0/arc0/ast.py and compiler/stage0/arc0/parser.py define and construct the Task 102 AST taxonomy; docs/task-102-ast-node-types.json, docs/task-102-ast-node-types.md, decisions/0044-task-102-ast-node-types.md, and tests/test_task_102_ast_node_types.py provide the machine-readable inventory, decision record, and focused contract. The focused contract passes 4/4 and reaches every required node family in a representative Arc program.",
            "This verifies the current Arc 0.1 AST taxonomy only. It does not claim Task 103 source-span/ownership rules, complete later grammar production, native output, permanent Python, evaluator/compiler equivalence, or Arc self-hosting.",
        )
    else:
        apply_range(
            records,
            102,
            102,
            "implemented_not_verified",
            "compiler/stage0/arc0/ast.py and compiler/stage0/arc0/parser.py define and construct the Task 102 AST taxonomy; docs/task-102-ast-node-types.json, docs/task-102-ast-node-types.md, decisions/0044-task-102-ast-node-types.md, and tests/test_task_102_ast_node_types.py provide the machine-readable inventory, decision record, and focused contract.",
            "The Task 102 focused, complete-suite, generated-audit, synchronized-record, commit, push, and public remote-parity verification cycle is incomplete.",
        )
    if task_103_verified:
        apply_range(
            records,
            103,
            103,
            "verified",
            "compiler/stage0/arc0/ast.py stores SourceSpan metadata on every AST node and validates rooted parent/child ownership; compiler/stage0/arc0/parser.py gives the Program a complete compilation-unit span; docs/task-103-ast-spans-and-ownership.json, docs/task-103-ast-spans-and-ownership.md, decisions/0045-task-103-ast-spans-and-ownership.md, and tests/test_task_103_ast_spans_and_ownership.py define and verify same-source identity, containment, unique ownership, and missing-span rejection. The focused contract passes 7/7.",
            "This verifies AST source-span storage and structural ownership for the current Stage 0 taxonomy only. It does not claim Task 104 primary-expression completeness, native output, permanent Python, evaluator/compiler equivalence, or Arc self-hosting.",
        )
    else:
        apply_range(
            records,
            103,
            103,
            "implemented_not_verified",
            "compiler/stage0/arc0/ast.py stores SourceSpan metadata on every AST node and provides ast_children/validate_ast; compiler/stage0/arc0/parser.py gives the Program a complete compilation-unit span; docs/task-103-ast-spans-and-ownership.json, docs/task-103-ast-spans-and-ownership.md, decisions/0045-task-103-ast-spans-and-ownership.md, and tests/test_task_103_ast_spans_and_ownership.py provide the source-span and ownership contract. The focused contract passes 7/7.",
            "The complete Task 103 focused, complete-suite, generated-audit, synchronized-record, commit, push, and public remote-parity verification cycle is incomplete.",
        )
    if task_104_verified:
        apply_range(
            records,
            104,
            104,
            "verified",
            "compiler/stage0/arc0/parser.py Parser.parse_primary parses integer, floating-point, string, character, boolean, identifier, parenthesized, and EBNF array-literal primary expressions into the existing AST nodes. Parenthesized groups preserve grouping and carry SourceSpans including their delimiters; tests/test_task_104_primary_expressions.py passes 7/7, including nested source-owned spans and ARC258/ARC260 negative cases. docs/task-104-primary-expressions.json, docs/task-104-primary-expressions.md, and decisions/0046-task-104-primary-expressions.md record the exact contract and evidence.",
            "This verifies the primary-expression boundary only. It does not claim unary/binary/operator completeness, later parser productions, native output, permanent Python, evaluator/compiler equivalence, or Arc self-hosting.",
        )
    else:
        apply_range(
            records,
            104,
            104,
            "implemented_not_verified",
            "compiler/stage0/arc0/parser.py Parser.parse_primary parses integer, floating-point, string, character, boolean, identifier, parenthesized, and EBNF array-literal primary expressions into the existing AST nodes. Parenthesized groups preserve grouping and carry SourceSpans including their delimiters; tests/test_task_104_primary_expressions.py passes 7/7, including nested source-owned spans and ARC258/ARC260 negative cases. docs/task-104-primary-expressions.json, docs/task-104-primary-expressions.md, and decisions/0046-task-104-primary-expressions.md record the exact contract and evidence.",
            "The complete Task 104 focused, complete-suite, generated-audit, synchronized-record, commit, push, and public remote-parity verification cycle is incomplete.",
        )
    if task_105_verified:
        apply_range(
            records,
            105,
            105,
            "verified",
            "compiler/stage0/arc0/parser.py Parser.parse_unary builds recursive Unary AST nodes for all Arc 0.1 prefix operators !, ~, +, and -. docs/task-105-unary-expressions.md, docs/task-105-unary-expressions.json, decisions/0047-task-105-unary-expressions.md, and tests/test_task_105_unary_expressions.py cover the exact contract (9/9). Prefix chains nest right-to-left, spans include the full operand, unary binds more tightly than binary operators, and postfix/parenthesized operands are covered. The independent public-clone gate passed on implementation commit dfacee148815dc6c19d034a48165862745253257: all_checks_passed=true, clean clone/tree, no hidden local files, and 514 tests passed with two expected skips. Tilde remains parse-only and is rejected by Stage 0 checking with ARC336.",
            "This verifies parser/AST syntax only; it does not claim bitwise complement execution, native output, permanent Python, evaluator/compiler equivalence, or Arc self-hosting.",
        )
    else:
        apply_range(
            records,
            105,
            105,
            "implemented_not_verified",
            "compiler/stage0/arc0/parser.py Parser.parse_unary builds recursive Unary AST nodes for the Arc 0.1 prefix operators !, ~, +, and -. docs/task-105-unary-expressions.md, docs/task-105-unary-expressions.json, decisions/0047-task-105-unary-expressions.md, and tests/test_task_105_unary_expressions.py cover all four operators, including syntax-only tilde. Focused tests pass 9/9 and the full suite passes 514 tests with two skips.",
            "Task 105 remains implemented_not_verified until its implementation/evidence is committed and pushed, and the independent public-clone gate passes.",
        )
    if task_106_verified:
        apply_range(
            records,
            106,
            106,
            "verified",
            "compiler/stage0/arc0/parser.py constructs Binary AST nodes using the complete Arc 0.1 frozen binary precedence and associativity table; docs/task-106-binary-expressions.md, docs/task-106-binary-expressions.json, decisions/0048-task-106-binary-expressions.md, and tests/test_task_106_binary_expressions.py cover all 20 selected forms, all 400 ordered operator pairings, and each left-associativity rule. Task 105 unary/postfix parsing and Task 107 assignment separation remain intact. Binary bitwise/shift syntax is parse-only and Stage 0 checking rejects it with ARC336; excluded ** is rejected. The public-clone gate passed 146/146 at implementation commit eb034697c2aa06650c7b78b1526457383bfbb4bf. The final public-clone gate passed 146/146 at verified-state commit ad821bc39154dd2a83797becb88eb90f1c5a0f5c with a clean clone/tree, zero hidden files, 523 tests in 67.153 seconds, Task 106 focused 9/9, audit 770, and docs 217/53/0.",
            "This verifies binary parser/AST grouping only; it does not claim bitwise/shift execution, native output, permanent Python, evaluator/compiler equivalence, or Arc self-hosting.",
        )
    else:
        apply_range(
            records,
            106,
            106,
            "implemented_not_verified",
            "compiler/stage0/arc0/parser.py consumes ARC_01_BINARY_PRECEDENCE and ARC_01_BINARY_ASSOCIATIVITY to build Binary AST nodes for all 20 frozen Arc 0.1 binary forms. docs/task-106-binary-expressions.md, docs/task-106-binary-expressions.json, decisions/0048-task-106-binary-expressions.md, and tests/test_task_106_binary_expressions.py cover the exact contract, all 400 ordered operator pairings, left associativity, syntax-only bitwise/shift behavior, and excluded **.",
            "The complete Task 106 focused, full-suite, freeze, synchronized-record, commit/push, and public-clone verification cycle is incomplete.",
        )
    if task_107_verified:
        apply_range(
            records,
            107,
            107,
            "verified",
            "compiler/stage0/arc0/parser.py::Parser.parse_assignment constructs Assign AST nodes for the exact six Arc 0.1 operators in compiler/stage0/arc0/operator_policy.py, parses right-associatively below binary expressions, and rejects non-lvalue syntax with ARC254. compiler/stage0/arc0/ast.py preserves target/operator/value/source span. docs/task-107-assignments.md, docs/task-107-assignments.json, decisions/0049-task-107-assignments.md, and tests/test_task_107_assignments.py cover all operators, all 36 ordered operator pairs, precedence, name/index/member syntax targets, invalid targets, expression statements, spans, and AST serialization. Task 49 remains the semantic authority for mutability and unsupported member mutation. The independent public clone of evidence commit 2438086d571e3c007d85179c98c1c8c2a6de4429 passed 147/147 checks with a clean clone/tree, zero hidden files, 533 tests in 62.949 seconds with two expected skips, Task 107 focused 10/10, audit 770, and docs 219/53/0. This verifies parser/AST syntax only; it is not native compilation, does not make Python permanent, and does not establish Arc self-hosting.",
            "This verifies assignment parser/AST behavior only; semantic and native execution claims remain limited to their separate roadmap tasks.",
        )
    else:
        apply_range(
            records,
            107,
            107,
            "implemented_not_verified",
            "compiler/stage0/arc0/parser.py::Parser.parse_assignment and compiler/stage0/arc0/ast.py::Assign already implement ordinary and compound assignment syntax. docs/task-107-assignments.md, docs/task-107-assignments.json, decisions/0049-task-107-assignments.md, and tests/test_task_107_assignments.py define and exercise the six operators, all 36 ordered operator pairs for right association, precedence, assignment targets, invalid-target rejection, spans, AST serialization, and the Task 49 semantic boundary.",
            "The complete Task 107 focused/full-suite, generated-audit, synchronized-record, commit/push, and independent public-clone verification cycle is incomplete.",
        )
    if task_108_verified:
        apply_range(
            records,
            108,
            108,
            "verified",
            "compiler/stage0/arc0/parser.py::Parser.parse_postfix parses zero-argument and positional comma-separated full-expression calls into Call nodes, composes calls with the other frozen postfix operations, preserves source order and spans, and rejects malformed separators/delimiters. docs/task-108-function-calls.md, docs/task-108-function-calls.json, decisions/0050-task-108-function-calls.md, and tests/test_task_108_function_calls.py verify the exact Task 108 definition against spec/Arc.ebnf. The independent public clone of evidence commit 2f67170f5ea4a9f57303e4a421d3be3f2c779ec4 passed 148/148 checks with a clean clone/tree, zero hidden files, 541 tests in 66.233 seconds with two expected skips, Task 108 focused 8/8, audit 770, and docs 221/53/0. The verified-state clone of 0b14d7be71cc2129b9681958fc973bd6ea4292d8 passed 149/149 checks with a clean clone/tree, zero hidden files, 541 tests in 63.230 seconds with two expected skips, Task 108 focused 8/8, audit 770, board 64/860 with Task 109 next, and docs 221/53/0. Task 55 remains the separate named-function semantic policy; this is parser/AST evidence, not native compilation.",
            "The verified claim is limited to call syntax and AST construction; semantic execution remains governed by Task 55 and later compiler/runtime tasks.",
        )
    else:
        apply_range(
            records,
            108,
            108,
            "implemented_not_verified",
            "compiler/stage0/arc0/parser.py::Parser.parse_postfix and compiler/stage0/arc0/ast.py::Call implement zero-argument and positional comma-separated full-expression calls. docs/task-108-function-calls.md, docs/task-108-function-calls.json, decisions/0050-task-108-function-calls.md, and tests/test_task_108_function_calls.py cover nested calls, postfix composition, spans, serialization, and malformed separators/delimiters against spec/Arc.ebnf.",
            "The complete focused/full-suite, generated-audit, synchronized-record, commit/push, and independent public-clone verification cycle is incomplete.",
        )
    if task_109_verified:
        apply_range(
            records,
            109,
            109,
            "verified",
            "compiler/stage0/arc0/parser.py::Parser.parse_variable_declaration, Parser.parse_declaration, and Parser.parse_statement plus ast.py::VarDecl parse inferred var/const declarations with optional annotations and type-first initialized mutable declarations into VarDecl AST nodes. docs/task-109-variable-declarations.md, docs/task-109-variable-declarations.json, decisions/0051-task-109-variable-declarations.md, and tests/test_task_109_variable_declarations.py verify all grammar forms, global/local placement, initializer expressions, mutability flags, spans, serialization, and malformed declarations against spec/Arc.ebnf. Task 41 binding semantics remain separate. Independent public clones passed 150/150 at implementation_evidence_commit and evidence_sync_commit; this verifies syntax/AST only, not native compilation.",
            "Task 109 evidence is limited to parser syntax and VarDecl AST construction; Task 41 semantics and later runtime/native tasks remain separate.",
        )
    else:
        apply_range(
            records,
            109,
            109,
            "implemented_not_verified",
              "compiler/stage0/arc0/parser.py::Parser.parse_variable_declaration, Parser.parse_declaration, and Parser.parse_statement plus ast.py::VarDecl implement keyword-led var/const declarations with optional annotations and type-first initialized mutable declarations. docs/task-109-variable-declarations.md, docs/task-109-variable-declarations.json, decisions/0051-task-109-variable-declarations.md, and tests/test_task_109_variable_declarations.py cover the exact spec/Arc.ebnf forms, local/global declarations, initializer expressions, spans, serialization, and malformed syntax.",
            "Local focused, binding-regression, full-suite, audit, board, documentation, Stage 0, toolchain, compileall, and diff checks pass, and the implementation-evidence public clone passes 150/150. The synchronized-record clone gate and status promotion remain pending.",
        )
    if task_110_verified:
        apply_range(
            records,
            110,
            110,
            "verified",
            "compiler/stage0/arc0/parser.py::Parser.parse_declaration, Parser.parse_function_after_header, and Parser.parse_type construct FunctionDecl, Parameter, and TypeRef AST nodes for the exact spec/Arc.ebnf function-declaration grammar. docs/task-110-function-declarations.md, docs/task-110-function-declarations.json, decisions/0052-task-110-function-declarations.md, and tests/test_task_110_function_declarations.py document and verify every builtin type in return/parameter positions, all visibility/default forms, empty and ordered parameters, full declaration/array-type spans, AST serialization, and malformed headers/delimiters. Task 42/55 semantic policies remain separate. Independent public clones of implementation commit 56b525d14f939fdd605126e1f5ccc5768e63929e and evidence-sync commit 69f81a640f6c2ab798c38f93e55b1c595124401c passed. The verified-state commit 8677b932b7f975e1d1900d035f94c87b72894b17 also passed 151 checks with a clean clone/tree and 555 tests; this verifies parser/AST syntax only, not native compilation.",
            "Task 110 evidence is limited to function declaration parsing and AST construction; semantic function policy and native execution remain separate.",
        )
    else:
        apply_range(
            records,
            110,
            110,
            "implemented_not_verified",
            "compiler/stage0/arc0/parser.py::Parser.parse_declaration, Parser.parse_function_after_header, and Parser.parse_type implement type-first function declarations, explicit return/parameter TypeRefs, optional visibility, ordered parameters, block bodies, and the required semicolon. docs/task-110-function-declarations.md, docs/task-110-function-declarations.json, decisions/0052-task-110-function-declarations.md, and tests/test_task_110_function_declarations.py define and exercise the exact spec/Arc.ebnf contract and source spans.",
            "Task-specific tests and both required public clones pass; verified-state promotion and generated audit/board agreement remain pending.",
        )
    if task_111_verified:
        apply_range(
            records,
            111,
            111,
            "verified",
            "compiler/stage0/arc0/parser.py::Parser.parse_statement requires the completed-block semicolon and includes it in the standalone Block AST span. docs/task-111-blocks-and-terminators.md, docs/task-111-blocks-and-terminators.json, decisions/0053-task-111-blocks-and-terminators.md, and tests/test_task_111_blocks_and_terminators.py preserve the exact Arc.md/Arc.ebnf/Task 51 policy contract, all required statement terminators, negative diagnostics, formatter round-trip, reference-evaluator behavior, and verified IR lowering. The focused contract is registered in GitHub Actions and the clean-clone contributor gate. The implementation commit independently passes the public remote-clone gate with a clean clone/tree.",
            "This verifies Stage 0 parser/AST termination and block-span behavior only. It does not claim native compilation, permanent Python, evaluator-as-compiler, or Arc self-hosting.",
        )
    else:
        apply_range(
            records,
            111,
            111,
            "implemented_not_verified",
            "compiler/stage0/arc0/parser.py recognizes blocks and statement terminators; docs/task-111-blocks-and-terminators.md, docs/task-111-blocks-and-terminators.json, decisions/0053-task-111-blocks-and-terminators.md, and tests/test_task_111_blocks_and_terminators.py record and exercise the exact Task 111 syntax/AST contract.",
            "Complete tests, generated records, and an independent clean public-clone gate are required before verification.",
        )
    if task_112_verified:
        apply_range(
            records,
            112,
            112,
            "verified",
            "compiler/stage0/arc0/parser.py::Parser.parse_if builds the frozen if / zero-or-more else-if / optional-final-else grammar into a source-ordered IfStmt, parses nested conditionals in each Task 51 block, diagnoses missing delimiters and a missing complete-conditional semicolon, and preserves the full source span. docs/task-112-conditional-parsing.md, docs/task-112-conditional-parsing.json, decisions/0054-task-112-conditional-parsing.md, and tests/test_task_112_conditionals.py verify the exact Arc.md:8085 definition and Task 52 / spec/Arc.ebnf boundaries. The focused contract is registered in CI and contributor reproduction. Independent public clone of the implementation/evidence commit passed the Task 112 parser contract and complete suite with a clean clone/tree and no hidden files.",
            "This verifies conditional parser/AST construction only. Task 52 remains authoritative for condition typing, branch execution, and scope; no native compilation or self-hosting claim is made.",
        )
    else:
        try:
            task_112_manifest = json.loads(
                (ROOT / "docs" / "task-112-conditional-parsing.json").read_text(encoding="utf-8")
            )
            task_112_suite_result = task_112_manifest.get("verification", {}).get("full_suite", "")
        except (OSError, json.JSONDecodeError):
            task_112_suite_result = ""
        if "passed" in task_112_suite_result:
            task_112_limitation = (
                "The post-fix focused, related, complete-suite, audit, documentation, Stage 0, toolchain, "
                "compileall, and diff checks pass. Task 112 remains incomplete pending an independently "
                "verified public clone and synchronized verified-state commit."
            )
        else:
            task_112_limitation = (
                "The post-fix complete suite, generated records, repository gates, commit/push, and "
                "independent public-clone checks must pass before Task 112 is verified."
            )
        apply_range(
            records,
            112,
            112,
            "implemented_not_verified",
            "compiler/stage0/arc0/parser.py::Parser.parse_if builds the exact frozen if / zero-or-more else-if / optional-final-else grammar into source-ordered IfStmt branches, parses nested conditionals, consumes the complete-conditional semicolon, and now reports frozen ARC224 for `else (` with an omitted `if` keyword. docs/task-112-conditional-parsing.md, docs/task-112-conditional-parsing.json, decisions/0054-task-112-conditional-parsing.md, and tests/test_task_112_conditionals.py verify the exact Arc.md:8085 / Task 52 / spec/Arc.ebnf boundaries.",
            task_112_limitation,
        )
    if task_113_verified:
        apply_range(
            records,
            113,
            113,
            "verified",
            "compiler/stage0/arc0/parser.py::Parser.parse_switch builds SwitchStmt and ordered SwitchOption AST nodes for the frozen switch expression, zero-or-more options, comma-separated patterns, optional guards, optional final default, recursive blocks, and complete semicolon. docs/task-113-switch-parsing.md, docs/task-113-switch-parsing.json, decisions/0055-task-113-switch-parsing.md, and tests/test_task_113_switch_parsing.py verify the exact Arc.md:8086 syntax contract and Task 53 / spec/Arc.ebnf boundary. The focused contract runs in CI and independent clean-clone contributor reproduction passed it and the full suite.",
            "This verifies switch parser/AST construction only. Task 53 remains authoritative for matching, typing, duplicate patterns, guards, and no-fallthrough semantics; no native compilation or self-hosting claim is made.",
        )
    else:
        try:
            task_113_manifest = json.loads(
                (ROOT / "docs" / "task-113-switch-parsing.json").read_text(encoding="utf-8")
            )
            task_113_suite_result = task_113_manifest.get("verification", {}).get("full_suite", "")
        except (OSError, json.JSONDecodeError):
            task_113_suite_result = ""
        if "passed" in task_113_suite_result:
            task_113_limitation = (
                "Focused and related parser regressions, the complete suite, audit/board and clean-copy gates, "
                "documentation, Stage 0, toolchain, compileall, and diff checks pass. Task 113 remains "
                "incomplete pending the independent public remote-clone gate and synchronized verified-state commit."
            )
        else:
            task_113_limitation = (
                "Complete suite, generated records, repository checks, commit/push, and independent public-clone "
                "verification are required before Task 113 can be promoted."
            )
        apply_range(
            records,
            113,
            113,
            "implemented_not_verified",
            "compiler/stage0/arc0/parser.py::Parser.parse_switch already builds SwitchStmt and ordered SwitchOption AST nodes for switch expressions, option patterns/guards/blocks, optional default, and the complete semicolon. docs/task-113-switch-parsing.md, docs/task-113-switch-parsing.json, decisions/0055-task-113-switch-parsing.md, and tests/test_task_113_switch_parsing.py define and exercise the exact Arc.md:8086 / Task 53 / spec/Arc.ebnf parser contract.",
            task_113_limitation,
        )
    if task_114_verified:
        apply_range(
            records,
            114,
            114,
            "verified",
            "compiler/stage0/arc0/parser.py::Parser.parse_repeat, Parser.parse_while, and Parser.parse_do_while construct RepeatRangeStmt, RepeatEachStmt, WhileStmt, and DoWhileStmt for the frozen four loop productions, both repeat-each binding forms, optional range step, recursive blocks, and complete semicolons. docs/task-114-loop-parsing.md, docs/task-114-loop-parsing.json, decisions/0056-task-114-loop-parsing.md, and tests/test_task_114_loop_parsing.py verify the exact Arc.md:8087 parser contract and Task 54 / spec/Arc.ebnf boundaries. The focused contract runs in CI and independent clean-clone contributor reproduction passed it and the full suite.",
            "This verifies loop parser/AST construction only. Task 54 remains authoritative for range execution, bindings, condition types, break/continue behavior, and runtime semantics; no native compilation or self-hosting claim is made.",
        )
    else:
        try:
            task_114_manifest = json.loads(
                (ROOT / "docs" / "task-114-loop-parsing.json").read_text(encoding="utf-8")
            )
            task_114_suite_result = task_114_manifest.get("verification", {}).get("full_suite", "")
        except (OSError, json.JSONDecodeError):
            task_114_suite_result = ""
        if "passed" in task_114_suite_result:
            task_114_limitation = (
                "Focused and related parser regressions, the complete suite, audit/board and clean-copy gates, "
                "documentation, Stage 0, toolchain, compileall, and diff checks pass. Task 114 remains "
                "incomplete pending the independent public remote-clone gate and synchronized verified-state commit."
            )
        else:
            task_114_limitation = (
                "Complete suite, generated records, repository checks, commit/push, and independent public-clone "
                "verification are required before Task 114 can be promoted."
            )
        apply_range(
            records,
            114,
            114,
            "implemented_not_verified",
            "compiler/stage0/arc0/parser.py::Parser.parse_repeat, Parser.parse_while, and Parser.parse_do_while already construct the four frozen loop AST node types with both repeat-each binding forms, optional step, recursive blocks, and semicolon. docs/task-114-loop-parsing.md, docs/task-114-loop-parsing.json, decisions/0056-task-114-loop-parsing.md, and tests/test_task_114_loop_parsing.py define and exercise the exact Arc.md:8087 / Task 54 / spec/Arc.ebnf parser contract.",
            task_114_limitation,
        )
    if task_115_verified:
        apply_range(
            records,
            115,
            115,
            "verified",
            "compiler/stage0/arc0/parser.py::Parser.parse_statement constructs ReturnStmt, BreakStmt, and ContinueStmt for the exact frozen productions, with bare/value return forms, complete expressions, and semicolon-inclusive spans. docs/task-115-control-transfer-parsing.md, docs/task-115-control-transfer-parsing.json, decisions/0057-task-115-control-transfer-parsing.md, and tests/test_task_115_control_transfer_parsing.py verify Arc.md:8088 and preserve Task 54/55 semantics. The focused test runs in CI and the independent public clean-clone gate passed it and the complete suite.",
            "This verifies parsing/AST construction only. Task 54 remains authoritative for loop-control legality and behavior; Task 55 remains authoritative for return typing and function-exit semantics. No native compilation or self-hosting claim is made.",
        )
    else:
        try:
            task_115_manifest = json.loads(
                (ROOT / "docs" / "task-115-control-transfer-parsing.json").read_text(encoding="utf-8")
            )
            task_115_suite_result = task_115_manifest.get("verification", {}).get("full_suite", "")
        except (OSError, json.JSONDecodeError):
            task_115_suite_result = ""
        if "passed" in task_115_suite_result:
            task_115_limitation = (
                "Focused and related parser regressions, the complete suite, audit/board and clean-copy gates, "
                "documentation, Stage 0, toolchain, compileall, and diff checks pass. Task 115 remains "
                "incomplete pending the independent public remote-clone gate and synchronized verified-state commit."
            )
        else:
            task_115_limitation = (
                "Complete suite, generated records, repository checks, commit/push, and independent public-clone "
                "verification are required before Task 115 can be promoted."
            )
        apply_range(
            records,
            115,
            115,
            "implemented_not_verified",
            "compiler/stage0/arc0/parser.py::Parser.parse_statement already recognizes the three frozen control-transfer forms and constructs ReturnStmt, BreakStmt, and ContinueStmt. docs/task-115-control-transfer-parsing.md, docs/task-115-control-transfer-parsing.json, decisions/0057-task-115-control-transfer-parsing.md, and tests/test_task_115_control_transfer_parsing.py define and test the exact Arc.md:8088 / Task 54 / Task 55 / spec/Arc.ebnf parser contract.",
            task_115_limitation,
        )
    if task_116_verified:
        apply_range(
            records,
            116,
            116,
            "verified",
            "compiler/stage0/arc0/parser.py::Parser.parse and Parser.parse_block recover at semicolons/block boundaries and force cursor progress after failed synchronization while preserving the owning closing brace. docs/task-116-parser-error-recovery.md, docs/task-116-parser-error-recovery.json, decisions/0058-task-116-parser-error-recovery.md, and tests/test_task_116_parser_error_recovery.py verify the exact Arc.md:8089 contract, including timeout-isolated malformed-input checks. CI and public clean-clone reproduction run the focused contract and complete suite.",
            "This verifies syntax-error recovery and termination only; it does not verify Task 117 AST pretty-print/debug output, the broader Task 119 malformed-program corpus, native compilation, or self-hosting.",
        )
    else:
        apply_range(
            records,
            116,
            116,
            "implemented_not_verified",
            "compiler/stage0/arc0/parser.py::Parser.parse and Parser.parse_block contain semicolon/block-boundary synchronization; the Task 116 progress guard and focused verification are recorded in docs/task-116-parser-error-recovery.md and tests/test_task_116_parser_error_recovery.py.",
            "Full focused, suite, generated-record, repository, public-clone, and synchronized-commit evidence is incomplete.",
        )
    if task_117_record_is_verified():
        apply_range(
            records,
            117,
            117,
            "verified",
            "compiler/stage0/arc0/ast.py::ast_to_data and compiler/stage0/arc0/cli.py's `ast` command emit recursively serialized, span-free, sorted two-space JSON. docs/task-117-ast-debug-output.md, docs/task-117-ast-debug-output.json, decisions/0059-task-117-ast-debug-output.md, and tests/test_task_117_ast_debug_output.py verify all AST node kinds, nested values, stable CLI formatting, and source-identity independence. CI and public clean-clone reproduction run the focused contract and full suite.",
            "This verifies AST debug serialization only. It is not Arc source formatting, native compilation, permanent Python, evaluator/native equivalence, or self-hosting.",
        )
    else:
        apply_range(
            records,
            117,
            117,
            "implemented_not_verified",
            "compiler/stage0/arc0/ast.py::ast_to_data and compiler/stage0/arc0/cli.py's `ast` command provide nested, deterministic, span-free JSON debug output; dedicated evidence and focused coverage are in docs/task-117-ast-debug-output.md, docs/task-117-ast-debug-output.json, decisions/0059-task-117-ast-debug-output.md, and tests/test_task_117_ast_debug_output.py.",
            "Focused contract, full suite, repository gates, independent public clone, and synchronized verified-state evidence must pass before promotion.",
        )
    if task_118_manifest_is_verified():
        apply_range(
            records,
            118,
            118,
            "verified",
            "docs/task-118-positive-grammar-tests.md and tests/test_task_118_positive_grammar.py map all 88 named spec/Arc.ebnf productions to 93 valid Arc 0.1 parser examples, including both Task 54 repeat-each bindings; the focused corpus, complete suite, and integrity evidence pass.",
            "This verifies parser acceptance coverage only; it does not claim that every selected syntax form is semantically executable, natively compiled, or self-hosted.",
        )
    else:
        status = task_118_declared_status()
        if status == "verified":
            status = "implemented_not_verified"
        try:
            task_118_manifest = json.loads(TASK_118_MANIFEST.read_text(encoding="utf-8"))
            implementation = task_118_manifest.get("implementation", {})
            covered_count = implementation.get("covered_production_count", 0)
            example_count = implementation.get("positive_example_count", 0)
        except (OSError, json.JSONDecodeError):
            covered_count = 0
            example_count = 0
        apply_range(
            records,
            118,
            118,
            status,
            f"docs/task-118-positive-grammar-tests.md and tests/test_task_118_positive_grammar.py map {covered_count}/88 EBNF productions to {example_count} positive parser examples.",
            "Task 118 remains unverified until all 88 grammar productions pass and the complete repository suite and final integrity gates are recorded.",
        )
    if task_119_manifest_is_verified():
        apply_range(
            records,
            119,
            119,
            "verified",
            "docs/task-119-negative-parser.md and tests/test_task_119_negative_parser.py verify 15 malformed parser inputs across all five required categories, with stable ARC2xx codes and exact source spans; focused, complete-suite, audit, and integrity evidence pass.",
            "This verifies parser rejection and diagnostic spans for the covered malformed syntax; it does not claim native compilation or self-hosting.",
        )
    else:
        status = task_119_declared_status()
        if status == "verified":
            status = "implemented_not_verified"
        try:
            manifest = json.loads(TASK_119_MANIFEST.read_text(encoding="utf-8"))
            implementation = manifest.get("implementation", {})
            category_count = len(implementation.get("required_categories", []))
            case_count = implementation.get("case_count", 0)
        except (OSError, json.JSONDecodeError):
            category_count = 0
            case_count = 0
        apply_range(
            records,
            119,
            119,
            status,
            f"docs/task-119-negative-parser.md and tests/test_task_119_negative_parser.py cover {category_count}/5 required negative categories with {case_count} cases.",
            "Task 119 remains unverified until the complete suite, generated audit, documentation, and final integrity gates pass.",
        )
    if task_120_manifest_is_verified():
        apply_range(
            records,
            120,
            120,
            "verified",
            "docs/task-120-parser-fuzz.md, docs/task-120-parser-fuzz.json, docs/task-120-parser-fuzz-report.json, tests/fuzz/parser_fuzz.py, and tests/test_task_120_parser_fuzz.py verify 128 arbitrary-byte, 128 Unicode, and four hostile-nesting cases; the Stage 0 parser emits ARC264 at its guarded 64-entry recursion limit.",
            "The bounded campaign verifies only the temporary Python Stage 0 parser and does not claim exhaustive fuzzing or native stack behavior.",
        )
    else:
        status = task_120_declared_status()
        if status == "verified":
            status = "implemented_not_verified"
        apply_range(
            records,
            120,
            120,
            status,
            "Task 120 parser fuzzing/depth evidence is present but complete verification is pending." if status != "not_started" else "No parser fuzz harness is present.",
            "Task 120 remains unverified until the bounded campaign, depth tests, complete suite, generated audit, and repository gates pass.",
        )
    if task_121_manifest_is_verified():
        apply_range(
            records,
            121,
            121,
            "verified",
            "docs/task-121-parser-determinism.md, its manifest and generated report, and tests/test_task_121_parser_determinism.py compare canonical ASTs, complete recursive spans, diagnostics, and expected parse outcomes across the 108 verified Task 118/119 inputs in independent Python processes with hash seeds 0 and 120121.",
            "This verifies the temporary Python Stage 0 parser corpus only; it is not an exhaustive proof, native compilation, evaluator equivalence, or self-hosting claim.",
        )
    else:
        status = task_121_declared_status()
        if status == "verified":
            status = "implemented_not_verified"
        apply_range(
            records,
            121,
            121,
            status,
            "Task 121 has a parser determinism runner and evidence in progress." if status != "not_started" else "The Task 121 parser determinism runner and corpus report are not present.",
            "Task 121 remains unverified until the independent-process corpus comparison, focused tests, complete suite, audit, documentation, and integrity gates pass.",
        )

    if task_122_manifest_is_verified():
        apply_range(
            records,
            122,
            122,
            "verified",
            "spec/diagnostic-codes.md and docs/task-122-diagnostic-codes.json define all 75 literal lexer/parser diagnostic code assignments; tests/test_task_122_diagnostic_codes.py verifies source-site inventory, phase/range/category uniqueness, and 14 previously untested emitted codes.",
            "ARC213 is retained as an explicitly documented, presently unreachable code site. The catalogue verifies the temporary Python Stage 0 front end only and does not change Arc grammar or type-system specifications.",
        )
    else:
        status = task_122_declared_status()
        if status == "verified":
            status = "implemented_not_verified"
        apply_range(
            records,
            122,
            122,
            status,
            "The stable diagnostic code catalogue and focused source-site tests are present." if status != "not_started" else "No complete stable lexer/parser diagnostic code catalogue is present.",
            "Task 122 remains unverified until the full source inventory, focused tests, complete suite, generated audit, documentation, and integrity gates pass.",
        )
    if task_123_manifest_is_verified():
        apply_range(
            records,
            123,
            123,
            "verified",
            "compiler/stage0/arc0/diagnostics.py renders numbered source lines and carets across full single-line and multi-line spans; tests/test_task_123_diagnostic_snippets.py covers points, gutters, Unicode/tabs, absent spans, and CLI text/JSON behavior.",
            "This verifies human-readable diagnostics in temporary Python Stage 0 only; JSON remains structured, diagnostic codes are unchanged, and it makes no native-compilation or self-hosting claim.",
        )
    else:
        status = task_123_declared_status()
        if status == "verified":
            status = "implemented_not_verified"
        apply_range(
            records,
            123,
            123,
            status,
            "Source-span and numbered snippet rendering exist for the implemented subset." if status != "not_started" else "No complete source-snippet renderer is present.",
            "Task 123 remains unverified until single-line and multi-line span rendering, CLI behavior, the full suite, generated audit, documentation, and integrity gates pass.",
        )
    if task_124_manifest_is_verified():
        apply_range(
            records,
            124,
            124,
            "verified",
            "compiler/stage0/arc0/semantics.py limits identifier hints to a unique one-edit candidate in the relevant visible namespace; tests/test_task_124_safe_hints.py covers positive, ambiguous, distant, immutable, and namespace-negative cases plus parser hints and deterministic text/JSON output.",
            "Hints are advisory Stage 0 diagnostics only; Arc syntax/type rules and source are not rewritten, Python remains temporary, and this does not claim native compilation or self-hosting.",
        )
    else:
        status = task_124_declared_status()
        if status == "verified":
            status = "implemented_not_verified"
        apply_range(
            records,
            124,
            124,
            status,
            "Stage 0 has a unique one-edit identifier suggestion policy and focused positive/negative tests." if status != "not_started" else "No evidence-bounded diagnostic hint implementation is recorded.",
            "Task 124 remains unverified until the hint safety tests, full suite, generated audit, documentation, Stage 0/toolchain, and integrity gates pass.",
        )
    if task_125_manifest_is_verified():
        apply_range(
            records,
            125,
            125,
            "verified",
            "compiler/stage0/arc0/cli.py enables severity colors for TTY text diagnostics and falls back to plain text for redirected streams, NO_COLOR, TERM=dumb, or unavailable terminal detection; tests/test_task_125_terminal_color.py covers text/runtime color, all fallbacks, JSON isolation, and evidence artifacts.",
            "The policy is presentation-only for temporary Python Stage 0. JSON, diagnostic semantics, Arc syntax/type rules, and evaluator/native boundaries are unchanged; no native compilation or self-hosting completion is claimed.",
        )
    else:
        status = task_125_declared_status()
        if status == "verified":
            status = "implemented_not_verified"
        apply_range(
            records,
            125,
            125,
            status,
            "Stage 0 supports TTY severity colors and plain-text fallback paths." if status != "not_started" else "No terminal-color implementation evidence is recorded.",
            "Task 125 remains unverified until the terminal/fallback acceptance tests, full suite, audit, documentation, toolchain, and integrity gates pass.",
        )
    if task_126_manifest_is_verified():
        apply_range(
            records,
            126,
            126,
            "verified",
            "compiler/stage0/arc0/diagnostics.py emits file, range, code, severity, and message for spanful diagnostics, with explicit null locations when a meaningful source range is unavailable; compiler/stage0/arc0/cli.py preserves the requested file on loader errors. spec/diagnostics-json.md defines the stable contract, docs/task-126-json-diagnostics.md and its manifest record the exact scope, and tests/test_task_126_json_diagnostics.py checks legacy JSON, the editor envelope, exact source coordinates, loader failures, and spanless values.",
            "This verifies JSON reporting in temporary Python Stage 0. The reference evaluator remains separate; native compilation and Arc self-hosting are not claimed.",
        )
    else:
        status = task_126_declared_status()
        if status == "verified":
            status = "implemented_not_verified"
        apply_range(
            records,
            126,
            126,
            status,
            "JSON diagnostics have partial implementation evidence in Stage 0." if status != "not_started" else "No Task 126 JSON diagnostic implementation or acceptance record is present.",
            "Task 126 remains unverified until its exact field/range tests, full suite, generated audit, documentation, Stage 0/toolchain, and integrity gates pass.",
        )
    if task_127_manifest_is_verified():
        apply_range(
            records,
            127,
            127,
            "verified",
            "compiler/stage0/arc0/formatter.py formats the supported Stage 0 AST with canonical whitespace, four-space block indentation, brace layout, and grammar-specific semicolon placement; spec/formatter-style.md freezes the output style, and tests/test_task_127_canonical_formatter.py asserts exact golden output for declarations, nested blocks, conditionals, switch, and loops.",
            "This verifies canonical layout for programs accepted by the temporary Stage 0 formatter. Semantic and string-content preservation, whole-corpus idempotence, AST round-trip, and fmt CLI contracts remain separate Tasks 128–131.",
        )
    else:
        status = task_127_declared_status()
        if status == "verified":
            status = "implemented_not_verified"
        apply_range(
            records,
            127,
            127,
            status,
            "compiler/stage0/arc0/formatter.py contains AST-based canonical formatting for the supported subset; formatter acceptance evidence is incomplete." if status != "not_started" else "No Task 127 formatter evidence is recorded.",
            "Task 127 remains unverified until exact canonical-output tests, the full suite, generated audit, documentation, Stage 0/toolchain, and integrity gates pass.",
        )
    if task_128_manifest_is_verified():
        apply_range(
            records,
            128,
            128,
            "verified",
            "compiler/stage0/arc0/formatter.py preserves escaped character literal values; tests/test_task_128_formatter_semantics.py compares the separate reference evaluator's exact output and exit values before and after formatting for normal/raw strings, interpolation, Unicode and literal braces, escaped characters, and control-flow computation. spec/formatter-preservation.md defines the contract and docs/task-128-formatter-preservation.md plus its manifest record the bounded acceptance.",
            "This verifies semantic and string-content preservation for the tested Stage 0 subset using the reference evaluator only as a separate oracle. Native compilation, full AST round-trip, whole-corpus idempotence, and self-hosting are not claimed; formatter Tasks 129–131 remain separate.",
        )
    else:
        status = task_128_declared_status()
        if status == "verified":
            status = "implemented_not_verified"
        apply_range(
            records,
            128,
            128,
            status,
            "The formatter and Task 128 semantic-preservation artifacts/tests exist for the Stage 0 subset." if status != "not_started" else "No Task 128 semantic-preservation evidence is recorded.",
            "Task 128 remains unverified until reference-result/string-content tests, the full suite, generated audit, documentation, Stage 0/toolchain, and integrity gates pass.",
        )
    if task_129_manifest_is_verified():
        apply_range(
            records,
            129,
            129,
            "verified",
            "tests/test_task_129_formatter_idempotence.py dynamically loads every current examples/**/*.Arc file through load_source_file, formats the canonical text twice, and asserts exact UTF-8 byte equality; dedicated inputs cover control flow, nested blocks, strings, Unicode, interpolation, and escaped characters. spec/formatter-idempotence.md and docs/task-129-formatter-idempotence.md define and record the Task129 contract.",
            "This verifies second-pass byte idempotence for the current runnable example corpus and focused syntax/literal inputs. Task130 AST round-trip and Task131 CLI behavior remain separate; native compilation and self-hosting are not claimed.",
        )
    else:
        status = task_129_declared_status()
        if status == "verified":
            status = "implemented_not_verified"
        apply_range(
            records,
            129,
            129,
            status,
            "Dedicated formatter idempotence tests and evidence exist." if status != "not_started" else "No Task129 formatter idempotence tests are recorded.",
            "Task129 remains unverified until all current Arc examples, the dedicated syntax/literal cases, complete suite, audit, and integrity gates pass.",
        )
    if task_130_manifest_is_verified():
        apply_range(
            records,
            130,
            130,
            "verified",
            "tests/test_task_130_formatter_round_trip.py compiles each source, formats it through format_source, recompiles it, and compares ast_to_data projections that omit source spans only. The suite discovers all current examples through load_source_file and covers documentation, control flow, expressions, arrays, conversions, numeric bases, strings, interpolation, Unicode, and character values; compiler/stage0/arc0/formatter.py now serializes attached /// documentation.",
            "This verifies AST structure and metadata round-trips for the current Stage 0 accepted example corpus and explicit supported-syntax cases. Task129 byte idempotence and Task131 CLI behavior remain separate; native compilation and self-hosting are not claimed.",
        )
    else:
        status = task_130_declared_status()
        if status == "verified":
            status = "implemented_not_verified"
        apply_range(
            records,
            130,
            130,
            status,
            "Task 130 round-trip tests and evidence are present." if status != "not_started" else "No dedicated Task 130 AST round-trip evidence is recorded.",
            "Task130 remains unverified until the AST projection comparison, current examples, full suite, generated audit, documentation, Stage0/toolchain, and integrity gates pass.",
        )
    if task_131_manifest_is_verified():
        apply_range(
            records,
            131,
            131,
            "verified",
            "tests/test_task_131_formatter_cli.py exercises the Stage 0 fmt command against real temporary files: canonical LF writes, both --check argument positions, exact-byte rejection without mutation, format-then-check success, invalid source preservation, and missing/unreadable input diagnostics. The manifest-backed gate also requires every Task131 test, complete-suite, audit, documentation, Stage0/toolchain, compileall, and diff check to pass.",
            "This verifies the formatter CLI contract through the temporary Stage 0 entry point; it does not claim a native arc executable, native compilation, or self-hosting.",
        )
    else:
        status = task_131_declared_status()
        if status == "verified":
            status = "implemented_not_verified"
        apply_range(
            records,
            131,
            131,
            status,
            "Task131's Stage0 formatter CLI, policy, tests, and evidence manifest are present." if status != "not_started" else "No dedicated Task131 formatter CLI evidence is recorded.",
            "Task131 remains unverified until its CLI acceptance suite and all full verification gates pass.",
        )
    if task_132_manifest_is_verified():
        apply_range(
            records,
            132,
            132,
            "verified",
            "The Task132 manifest freezes code, category, severity, and source range for all 100 invalid fixtures; tests/test_task_132_diagnostic_regressions.py checks the corpus and CLI JSON cases cover source, lexical, syntax, semantic, runtime, and compiler diagnostics, with an explicit internal-category serialization probe.",
            "The runtime case uses the separate reference evaluator; Stage0 build continues to report that native code generation is unavailable. Python remains temporary Stage0 and self-hosting remains incomplete.",
        )
    else:
        status = task_132_declared_status()
        if status == "verified":
            status = "implemented_not_verified"
        apply_range(
            records,
            132,
            132,
            status,
            "Task132 diagnostic corpus, policy, and tests are present." if status != "not_started" else "No complete diagnostic regression corpus exists.",
            "Task132 remains unverified until all 100 fixture categories, message-independent category behavior, JSON boundary cases, full suite, generated audit, documentation, toolchain, and integrity gates pass.",
        )

    if task_133_manifest_is_verified():
        apply_range(
            records,
            133,
            133,
            "verified",
            "The Stage0 semantic analyzer uses per-scope symbol maps linked by parent scopes; tests/test_task_133_symbol_tables.py verifies nearest-first nested/sibling shadowing, parameter shadow initialization, and repeat-each binding lifetime against the existing Task41/50 policy.",
            "Module/function declaration registration is verified separately as Task134; duplicate-declaration diagnostics remain Task135; unknown-name diagnostics remain Task136. This verifies temporary Python Stage0 only and does not claim native compilation or self-hosting.",
        )
    else:
        status = task_133_declared_status()
        if status == "verified":
            status = "implemented_not_verified"
        apply_range(
            records,
            133,
            133,
            status,
            "The Stage0 semantic analyzer contains `Symbol` and parent-linked `Scope` objects for the current subset." if status != "not_started" else "No Task133 symbol-table or scope-stack evidence is recorded.",
            "Task133 remains unverified until nearest-first lexical lookup, nested/sibling shadowing, parameter/body scope, loop binding lifetime, complete-suite, audit, documentation, toolchain, and integrity checks pass. Module registration remains Task134.",
        )
    if task_134_manifest_is_verified():
        apply_range(
            records,
            134,
            134,
            "verified",
            "The single-unit Stage0 checker registers module values in `global_scope`, pre-registers function signatures, and records parameters/locals in lexical function scopes; tests/test_task_134_declaration_registration.py verifies globals, forward calls, isolated function scopes, and separate namespaces.",
            "Task60 keeps Arc 0.1 to one source unit and excludes imports/cross-module lookup. Duplicate declarations remain Task135; unknown names/functions remain Task136. Python Stage0 only; no native or self-hosting claim.",
        )
    else:
        status = task_134_declared_status()
        if status == "verified":
            status = "implemented_not_verified"
        apply_range(
            records,
            134,
            134,
            status,
            "The checker contains a function-signature registry, a module-level value scope, and per-function lexical scopes." if status != "not_started" else "No Task134 declaration-registration evidence is recorded.",
            "Task134 remains unverified until module values, forward function calls, function parameters/locals, namespace separation, focused and related tests, complete-suite, audit, documentation, toolchain, and integrity checks pass. Task60's single-unit boundary remains authoritative; imports are not a Task134 blocker.",
        )
    apply_range(records, 135, 136, "verified", "Duplicate declarations, unknown names, and unknown calls are covered by semantics and tests.")
    if task_137_manifest_is_verified():
        apply_range(
            records,
            137,
            137,
            "verified",
            "The verified Task50 binding policy freezes source-order visibility for local and module values; tests/test_task_137_declaration_before_use.py verifies ARC324 before declaration, distinct ARC353 self-initialization, and valid pre-registered function forward calls.",
            "Python remains temporary Stage0 and the evaluator is separate; Task137 makes no native-compilation or self-hosting claim.",
        )
    else:
        status = task_137_declared_status()
        if status == "verified":
            status = "implemented_not_verified"
        if status == "not_started":
            status = "partially_implemented"
        apply_range(
            records,
            137,
            137,
            status,
            "The Stage0 checker and verified Task50 policy contain source-order value visibility rules.",
            "Task137 remains unverified until direct tests prove local and module declaration-before-use, ARC324 versus ARC353, valid forward function calls, and all focused, related, full-suite, audit, documentation, Stage0/toolchain, and integrity checks.",
        )
    if task_138_manifest_is_verified():
        apply_range(
            records,
            138,
            138,
            "verified",
            "The verified Task49 policy makes var bindings mutable and const bindings immutable; tests/test_task_138_var_const_mutability.py verifies local/global var reassignment and ARC345 for local/global const simple and all five compound reassignments.",
            "Python remains temporary Stage0 and the evaluator is separate; Task138 makes no native-compilation or self-hosting claim.",
        )
    else:
        status = task_138_declared_status()
        if status == "verified":
            status = "implemented_not_verified"
        if status == "not_started":
            status = "partially_implemented"
        apply_range(
            records,
            138,
            138,
            status,
            "The Stage0 checker records binding mutability and emits ARC345 for immutable named assignment targets.",
            "Task138 remains unverified until local/global var reassignment and local/global const rejection are covered for simple and compound assignments, with focused, related, complete-suite, audit, documentation, Stage0/toolchain, and integrity checks.",
        )
    if task_139_manifest_is_verified():
        apply_range(
            records,
            139,
            139,
            "verified",
            "compiler/stage0/arc0/semantics.py binds ordered typed parameters in function-local scopes; tests/test_task_139_parameter_binding.py verifies positional binding, mutable parameters, isolated scopes, zero/exact/mismatched arity (ARC341), duplicate names (ARC307), and argument types (ARC342).",
            "Task49 parameter mutability, Task50 lexical scope, and Task108 call syntax remain authoritative; this Stage0/evaluator evidence is not native compilation or Arc self-hosting.",
        )
    else:
        status = task_139_declared_status()
        if status == "verified":
            status = "implemented_not_verified"
        if status == "not_started":
            status = "partially_implemented"
        apply_range(
            records,
            139,
            139,
            status,
            "Stage0 binds function parameters and checks supplied argument counts.",
            "Task139 remains unverified until direct tests cover parameter binding and scope, zero/too-few/too-many arity, duplicate parameters, argument types, and focused, related, full-suite, audit, documentation, Stage0/toolchain, and integrity checks.",
        )
    if task_140_manifest_is_verified():
        apply_range(
            records,
            140,
            140,
            "verified",
            "compiler/stage0/arc0/semantics.py summarizes fallthrough, return, break, and continue paths; tests/test_task_140_return_paths.py verifies ARC308 across branch, switch, and loop forms.",
            "Python remains temporary Stage0; the reference evaluator is separate from native compilation, and Task140 does not claim general termination proof or self-hosting.",
        )
    else:
        status = task_140_declared_status()
        if status == "verified":
            status = "implemented_not_verified"
        if status == "not_started":
            status = "partially_implemented"
        apply_range(
            records,
            140,
            140,
            status,
            "Stage0 checks return paths for the current non-unit function subset.",
            "Task140 remains unverified until the complete branch/loop corpus and focused, related, full-suite, generated-audit, documentation, Stage0/toolchain, compileall, and integrity gates pass.",
        )
    if task_141_manifest_is_verified():
        apply_range(
            records,
            141,
            141,
            "verified",
            "The Task49 policy requires one initializer per local; parser.py rejects missing initializers, and semantics.py checks the initializer before installing the binding while reporting ARC353 for invalid self-reads. tests/test_task_141_definite_initialization.py verifies all local declaration forms and initialized shadow behavior.",
            "The verified Arc 0.1 policy has no uninitialized local storage form; Task141 preserves that rule and does not claim Task142 unreachable-code analysis.",
        )
    else:
        status = task_141_declared_status()
        if status == "verified":
            status = "implemented_not_verified"
        if status == "not_started":
            status = "partially_implemented"
        apply_range(
            records,
            141,
            141,
            status,
            "Task49's Stage0 path requires initializers and reports ARC353 for self-reads before installing local bindings.",
            "Task141 remains unverified until local declaration, self-read, shadowing, declaration-order, and parameter-initialization tests plus all focused, related, full-suite, audit, documentation, Stage0/toolchain, compileall, and integrity gates pass.",
        )
    if task_142_manifest_is_verified():
        apply_range(
            records,
            142,
            142,
            "verified",
            "Checker.check_block reuses Task140 ReturnFlow to warn with semantic ARC360 when statements follow a non-fallthrough path; tests/test_task_142_unreachable_control_flow.py verifies warning severity, non-fatal program status, branch/loop flow, and ARC316 invalid loop transfers.",
            "ARC360 is a conservative Stage0 control-flow warning; checking continues for unreachable statements, and Tasks143–145 retain their separately numbered transfer, return, and switch validation requirements.",
        )
    else:
        status = task_142_declared_status()
        if status == "verified":
            status = "implemented_not_verified"
        if status == "not_started":
            status = "partially_implemented"
        apply_range(
            records,
            142,
            142,
            status,
            "Task142 acceptance tests and evidence record define ARC360 warnings and preserve ARC316 invalid-transfer errors.",
            "Task142 remains unverified until its complete focused/related/full-suite, generated-audit, documentation, Stage0/toolchain, compileall, and integrity gates pass.",
        )
    if task_143_manifest_is_verified():
        apply_range(
            records,
            143,
            143,
            "verified",
            "Checker.loop_depth rejects break/continue without an enclosing loop using ARC316; tests/test_task_143_loop_only_transfers.py verifies outside-loop switch errors, valid loop transfers, and nearest-loop propagation through nested switches in the evaluator.",
            "Task143 verifies the Task54 nearest-loop context rule; Task144 return validation and Task145 switch-option validation remain separate.",
        )
    else:
        status = task_143_declared_status()
        if status == "verified":
            status = "implemented_not_verified"
        if status == "not_started":
            status = "partially_implemented"
        apply_range(
            records,
            143,
            143,
            status,
            "Existing loop_depth checks and evaluator transfer propagation are covered by Task143-specific acceptance tests.",
            "Task143 remains unverified until its loop/switch boundary tests and all focused, related, full-suite, audit, documentation, Stage0/toolchain, compileall, edition-freeze, and integrity gates pass.",
        )
    if task_144_manifest_is_verified():
        apply_range(
            records,
            144,
            144,
            "verified",
            "Checker.check_statement rejects returns without an active function using ARC309 and checks bare/value returns against the declared return type using ARC310–ARC312; tests/test_task_144_return_validation.py exercises parser context, valid int/string/void returns, nested function-body returns, and each mismatch diagnostic.",
            "Task144 verifies function return context and declared result types; Task145 switch-option validation remains separate.",
        )
    else:
        status = task_144_declared_status()
        if status == "verified":
            status = "implemented_not_verified"
        if status == "not_started":
            status = "implemented_not_verified"
        apply_range(
            records,
            144,
            144,
            status,
            "Stage0 has an active-function guard and stable ARC309–ARC312 return-context/type diagnostics, with direct Task144 acceptance tests.",
            "Task144 remains unverified until its context/type cases and focused, related, full-suite, audit, documentation, Stage0/toolchain, compileall, edition-freeze, and integrity gates pass.",
        )
    if task_145_manifest_is_verified():
        apply_range(
            records,
            145,
            145,
            "verified",
            "The parser enforces the single final default clause with ARC230/ARC262; the checker verifies exact option type compatibility with ARC313, static literal duplicates with ARC314, and boolean guards with ARC348. tests/test_task_145_switch_validation.py covers valid zero/one-default switches, compatible literals and a typed dynamic expression, duplicate values within/across clauses, incompatible types, duplicate/order errors, and invalid guards.",
            "Task145 verifies the frozen Task53 switch contract; Task146's broader semantic fixture matrix remains separate.",
        )
    else:
        status = task_145_declared_status()
        if status == "verified":
            status = "implemented_not_verified"
        if status == "not_started":
            status = "implemented_not_verified"
        apply_range(
            records,
            145,
            145,
            status,
            "Existing parser/checker paths implement switch order/default, pattern-type, duplicate-literal, and guard checks; Task145-specific acceptance tests cover each behavior.",
            "Task145 remains unverified until switch validation cases and focused, related, full-suite, audit, documentation, Stage0/toolchain, compileall, edition-freeze, and integrity gates pass.",
        )
    if task_146_manifest_is_verified():
        apply_range(
            records,
            146,
            146,
            "verified",
            "docs/task-146-semantic-fixtures.json maps every Phase G rule in Tasks133–145 to positive and negative .Arc fixtures; tests/test_task_146_semantic_fixtures.py checks exact diagnostics and evaluates accepted fixtures against the separate reference evaluator.",
            "ARC309 is verified directly at the Checker boundary because source grammar rejects module-level return first; malformed switch-order fixtures are explicitly parser-stage. This fixture milestone does not claim native compilation.",
        )
    else:
        status = task_146_declared_status()
        if status == "verified":
            status = "implemented_not_verified"
        if status == "not_started":
            status = "partially_implemented"
        apply_range(
            records,
            146,
            146,
            status,
            "Task146's Phase G semantic fixture matrix and rule inventory are present; verification state is read from its evidence manifest.",
            "Task146 remains unverified until every Phase G rule has both fixture polarities and focused, related, full-suite, audit, documentation, Stage0/toolchain, compileall, edition-freeze, and integrity gates pass.",
        )
    if task_147_manifest_is_verified():
        apply_range(
            records,
            147,
            147,
            "verified",
            "docs/task-147-scope-properties.json records seeded property-based scope tests checked against an independent model and generated Arc value/function namespace cases; tests/test_task_147_scope_properties.py verifies duplicate stability, nearest binding, parent/sibling isolation, visible-symbol projection, and evaluator results.",
            "The generated properties exercise the temporary Stage0 semantic implementation and separate reference evaluator; they do not claim native compilation or permanent Python implementation.",
        )
    else:
        status = task_147_declared_status()
        if status == "verified":
            status = "implemented_not_verified"
        apply_range(
            records,
            147,
            147,
            status,
            "Task147's deterministic scope and symbol-table property tests are recorded in docs/task-147-scope-properties.json.",
            "Task147 remains unverified until generated scope properties, related regressions, full-suite, audit, documentation, Stage0/toolchain, compileall, edition-freeze, and integrity gates pass.",
        )

    if task_148_manifest_is_verified():
        apply_range(
            records,
            148,
            148,
            "verified",
            "compiler/stage0/arc0/semantics.py defines canonical PrimitiveKind identities and an immutable descriptor mapping for every primitive in spec/type-system.md; int/i64 and float/f64 aliases share canonical tags while preserving source spellings.",
            "This task defines semantic type tags only; equality/compatibility beyond existing behavior, runtime values, target data layout, and native representations remain separate roadmap work.",
        )
    else:
        status = task_148_declared_status()
        if status == "verified":
            status = "implemented_not_verified"
        apply_range(
            records,
            148,
            148,
            status,
            "Task148's canonical Arc 0.1 primitive representations are tracked in docs/task-148-canonical-type-representations.json.",
            "Task148 remains unverified until the exact primitive inventory and alias tags pass focused, related, full-suite, audit, documentation, Stage0/toolchain, compileall, edition-freeze, and integrity gates.",
        )
    if task_149_manifest_is_verified():
        apply_range(
            records,
            149,
            149,
            "verified",
            "compiler/stage0/arc0/semantics.py:same_type compares canonical PrimitiveKind tags and recursively compares array elements; checker compatibility requires this exact identity while explicit conversions remain separate.",
            "This task implements Arc 0.1 type equality and exact implicit compatibility; it adds no numeric promotion, widening, array covariance, or implicit conversion.",
        )
    else:
        status = task_149_declared_status()
        if status == "verified":
            status = "implemented_not_verified"
        apply_range(
            records,
            149,
            149,
            status,
            "Task149 equality and compatibility evidence is recorded in docs/task-149-type-equality-compatibility.json.",
            "Task149 remains unverified until canonical primitive identity, recursive array equality, exact implicit compatibility, and separate explicit-conversion tests and repository gates pass.",
        )
    if task_150_manifest_is_verified():
        apply_range(
            records,
            150,
            150,
            "verified",
            "compiler/stage0/arc0/semantics.py:Checker.check_variable uses a local initializer's exact type only when the declaration omits an annotation; explicit declarations remain checked, empty arrays require context, and later uses do not widen inferred types.",
            "The verified Stage 0 inference subset follows Tasks42/150 and does not add whole-program inference or new top-level inference rules.",
        )
    else:
        status = task_150_declared_status()
        if status == "verified":
            status = "implemented_not_verified"
        apply_range(
            records,
            150,
            150,
            status,
            "Task150's limited initializer inference is documented in docs/task-150-local-initializer-inference.json.",
            "Task150 remains unverified until scalar and array inference boundaries, explicit declarations, negative widening cases, generated audit, and repository gates pass.",
        )
    if task_151_manifest_is_verified():
        apply_range(
            records,
            151,
            151,
            "verified",
            "compiler/stage0/arc0/semantics.py:type_from_ref resolves declared names; Checker.check_variable checks exact annotation compatibility and passes array context, while function signatures resolve explicit parameter and return types.",
            "The verified Stage0 annotation boundary follows the frozen Task42/Task63 policies and does not add implicit conversions, numeric widening, new TypeName syntax, native compilation, or self-hosting claims.",
        )
    else:
        status = task_151_declared_status()
        if status == "verified":
            status = "implemented_not_verified"
        apply_range(
            records,
            151,
            151,
            status,
            "Task151's explicit type annotation contract and remaining verification gates are recorded in docs/task-151-explicit-type-annotations.json.",
            "Task151 remains unverified until the frozen annotation sites, exact alias/array compatibility, invalid-type diagnostics, empty-array context, no-conversion boundary, and repository verification gates pass.",
        )
    apply_range(records, 152, 156, "implemented_not_verified", "Arithmetic/comparison/logical/assignment/call typing exists and is exercised by tests.", "The complete fixed-width numeric and overload model is absent.")
    apply_range(records, 157, 157, "deferred", "Overload resolution is outside the Stage 0 subset.")
    apply_range(records, 158, 158, "implemented_not_verified", "Explicit numeric/string conversions are checked and lowered.", "Complete narrowing/range rules are incomplete.")
    apply_range(records, 159, 159, "not_started", "No complete integer-literal range validation exists.")
    apply_range(records, 160, 160, "implemented_not_verified", "String concatenation/interpolation is implemented for the subset.")
    apply_range(records, 161, 163, "partially_implemented", "Semantic types and IR exist, and compile-fail tests prevent invalid programs from reaching lowering.", "There is no complete typed AST and no full compile-fail type corpus.")

    apply_range(records, 164, 171, "implemented_not_verified", "evaluator.py implements the reference model, values, scopes, functions, conditionals, loops, output capture, and calls for the subset.", "The complete Arc 0.1 runtime semantics corpus is incomplete.")
    apply_range(records, 172, 172, "partially_implemented", "Defined runtime failures and diagnostics exist.", "The complete runtime error model is incomplete.")
    apply_range(records, 173, 173, "verified", "Evaluator step and recursion limits are implemented and tested.")
    apply_range(records, 174, 174, "partially_implemented", "Hand-authored expected-result tests cover representative programs.", "The full small-program corpus is absent.")
    apply_range(records, 175, 175, "verified", "The evaluator is documented and tested as a separate semantic oracle, not a production runtime.")

    apply_range(records, 176, 180, "implemented_not_verified", "0f5e6ec and 40d2537 provide typed IR, slots, straight-line lowering, expression lowering, and function calls/returns.", "The complete versioning, ABI metadata, overflow/trap, and IR acceptance contracts are incomplete.")
    apply_range(records, 181, 181, "partially_implemented", "CFG lowering for the initial control-flow subset exists in lowering.py under official Task 812.", "It was completed out of sequence and does not cover the full old roadmap/MIR requirements.")
    apply_range(records, 182, 183, "implemented_not_verified", "IR lowering handles calls, returns, parameters, and explicit conversions for the subset.", "Full conversion/overflow semantics are incomplete.")
    apply_range(records, 184, 184, "not_started", "No explicit IR trap/runtime-check instruction model is implemented.")
    apply_range(records, 185, 185, "partially_implemented", "IRVerifier checks operand types, terminators, targets, reachability, branch booleans, and signatures.", "Dominance, ownership, lifetime, and complete verifier gates are incomplete.")
    apply_range(records, 186, 186, "verified", "arc-seed ir produces readable deterministic IR dumps and tests pass.")
    apply_range(records, 187, 187, "partially_implemented", "Positive IR tests exist for representative programs.", "A canonical golden snapshot corpus is not present.")
    apply_range(records, 188, 188, "verified", "tests/test_ir.py contains verifier-negative tests for missing terminators/targets, unreachable blocks, types, and returns.")
    apply_range(records, 189, 189, "not_started", "No optimization pass interface or unverified-IR mutation barrier exists.")
    apply_range(records, 190, 190, "implemented_not_verified", "The current IR path is an unoptimized lowering path and passes correctness tests.", "There is no complete pass-pipeline contract or native correctness gate.")

    apply_range(records, 191, 191, "implemented_not_verified", "docs/target-config.json and decisions/0002 record x86-64 Linux/ELF/System V AMD64 assumptions.", "Native target validation and executable evidence are absent.")
    apply_range(records, 192, 208, "blocked", "No native backend source or target-toolchain evidence exists.", "The current Windows host lacks a verified Linux/ELF assembler-linker path; native emission cannot be verified.")
    apply_range(records, 209, 529, "not_started", "No implementation evidence was found for the native runtime, memory-safety model, standard library, modules, packages, editor, advanced language features, self-hosting, platforms, SDKs, security, or release ecosystem.")
    apply_range(records, 530, 530, "partially_implemented", "spec/ir-v1.md and the current typed IR document a small IR boundary.", "The complete AST/HIR/MIR/SSA/Target/Machine IR layer architecture is not implemented.")
    apply_range(records, 531, 590, "not_started", "No optimization pass manager, profiles, allocator, cache, benchmark, or optimization evidence exists.")
    apply_range(records, 591, 650, "not_started", "No ownership, borrowing, lifetime, concurrency, unsafe, FFI, hardening, or security implementation exists.")
    apply_range(records, 651, 710, "not_started", "No Arc 1.9 type-system formalization, typed HIR/MIR soundness, SSA, effect, optimizer, or benchmark implementation exists.")
    apply_range(records, 711, 712, "implemented_not_verified", "docs/task-tracker.md and the individual task-audit artifact now preserve the tracker and all prior task IDs.", "A complete optimization-engine implementation and external project dashboard are absent.")
    apply_range(records, 713, 713, "verified", "scripts/generate_task_audit.py rejects missing/duplicate task IDs while extracting 1–770 from Arc.md.")
    apply_range(records, 714, 714, "partially_implemented", "Tracker/audit records task evidence and phase ownership for the implemented records.", "Every optimization task does not yet have a complete dependency graph/dashboard entry.")
    apply_range(records, 715, 715, "verified", "docs/task-tracker.md defines status vocabulary and evidence fields.")
    apply_range(records, 716, 716, "not_started", "No dependency-aware optimization phase dashboard exists.")
    apply_range(records, 717, 718, "implemented_not_verified", "Tracker and ADRs document sequencing corrections, deferrals, and evidence links.", "No complete change-management workflow for every task split/supersession exists.")
    apply_range(records, 719, 719, "not_started", "No release dashboard exists.")
    apply_range(records, 720, 720, "verified", "The generated audit compares the Markdown roadmap sequence and emits one record for every task 1–770.")
    apply_range(records, 721, 770, "not_started", "No optimization analysis/pass/cache/benchmark/integration implementation exists.")


def main() -> int:
    records = parse_tasks()
    verify_task_11_focused_tests()
    verify_task_12_focused_tests()
    verify_task_13_focused_tests()
    verify_task_14_focused_tests()
    verify_task_15_focused_tests()
    verify_task_16_focused_tests()
    verify_task_17_focused_tests()
    verify_task_18_focused_tests()
    verify_task_21_focused_tests()
    verify_task_22_focused_tests()
    verify_task_23_focused_tests()
    verify_task_25_focused_tests()
    verify_task_26_focused_tests()
    verify_task_27_focused_tests()
    verify_task_28_focused_tests()
    verify_task_29_focused_tests()
    verify_task_32_focused_tests()
    verify_task_33_focused_tests()
    verify_task_35_focused_tests()
    verify_task_36_focused_tests()
    verify_task_37_focused_tests()
    verify_task_38_focused_tests()
    verify_task_39_focused_tests()
    verify_task_40_focused_tests()
    verify_task_41_focused_tests()
    verify_task_42_focused_tests()
    verify_task_43_focused_tests()
    verify_task_44_focused_tests()
    verify_task_45_focused_tests()
    verify_task_47_focused_tests()
    verify_task_48_focused_tests()
    verify_task_49_focused_tests()
    verify_task_50_focused_tests()
    verify_task_51_focused_tests()
    verify_task_52_focused_tests()
    verify_task_53_focused_tests()
    verify_task_54_focused_tests()
    verify_task_55_focused_tests()
    verify_task_57_focused_tests()
    verify_task_58_focused_tests()
    verify_task_59_focused_tests()
    verify_task_60_focused_tests()
    verify_task_61_focused_tests()
    verify_task_62_focused_tests()
    verify_task_63_focused_tests()
    verify_task_64_focused_tests()
    verify_task_65_focused_tests()
    verify_task_66_focused_tests()
    verify_task_67_focused_tests()
    verify_task_68_focused_tests()
    verify_task_69_focused_tests()
    verify_task_70_focused_tests()
    verify_task_71_focused_tests()
    verify_task_72_focused_tests()
    verify_task_73_focused_tests()
    verify_task_74_focused_tests()
    verify_task_75_focused_tests()
    verify_task_76_focused_tests()
    verify_task_77_focused_tests()
    verify_task_78_focused_tests()
    verify_task_79_focused_tests()
    verify_task_80_focused_tests()
    verify_task_81_focused_tests()
    verify_task_82_focused_tests()
    verify_task_83_focused_tests()
    verify_task_84_focused_tests()
    verify_task_85_focused_tests()
    verify_task_86_focused_tests()
    verify_task_87_focused_tests()
    verify_task_88_focused_tests()
    verify_task_89_focused_tests()
    verify_task_90_focused_tests()
    verify_task_91_focused_tests()
    verify_task_92_focused_tests()
    verify_task_93_focused_tests()
    verify_task_94_focused_tests()
    verify_task_95_focused_tests()
    verify_task_96_focused_tests()
    verify_task_97_focused_tests()
    verify_task_98_focused_tests()
    verify_task_99_focused_tests()
    verify_task_101_focused_tests()
    verify_task_102_focused_tests()
    verify_task_103_focused_tests()
    verify_task_104_focused_tests()
    verify_task_105_focused_tests()
    verify_task_106_focused_tests()
    verify_task_107_focused_tests()
    verify_task_108_focused_tests()
    verify_task_109_focused_tests()
    verify_task_110_focused_tests()
    verify_task_111_focused_tests()
    verify_task_112_focused_tests()
    verify_task_113_focused_tests()
    verify_task_114_focused_tests()
    verify_task_115_focused_tests()
    verify_task_116_focused_tests()
    verify_task_117_focused_tests()
    verify_task_118_focused_tests()
    verify_task_119_focused_tests()
    verify_task_120_focused_tests()
    verify_task_121_focused_tests()
    verify_task_122_focused_tests()
    verify_task_123_focused_tests()
    verify_task_124_focused_tests()
    verify_task_125_focused_tests()
    verify_task_126_focused_tests()
    verify_task_127_focused_tests()
    verify_task_128_focused_tests()
    verify_task_129_focused_tests()
    verify_task_130_focused_tests()
    verify_task_131_focused_tests()
    verify_task_132_focused_tests()
    verify_task_133_focused_tests()
    verify_task_134_focused_tests()
    verify_task_137_focused_tests()
    verify_task_138_focused_tests()
    verify_task_139_focused_tests()
    verify_task_140_focused_tests()
    verify_task_141_focused_tests()
    verify_task_142_focused_tests()
    verify_task_143_focused_tests()
    verify_task_144_focused_tests()
    verify_task_145_focused_tests()
    verify_task_146_focused_tests()
    verify_task_147_focused_tests()
    verify_task_148_focused_tests()
    verify_task_149_focused_tests()
    verify_task_150_focused_tests()
    verify_task_151_focused_tests()
    classify(records, task_11_verified=True, task_12_verified=True, task_13_verified=True, task_14_verified=True, task_15_verified=True, task_16_verified=True, task_17_verified=True, task_18_verified=True, task_21_verified=True, task_22_verified=True, task_23_verified=True, task_25_verified=True, task_26_verified=True, task_27_verified=True, task_28_verified=True, task_29_verified=True, task_30_verified=task_30_remote_report_is_verified(), task_32_verified=True, task_33_verified=True, task_35_verified=True, task_36_verified=True, task_37_verified=True, task_38_verified=True, task_39_verified=True, task_40_verified=True, task_41_verified=True, task_42_verified=True, task_43_verified=True, task_44_verified=True, task_45_verified=True, task_47_verified=True, task_48_verified=True, task_49_verified=True, task_50_verified=True, task_51_verified=True, task_52_verified=True, task_53_verified=True, task_54_verified=True, task_55_verified=True, task_57_verified=True, task_58_verified=True, task_59_verified=True, task_60_verified=True, task_61_verified=True, task_62_verified=True, task_63_verified=True, task_64_verified=True, task_65_verified=True, task_66_verified=True, task_67_verified=True, task_68_verified=task_68_record_is_verified(), task_69_verified=task_69_record_is_verified(), task_70_verified=task_70_record_is_verified(), task_71_verified=task_71_record_is_verified(), task_72_verified=task_72_record_is_verified(), task_73_verified=task_73_record_is_verified(), task_74_verified=task_74_record_is_verified(), task_75_verified=task_75_record_is_verified(), task_76_verified=task_76_record_is_verified(), task_77_verified=task_77_record_is_verified(), task_78_verified=task_78_record_is_verified(), task_79_verified=task_79_record_is_verified(), task_80_verified=task_80_record_is_verified(), task_81_verified=task_81_record_is_verified(), task_82_verified=task_82_record_is_verified(), task_83_verified=task_83_record_is_verified(), task_84_verified=task_84_record_is_verified(), task_85_verified=task_85_record_is_verified(), task_86_verified=task_86_record_is_verified(), task_87_verified=task_87_record_is_verified(), task_88_verified=task_88_record_is_verified(), task_89_verified=task_89_record_is_verified(), task_90_verified=task_90_record_is_verified(), task_91_verified=task_91_record_is_verified(), task_92_verified=task_92_record_is_verified(), task_93_verified=task_93_record_is_verified(), task_94_verified=task_94_record_is_verified(), task_95_verified=task_95_record_is_verified(), task_96_verified=task_96_record_is_verified(), task_97_verified=task_97_record_is_verified(), task_98_verified=task_98_record_is_verified(), task_99_verified=task_99_record_is_verified(), task_101_verified=task_101_record_is_verified(), task_102_verified=task_102_record_is_verified(), task_103_verified=task_103_record_is_verified(), task_104_verified=task_104_record_is_verified(), task_105_verified=task_105_record_is_verified(), task_106_verified=task_106_record_is_verified(), task_107_verified=task_107_record_is_verified(), task_108_verified=task_108_record_is_verified(), task_109_verified=task_109_record_is_verified(), task_110_verified=task_110_record_is_verified())
    document = {
        "schema": "arc-global-task-audit-v2",
        "generated_on": "2026-11-30",
        "source": "Arc.md Parts XXXI and XXXVI–XXXIX",
        "task_count": len(records),
        "status_vocabulary": [
            "verified",
            "implemented_not_verified",
            "partially_implemented",
            "not_started",
            "blocked",
            "deferred",
            "completed_out_of_sequence",
        ],
        "records": [records[index] for index in range(1, 771)],
    }
    OUTPUT.write_text(json.dumps(document, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT} with {len(records)} individual task records")
    board_result = subprocess.run(
        [sys.executable, "scripts/generate_project_board.py"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if board_result.returncode != 0:
        raise RuntimeError(
            "the generated project board did not synchronize with the task audit\n"
            + (board_result.stdout + board_result.stderr).strip()
        )
    print((board_result.stdout + board_result.stderr).strip())
    # Task 30 clones the repository and reruns this generator. Write the
    # classified audit and synchronized board before that clean-tree gate so
    # the clone compares current generated artifacts rather than snapshots.
    verify_task_30_focused_tests()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
