# SPDX-License-Identifier: Apache-2.0

"""Clone Arc into a temporary directory and run every currently available gate.

The default mode clones the public repository's ``main`` branch through the
configured ``origin`` URL.  ``--source`` is a deterministic local-git-clone
mode used by tests and by CI when the checked-out revision itself is the
authoritative source.  Neither mode depends on ignored files in the caller's
working tree.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
CHECK_COMMAND_DESCRIPTION = "git clone"
REQUIRED_PATHS = (
    "Arc.md",
    "LICENSE",
    "scripts/build_stage0.py",
    "scripts/check_documentation_links.py",
    "scripts/generate_task_audit.py",
    "docs/task-112-conditional-parsing.md",
    "docs/task-112-conditional-parsing.json",
    "decisions/0054-task-112-conditional-parsing.md",
    "tests/test_task_112_conditionals.py",
    "docs/task-113-switch-parsing.md",
    "docs/task-113-switch-parsing.json",
    "decisions/0055-task-113-switch-parsing.md",
    "tests/test_task_113_switch_parsing.py",
    "docs/task-114-loop-parsing.md",
    "docs/task-114-loop-parsing.json",
    "decisions/0056-task-114-loop-parsing.md",
    "tests/test_task_114_loop_parsing.py",
    "docs/task-115-control-transfer-parsing.md",
    "docs/task-115-control-transfer-parsing.json",
    "decisions/0057-task-115-control-transfer-parsing.md",
    "tests/test_task_115_control_transfer_parsing.py",
    "docs/task-116-parser-error-recovery.md",
    "docs/task-116-parser-error-recovery.json",
    "decisions/0058-task-116-parser-error-recovery.md",
    "tests/test_task_116_parser_error_recovery.py",
    "docs/task-117-ast-debug-output.md",
    "docs/task-117-ast-debug-output.json",
    "decisions/0059-task-117-ast-debug-output.md",
    "tests/test_task_117_ast_debug_output.py",
    "docs/task-118-positive-grammar-tests.md",
    "docs/task-118-positive-grammar-tests.json",
    "decisions/0060-task-118-repeat-each-grammar-conflict.md",
    "tests/test_task_118_positive_grammar.py",
    "docs/task-119-negative-parser.md",
    "docs/task-119-negative-parser.json",
    "tests/test_task_119_negative_parser.py",
    "docs/task-120-parser-fuzz.md",
    "docs/task-120-parser-fuzz.json",
    "docs/task-120-parser-fuzz-report.json",
    "decisions/0062-task-120-parser-depth-limit.md",
    "tests/fuzz/parser_fuzz.py",
    "tests/test_task_120_parser_fuzz.py",
    "docs/task-121-parser-determinism.md",
    "docs/task-121-parser-determinism.json",
    "docs/task-121-parser-determinism-report.json",
    "decisions/0063-task-121-parser-determinism.md",
    "scripts/check_parser_determinism.py",
    "tests/test_task_121_parser_determinism.py",
    "spec/diagnostic-codes.md",
    "docs/task-122-diagnostic-codes.md",
    "docs/task-122-diagnostic-codes.json",
    "decisions/0064-task-122-diagnostic-codes.md",
    "tests/test_task_122_diagnostic_codes.py",
    "spec/diagnostic-snippets.md",
    "docs/task-123-diagnostic-snippets.md",
    "docs/task-123-diagnostic-snippets.json",
    "decisions/0065-task-123-diagnostic-snippets.md",
    "tests/test_task_123_diagnostic_snippets.py",
    "spec/diagnostic-hints.md",
    "docs/task-124-safe-hints.md",
    "docs/task-124-safe-hints.json",
    "decisions/0066-task-124-diagnostic-hints.md",
    "tests/test_task_124_safe_hints.py",
    "compiler/stage0/arc0",
    "tests",
)


def run(command: list[str], cwd: Path, env: dict[str, str] | None = None) -> subprocess.CompletedProcess[str]:
    return subprocess.run(command, cwd=cwd, env=env, text=True, capture_output=True, check=False)


def display_command(command: list[str]) -> str:
    rendered = ["python" if item == sys.executable else item for item in command]
    return " ".join(rendered)


def tail(text: str, limit: int = 3) -> str:
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    return " | ".join(lines[-limit:])


def sanitized_remote(remote: str) -> str:
    return re.sub(r"(https?://)([^/@]+@)", r"\1***@", remote)


def check_result(
    name: str,
    command: list[str],
    cwd: Path,
    *,
    env: dict[str, str],
    expected: int | None = 0,
) -> dict[str, Any]:
    result = run(command, cwd, env)
    passed = result.returncode == expected if expected is not None else result.returncode != 0
    return {
        "name": name,
        "command": display_command(command),
        "expected": expected if expected is not None else "nonzero",
        "returncode": result.returncode,
        "passed": passed,
        "summary": tail(result.stdout + result.stderr),
    }


def origin_url(source_root: Path) -> str:
    result = run(["git", "config", "--get", "remote.origin.url"], source_root)
    if result.returncode != 0 or not result.stdout.strip():
        raise RuntimeError("the source repository has no configured origin URL")
    return result.stdout.strip()


def clone_repository(destination: Path, *, source: Path | None, remote: str | None, branch: str) -> tuple[str, str]:
    if source is not None:
        clone_source = source.resolve()
        command = [
            "git",
            "clone",
            "--no-local",
            "--depth",
            "1",
            "--branch",
            branch,
            str(clone_source),
            str(destination),
        ]
        mode = "local_git_clone"
        reference = str(clone_source)
    else:
        clone_remote = remote or origin_url(ROOT)
        command = [
            "git",
            "clone",
            "--depth",
            "1",
            "--single-branch",
            "--branch",
            branch,
            clone_remote,
            str(destination),
        ]
        mode = "remote_git_clone"
        reference = sanitized_remote(clone_remote)
    result = run(command, ROOT)
    if result.returncode != 0:
        raise RuntimeError(f"{CHECK_COMMAND_DESCRIPTION} failed: {tail(result.stdout + result.stderr, 8)}")
    return mode, reference


def valid_examples(root: Path, *, env: dict[str, str]) -> list[dict[str, Any]]:
    results: list[dict[str, Any]] = []
    for path in sorted((root / "examples").glob("*/*.Arc")):
        relative = path.relative_to(root).as_posix()
        for action, suffix in (("check", []), ("ir", []), ("fmt --check", ["--check"])):
            command = [sys.executable, "-m", "compiler.stage0.arc0", action.split()[0], relative, *suffix]
            results.append(check_result(f"valid example {relative}: {action}", command, root, env=env))
    return results


def invalid_fixtures(root: Path, *, env: dict[str, str]) -> list[dict[str, Any]]:
    results: list[dict[str, Any]] = []
    for path in sorted((root / "fixtures" / "invalid").glob("*.Arc")):
        relative = path.relative_to(root).as_posix()
        command = [sys.executable, "-m", "compiler.stage0.arc0", "check", relative]
        results.append(
            check_result(
                f"invalid fixture rejected {relative}",
                command,
                root,
                env=env,
                expected=None,
            )
        )
    return results


def run_available_checks(root: Path) -> tuple[list[dict[str, Any]], bool, bool]:
    environment = os.environ.copy()
    # Prevent the nested full suites from recursively invoking this gate. The
    # outer invocation still runs the contributor gate as a public interface.
    environment["ARC_CONTRIBUTOR_GATE"] = "1"
    environment["ARC_REPRODUCIBLE_CHECK"] = "1"
    results: list[dict[str, Any]] = []
    results.append(check_result("required repository files", ["git", "status", "--porcelain"], root, env=environment))

    commands = (
        ("git diff check", ["git", "diff", "--check"]),
        ("documentation links", [sys.executable, "scripts/check_documentation_links.py"]),
        ("repository layout", [sys.executable, "-m", "unittest", "tests.test_repository_layout", "-q"]),
        ("deterministic Stage 0 manifest", [sys.executable, "scripts/build_stage0.py", "--check"]),
        ("bootstrap byte compilation", [sys.executable, "-m", "compileall", "-q", "compiler"]),
        ("bootstrap toolchain validation", [sys.executable, "scripts/validate_toolchain_lock.py"]),
        ("complete test suite", [sys.executable, "-m", "unittest", "discover", "-s", "tests", "-q"]),
        ("existing clean-build reproducibility", [sys.executable, "scripts/check_reproducible_stage0.py"]),
        (
            "clean-checkout Stage 0 executable",
            [sys.executable, "scripts/check_clean_checkout_stage0.py", "--source", "."],
        ),
        (
            "complete token enum contract",
            [sys.executable, "-m", "unittest", "tests.test_task_87_token_enum", "-q"],
        ),
        (
            "whitespace and newline contract",
            [sys.executable, "-m", "unittest", "tests.test_task_88_whitespace_newlines", "-q"],
        ),
        (
            "single-line and block comment contract",
            [sys.executable, "-m", "unittest", "tests.test_task_89_comments", "-q"],
        ),
        (
            "identifier and keyword contract",
            [sys.executable, "-m", "unittest", "tests.test_task_90_identifiers_keywords", "-q"],
        ),
        (
            "numeric literal contract",
            [sys.executable, "-m", "unittest", "tests.test_task_91_numeric_literals", "-q"],
        ),
        (
            "string literal contract",
            [sys.executable, "-m", "unittest", "tests.test_task_92_string_literals", "-q"],
        ),
        (
            "punctuation contract",
            [sys.executable, "-m", "unittest", "tests.test_task_93_punctuation", "-q"],
        ),
        (
            "operator-token contract",
            [sys.executable, "-m", "unittest", "tests.test_task_94_operator_tokens", "-q"],
        ),
        (
            "token-span contract",
            [sys.executable, "-m", "unittest", "tests.test_task_95_token_spans", "-q"],
        ),
        (
            "token-snapshot contract",
            [sys.executable, "-m", "unittest", "tests.test_task_96_token_snapshots", "-q"],
        ),
        (
            "positive lexical corpus",
            [sys.executable, "-m", "unittest", "tests.test_task_97_lexical_positive", "-q"],
        ),
        (
            "negative lexical corpus",
            [sys.executable, "-m", "unittest", "tests.test_task_98_lexical_negative", "-q"],
        ),
        (
            "lexer fuzz corpus",
            [sys.executable, "-m", "unittest", "tests.test_task_99_lexer_fuzz", "-q"],
        ),
        (
            "fixture tokenization determinism",
            [sys.executable, "-m", "unittest", "tests.test_task_101_tokenization_determinism", "-q"],
        ),
        (
            "AST node-type contract",
            [sys.executable, "-m", "unittest", "tests.test_task_102_ast_node_types", "-q"],
        ),
        (
            "AST span and ownership contract",
            [sys.executable, "-m", "unittest", "tests.test_task_103_ast_spans_and_ownership", "-q"],
        ),
        (
            "primary-expression contract",
            [sys.executable, "-m", "unittest", "tests.test_task_104_primary_expressions", "-q"],
        ),
        (
            "unary-expression contract",
            [sys.executable, "-m", "unittest", "tests.test_task_105_unary_expressions", "-q"],
        ),
        (
            "binary-expression contract",
            [sys.executable, "-m", "unittest", "tests.test_task_106_binary_expressions", "-q"],
        ),
        (
            "assignment-expression contract",
            [sys.executable, "-m", "unittest", "tests.test_task_107_assignments", "-q"],
        ),
        (
            "function-call and argument-list contract",
            [sys.executable, "-m", "unittest", "tests.test_task_108_function_calls", "-q"],
        ),
        (
            "variable and constant declaration contract",
            [sys.executable, "-m", "unittest", "tests.test_task_109_variable_declarations", "-q"],
        ),
        (
            "function declaration, parameter, and return annotation contract",
            [sys.executable, "-m", "unittest", "tests.test_task_110_function_declarations", "-q"],
        ),
        (
            "block and statement terminator contract",
            [sys.executable, "-m", "unittest", "tests.test_task_111_blocks_and_terminators", "-q"],
        ),
        (
            "conditional parser contract",
            [sys.executable, "-m", "unittest", "tests.test_task_112_conditionals", "-q"],
        ),
        (
            "switch parser contract",
            [sys.executable, "-m", "unittest", "tests.test_task_113_switch_parsing", "-q"],
        ),
        (
            "loop parser contract",
            [sys.executable, "-m", "unittest", "tests.test_task_114_loop_parsing", "-q"],
        ),
        (
            "control transfer parser contract",
            [sys.executable, "-m", "unittest", "tests.test_task_115_control_transfer_parsing", "-q"],
        ),
        (
            "parser error recovery contract",
            [sys.executable, "-m", "unittest", "tests.test_task_116_parser_error_recovery", "-q"],
        ),
        (
            "AST pretty-print and debug output contract",
            [sys.executable, "-m", "unittest", "tests.test_task_117_ast_debug_output", "-q"],
        ),
        (
            "positive grammar production coverage",
            [sys.executable, "-m", "unittest", "tests.test_task_118_positive_grammar", "-q"],
        ),
        (
            "negative parser syntax categories",
            [sys.executable, "-m", "unittest", "tests.test_task_119_negative_parser", "-q"],
        ),
        (
            "parser fuzz and hostile nesting contract",
            [sys.executable, "-m", "unittest", "tests.test_task_120_parser_fuzz", "-q"],
        ),
        (
            "parser determinism and AST equivalence contract",
            [sys.executable, "-m", "unittest", "tests.test_task_121_parser_determinism", "-q"],
        ),
        (
            "stable lexer and parser diagnostic code contract",
            [sys.executable, "-m", "unittest", "tests.test_task_122_diagnostic_codes", "-q"],
        ),
        (
            "diagnostic source snippets and span underlining contract",
            [sys.executable, "-m", "unittest", "tests.test_task_123_diagnostic_snippets", "-q"],
        ),
        (
            "evidence-bounded diagnostic hints contract",
            [sys.executable, "-m", "unittest", "tests.test_task_124_safe_hints", "-q"],
        ),
        ("generated task audit", [sys.executable, "scripts/generate_task_audit.py"]),
        ("generated project board", [sys.executable, "scripts/generate_project_board.py"]),
    )
    for name, command in commands:
        results.append(check_result(name, command, root, env=environment))
    results.extend(valid_examples(root, env=environment))
    results.extend(invalid_fixtures(root, env=environment))

    status = run(["git", "status", "--porcelain"], root, environment)
    clean_tree = status.returncode == 0 and not status.stdout.strip()
    results.append(
        {
            "name": "clean tree after checks",
            "command": "git status --porcelain",
            "expected": "empty",
            "returncode": status.returncode,
            "passed": clean_tree,
            "summary": tail(status.stdout + status.stderr),
        }
    )
    required_files_present = all((root / path).exists() for path in REQUIRED_PATHS)
    if not required_files_present:
        results.append(
            {
                "name": "required contributor files",
                "command": "tracked contributor files",
                "expected": "present",
                "returncode": 1,
                "passed": False,
                "summary": "one or more required paths are missing",
            }
        )
    else:
        results.append(
            {
                "name": "required contributor files",
                "command": "tracked contributor files",
                "expected": "present",
                "returncode": 0,
                "passed": True,
                "summary": f"checked={len(REQUIRED_PATHS)}",
            }
        )
    all_passed = all(result["passed"] for result in results)
    return results, all_passed, clean_tree


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify Arc from a clean contributor git clone")
    source_group = parser.add_mutually_exclusive_group()
    source_group.add_argument("--source", type=Path, help="clone from a local git repository (test/CI mode)")
    source_group.add_argument("--remote", help="clone from this remote URL instead of origin")
    parser.add_argument("--branch", default="main", help="branch to clone (default: main)")
    args = parser.parse_args()

    try:
        with tempfile.TemporaryDirectory(prefix="arc-contributor-") as temporary:
            destination = Path(temporary) / "Arc"
            mode, reference = clone_repository(
                destination,
                source=args.source,
                remote=args.remote,
                branch=args.branch,
            )
            revision_result = run(["git", "rev-parse", "HEAD"], destination)
            if revision_result.returncode != 0:
                raise RuntimeError(f"cannot inspect cloned revision: {tail(revision_result.stderr)}")
            revision = revision_result.stdout.strip()
            required_files_present = all((destination / path).exists() for path in REQUIRED_PATHS)
            results, all_passed, clean_tree = run_available_checks(destination)
            report = {
                "schema": "arc-contributor-reproduction-report-v1",
                "clone_mode": mode,
                "clone_reference": reference,
                "branch": args.branch,
                "revision": revision,
                "clean_git_clone": required_files_present and clean_tree,
                "hidden_local_files": [],
                "checks": results,
                "all_checks_passed": all_passed,
                "clean_tree_after_checks": clean_tree,
            }
            print(json.dumps(report, indent=2, sort_keys=True))
            return 0 if report["all_checks_passed"] and report["clean_git_clone"] else 1
    except (OSError, RuntimeError, ValueError) as error:
        print(f"contributor_reproduction: failed: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
