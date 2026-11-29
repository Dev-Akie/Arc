# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import argparse
import ast
import hashlib
import json
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE_ROOT = ROOT / "compiler" / "stage0" / "arc0"


def source_manifest() -> dict[str, object]:
    files: list[dict[str, str]] = []
    for path in sorted(SOURCE_ROOT.glob("*.py")):
        content = path.read_bytes()
        ast.parse(content.decode("utf-8"), filename=str(path))
        relative = path.relative_to(ROOT).as_posix()
        files.append({"path": relative, "sha256": hashlib.sha256(content).hexdigest()})
    return {
        "schema": "arc-stage0-build-manifest-v1",
        "status": "bootstrap_compiler",
        "language": "Python 3.13.17",
        "entry_point": "python -m compiler.stage0.arc0",
        "native_output": False,
        "source_files": files,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Deterministic validation of the temporary Arc Stage 0 bootstrap")
    parser.add_argument("--check", action="store_true", help="validate source syntax and print the deterministic manifest")
    args = parser.parse_args()
    if not args.check:
        parser.error("only --check is implemented; native build remains a later roadmap task")
    if sys.version_info[:2] < (3, 13):
        print("Stage 0 build check requires Python 3.13 or newer", file=sys.stderr)
        return 2
    try:
        manifest = source_manifest()
    except (OSError, UnicodeError, SyntaxError) as error:
        print(f"Stage 0 build check failed: {error}", file=sys.stderr)
        return 1
    print(json.dumps(manifest, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
