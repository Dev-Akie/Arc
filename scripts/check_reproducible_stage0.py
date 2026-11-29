# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def run(command: list[str], cwd: Path, env=None) -> subprocess.CompletedProcess[str]:
    return subprocess.run(command, cwd=cwd, env=env, text=True, capture_output=True, check=False)


def main() -> int:
    command = [sys.executable, "scripts/build_stage0.py", "--check"]
    first = run(command, ROOT)
    if first.returncode != 0:
        print(first.stderr, file=sys.stderr, end="")
        return first.returncode

    with tempfile.TemporaryDirectory(prefix="arc-stage0-clean-") as temporary:
        clean_root = Path(temporary) / "Arc"
        shutil.copytree(
            ROOT,
            clean_root,
            ignore=shutil.ignore_patterns(".git", "__pycache__", "*.pyc"),
        )
        second = run(command, clean_root)
        if second.returncode != 0:
            print(second.stderr, file=sys.stderr, end="")
            return second.returncode
        environment = os.environ.copy()
        environment["ARC_REPRODUCIBLE_CHECK"] = "1"
        tests = run([sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"], clean_root, environment)
        if tests.returncode != 0:
            print(tests.stdout, file=sys.stderr, end="")
            print(tests.stderr, file=sys.stderr, end="")
            return tests.returncode

    report = {
        "schema": "arc-stage0-reproducibility-report-v1",
        "clean_copy": True,
        "manifest_match": first.stdout == second.stdout,
        "tests_passed": True,
    }
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if report["manifest_match"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
