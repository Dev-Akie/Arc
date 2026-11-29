# SPDX-License-Identifier: Apache-2.0

"""Check repository-local Markdown links without requiring network access."""

from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote


ROOT = Path(__file__).resolve().parents[1]
MARKDOWN_LINK = re.compile(r"\[[^\]]+\]\((?:<([^>]+)>|([^)]*))\)")
LINE_SUFFIX = re.compile(r"^(.*?):\d+(?::\d+)?$")
IGNORED_SCHEMES = ("http://", "https://", "mailto:", "ftp:")


def markdown_files() -> list[Path]:
    return sorted(
        path
        for path in ROOT.rglob("*.md")
        if ".git" not in path.parts
    )


def local_link_target(raw_target: str) -> str | None:
    target = raw_target.strip()
    if not target or target.startswith("#") or target.startswith(IGNORED_SCHEMES):
        return None
    if target.startswith("<") and target.endswith(">"):
        target = target[1:-1]
    # Markdown permits an optional title after the destination.
    target = target.split(None, 1)[0]
    target = unquote(target.split("#", 1)[0].split("?", 1)[0])
    # Historical audit records link to the Git metadata directory as a commit
    # provenance marker. A clean contributor copy intentionally has no .git
    # directory, so this metadata reference is outside the documentation gate.
    if target == ".git" or target.endswith("/.git"):
        return None
    # Project evidence links may include a one-based source line suffix, such
    # as Arc.md:7921. It is metadata, not part of the filesystem path.
    match = LINE_SUFFIX.match(target)
    return match.group(1) if match else target


def check_documentation_links() -> tuple[list[str], int, int]:
    errors: list[str] = []
    file_count = 0
    link_count = 0
    for source in markdown_files():
        file_count += 1
        text = source.read_text(encoding="utf-8")
        for match in MARKDOWN_LINK.finditer(text):
            target = local_link_target(match.group(1) or match.group(2) or "")
            if target is None:
                continue
            link_count += 1
            candidate = (source.parent / target).resolve()
            try:
                candidate.relative_to(ROOT)
            except ValueError:
                errors.append(f"{source.relative_to(ROOT)}: link escapes repository: {target}")
                continue
            if not candidate.exists():
                errors.append(f"{source.relative_to(ROOT)}: missing local link: {target}")
    return errors, file_count, link_count


def main() -> int:
    errors, file_count, link_count = check_documentation_links()
    if errors:
        for error in errors:
            print(error, file=sys.stderr)
        print(
            f"documentation_links: checked={file_count} local_links={link_count} "
            f"errors={len(errors)}",
            file=sys.stderr,
        )
        return 1
    print(f"documentation_links: checked={file_count} local_links={link_count} errors=0")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
