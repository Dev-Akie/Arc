# SPDX-License-Identifier: Apache-2.0

"""Build-test the temporary Stage 0 entry point from a clean Git checkout."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]


def run(command: list[str], cwd: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(command, cwd=cwd, text=True, capture_output=True, check=False)


def origin_url() -> str:
    result = run(["git", "config", "--get", "remote.origin.url"], ROOT)
    if result.returncode != 0 or not result.stdout.strip():
        raise RuntimeError("the source repository has no configured origin URL")
    return result.stdout.strip()


def clone(source: Path | None, remote: str | None, branch: str, destination: Path) -> tuple[str, str]:
    if source is not None:
        reference = str(source.resolve())
        command = [
            "git",
            "clone",
            "--no-local",
            "--depth",
            "1",
            "--single-branch",
            "--branch",
            branch,
            reference,
            str(destination),
        ]
        mode = "local_git_clone"
    else:
        reference = remote or origin_url()
        command = [
            "git",
            "clone",
            "--depth",
            "1",
            "--single-branch",
            "--branch",
            branch,
            reference,
            str(destination),
        ]
        mode = "remote_git_clone"
    result = run(command, ROOT)
    if result.returncode != 0:
        details = (result.stdout + result.stderr).strip()
        raise RuntimeError(f"git clone failed: {details}")
    return mode, reference


def clean_tree(root: Path) -> tuple[bool, list[str]]:
    status = run(["git", "status", "--porcelain", "--untracked-files=all"], root)
    hidden = run(["git", "ls-files", "--others", "--exclude-standard"], root)
    files = [line for line in hidden.stdout.splitlines() if line.strip()]
    return status.returncode == 0 and not status.stdout.strip() and not files, files


def parse_manifest(result: subprocess.CompletedProcess[str]) -> dict[str, Any]:
    if result.returncode != 0:
        return {}
    try:
        parsed = json.loads(result.stdout)
    except json.JSONDecodeError:
        return {}
    return parsed if isinstance(parsed, dict) else {}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, help="clone from a local Git repository")
    parser.add_argument("--remote", help="clone from this remote URL instead of origin")
    parser.add_argument("--branch", default="main", help="branch to clone (default: main)")
    args = parser.parse_args()
    if args.source is not None and args.remote is not None:
        parser.error("--source and --remote are mutually exclusive")

    with tempfile.TemporaryDirectory(prefix="arc-stage0-checkout-") as temporary:
        destination = Path(temporary) / "Arc"
        try:
            mode, reference = clone(args.source, args.remote, args.branch, destination)
        except RuntimeError as error:
            print(json.dumps({"schema": "arc-stage0-clean-checkout-build-v1", "error": str(error)}))
            return 1

        clean_checkout, initial_hidden = clean_tree(destination)
        revision_result = run(["git", "rev-parse", "HEAD"], destination)
        revision = revision_result.stdout.strip()

        build_command = [sys.executable, "scripts/build_stage0.py", "--check"]
        first_build = run(build_command, destination)
        second_build = run(build_command, destination)
        manifest = parse_manifest(first_build)
        manifest_match = (
            first_build.returncode == 0
            and second_build.returncode == 0
            and first_build.stdout == second_build.stdout
            and bool(manifest)
        )
        build_check_passed = (
            first_build.returncode == 0
            and second_build.returncode == 0
            and manifest.get("schema") == "arc-stage0-build-manifest-v1"
            and manifest.get("status") == "bootstrap_compiler"
            and manifest.get("entry_point") == "python -m compiler.stage0.arc0"
            and manifest.get("native_output") is False
        )

        version = run([sys.executable, "-m", "compiler.stage0.arc0", "version"], destination)
        stage0_executable_passed = (
            version.returncode == 0
            and "arc-seed 0.1.0-stage0" in version.stdout
            and "status: bootstrap_compiler" in version.stdout
            and "native backend: unavailable" in version.stdout
        )
        sample = run(
            [sys.executable, "-m", "compiler.stage0.arc0", "check", "examples/hello/Main.Arc"],
            destination,
        )
        sample_check_passed = sample.returncode == 0 and "ok examples/hello/Main.Arc" in sample.stdout
        clean_after, final_hidden = clean_tree(destination)
        hidden_local_files = sorted(set(initial_hidden + final_hidden))

        report = {
            "schema": "arc-stage0-clean-checkout-build-v1",
            "branch": args.branch,
            "clone_mode": mode,
            "clone_reference": reference,
            "revision": revision,
            "clean_checkout": clean_checkout,
            "build_check_passed": build_check_passed,
            "manifest_match": manifest_match,
            "stage0_executable_passed": stage0_executable_passed,
            "sample_check_passed": sample_check_passed,
            "clean_tree_after_checks": clean_after,
            "hidden_local_files": hidden_local_files,
            "manifest": manifest,
        }
        print(json.dumps(report, indent=2, sort_keys=True))
        return 0 if all(
            (
                report["clean_checkout"],
                report["build_check_passed"],
                report["manifest_match"],
                report["stage0_executable_passed"],
                report["sample_check_passed"],
                report["clean_tree_after_checks"],
                not report["hidden_local_files"],
            )
        ) else 1


if __name__ == "__main__":
    raise SystemExit(main())
