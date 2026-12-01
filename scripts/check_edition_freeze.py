# SPDX-License-Identifier: Apache-2.0

"""Validate the frozen Arc 0.1 language-edition boundary.

The checker is a repository/CI gate. It does not parse or execute Arc source;
it rejects a changed authoritative grammar or policy file until the edition
manifest and its reviewed decision record are deliberately updated.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
MANIFEST_RELATIVE = Path("spec/arc-0.1-edition.json")


def canonical_bytes(path: Path) -> bytes:
    """Normalize checkout line endings without changing source content."""
    return path.read_bytes().replace(b"\r\n", b"\n").replace(b"\r", b"\n")


def digest(path: Path) -> str:
    return hashlib.sha256(canonical_bytes(path)).hexdigest()


def load_manifest(root: Path) -> tuple[dict[str, Any] | None, list[str]]:
    path = root / MANIFEST_RELATIVE
    if not path.is_file():
        return None, [f"ARC_EDITION_UNREVIEWED: missing {MANIFEST_RELATIVE.as_posix()}"]
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        return None, [f"ARC_EDITION_UNREVIEWED: invalid edition manifest: {error}"]
    if not isinstance(data, dict):
        return None, ["ARC_EDITION_UNREVIEWED: edition manifest must be an object"]
    return data, []


def validate(root: Path) -> list[str]:
    manifest, errors = load_manifest(root)
    if manifest is None:
        return errors

    required_values = {
        "schema": "arc-language-edition-freeze-v1",
        "task": 73,
        "edition": "Arc 0.1",
        "definition": "Freeze the Arc 0.1 language edition and reject unreviewed syntax additions until the first conformance suite passes.",
        "freeze_state": "frozen_until_first_conformance_suite_passes",
    }
    for key, expected in required_values.items():
        if manifest.get(key) != expected:
            errors.append(f"ARC_EDITION_UNREVIEWED: manifest {key!r} is not {expected!r}")

    policy = manifest.get("syntax_addition_policy")
    if not isinstance(policy, dict) or policy.get("reject_unreviewed") is not True:
        errors.append("ARC_EDITION_UNREVIEWED: syntax-addition rejection is not enabled")
    elif policy.get("unreviewed_additions") != []:
        errors.append("ARC_EDITION_UNREVIEWED: manifest contains unreviewed syntax additions")
    if not isinstance(policy, dict) or not policy.get("required_review_steps"):
        errors.append("ARC_EDITION_UNREVIEWED: required syntax-review steps are absent")

    conformance = manifest.get("conformance_suite")
    if not isinstance(conformance, dict) or conformance.get("status") != "not_yet_passed":
        errors.append("ARC_EDITION_UNREVIEWED: first conformance-suite state is not explicitly pending")

    authoritative_files = manifest.get("authoritative_files")
    if not isinstance(authoritative_files, dict) or not authoritative_files:
        errors.append("ARC_EDITION_UNREVIEWED: authoritative file digest map is absent")
        authoritative_files = {}
    for relative, expected_digest in authoritative_files.items():
        if not isinstance(relative, str) or not isinstance(expected_digest, str):
            errors.append("ARC_EDITION_UNREVIEWED: authoritative file digest entry is malformed")
            continue
        path = root / relative
        if not path.is_file():
            errors.append(f"ARC_EDITION_UNREVIEWED: authoritative file is missing: {relative}")
            continue
        actual_digest = digest(path)
        if actual_digest != expected_digest:
            errors.append(
                f"ARC_EDITION_UNREVIEWED: reviewed file changed: {relative} "
                f"(expected {expected_digest}, found {actual_digest})"
            )

    review_record = manifest.get("review_record")
    if not isinstance(review_record, str):
        errors.append("ARC_EDITION_UNREVIEWED: review_record is absent")
    else:
        review_path = root / review_record
        if not review_path.is_file():
            errors.append(f"ARC_EDITION_UNREVIEWED: review record is missing: {review_record}")
        else:
            review_text = review_path.read_text(encoding="utf-8")
            for required_text in (
                "Global Task 73",
                "No unreviewed syntax additions",
                "first conformance suite",
            ):
                if required_text not in review_text:
                    errors.append(
                        f"ARC_EDITION_UNREVIEWED: review record lacks {required_text!r}"
                    )
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check the frozen Arc 0.1 edition boundary")
    parser.add_argument("--root", type=Path, default=ROOT, help="repository root to validate")
    args = parser.parse_args(argv)
    root = args.root.resolve()
    errors = validate(root)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    manifest = json.loads((root / MANIFEST_RELATIVE).read_text(encoding="utf-8"))
    print(
        "verified arc-edition-freeze-v1 "
        f"edition={manifest['edition']} files={len(manifest['authoritative_files'])} "
        f"conformance={manifest['conformance_suite']['status']}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
