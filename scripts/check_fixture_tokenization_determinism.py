# SPDX-License-Identifier: Apache-2.0

"""Verify deterministic tokenization of Arc's complete fixture corpus.

This gate deliberately stops at the Stage 0 lexer.  It does not compile,
evaluate, lower, or generate native code.  Each fixture is loaded through the
canonical source-file policy, lexed twice with fresh source/diagnostic objects,
and compared using the existing ``arc-token-stream-v1`` serializer plus the
stable diagnostic JSON representation.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
if str(REPOSITORY_ROOT) not in sys.path:
    sys.path.insert(0, str(REPOSITORY_ROOT))

from compiler.stage0.arc0.diagnostics import DiagnosticBag
from compiler.stage0.arc0.lexer import Lexer
from compiler.stage0.arc0.snapshots import token_stream_snapshot
from compiler.stage0.arc0.source import SourceFile, SourceLoadError, load_source_file


SCHEMA = "arc-task-101-tokenization-determinism-report-v1"


@dataclass(frozen=True)
class FixturePath:
    kind: str
    relative_path: str


def discover_fixture_paths(root: Path, manifest: dict[str, Any]) -> list[FixturePath]:
    """Return the complete valid/invalid corpus in canonical path order."""

    roots = manifest["corpus"]["roots"]
    discovered: list[FixturePath] = []
    for kind in ("valid", "invalid"):
        corpus_root = root / Path(roots[kind])
        for path in corpus_root.rglob("*.Arc"):
            if not path.is_file():
                continue
            discovered.append(FixturePath(kind, path.relative_to(root).as_posix()))

    discovered.sort(key=lambda item: item.relative_path)
    if len({item.relative_path for item in discovered}) != len(discovered):
        raise ValueError("fixture corpus contains duplicate relative paths")

    expected_counts = manifest["corpus"]["counts"]
    actual_counts = {
        "valid": sum(item.kind == "valid" for item in discovered),
        "invalid": sum(item.kind == "invalid" for item in discovered),
    }
    actual_counts["total"] = len(discovered)
    if actual_counts != expected_counts:
        raise ValueError(f"fixture corpus counts changed: expected {expected_counts}, got {actual_counts}")
    return discovered


def _canonical_source(root: Path, relative_path: str) -> SourceFile:
    """Load with Arc's policy while giving snapshots a portable source identity."""

    loaded = load_source_file(root / Path(relative_path))
    return SourceFile(relative_path, loaded.text)


def _span_within_source(span: Any, source: SourceFile) -> bool:
    return (
        span.source is source
        and 0 <= span.start <= span.end <= len(source.text)
        and 0 <= span.start_byte_offset <= span.end_byte_offset <= source.byte_length
    )


def _lex_once(root: Path, relative_path: str) -> tuple[SourceFile, list[Any], DiagnosticBag]:
    source = _canonical_source(root, relative_path)
    diagnostics = DiagnosticBag()
    tokens = Lexer(source, diagnostics).tokenize()
    return source, tokens, diagnostics


def _digest_record(
    digest: hashlib._Hash,
    *,
    kind: str,
    relative_path: str,
    token_snapshot: str,
    diagnostics_json: str,
) -> None:
    record = json.dumps(
        {
            "diagnostics": diagnostics_json,
            "kind": kind,
            "path": relative_path,
            "tokens": token_snapshot,
        },
        ensure_ascii=False,
        separators=(",", ":"),
        sort_keys=True,
    ).encode("utf-8")
    digest.update(len(record).to_bytes(8, "big"))
    digest.update(record)


def run_corpus(root: Path, manifest: dict[str, Any]) -> dict[str, Any]:
    """Run the two-pass deterministic lexer check and return a stable report."""

    fixtures = discover_fixture_paths(root, manifest)
    combined_digest = hashlib.sha256()
    token_digest = hashlib.sha256()
    diagnostic_digest = hashlib.sha256()
    mismatches: list[dict[str, str]] = []
    invariant_failures: list[str] = []
    source_load_failures: list[dict[str, str]] = []
    token_count = 0
    diagnostic_count = 0

    for fixture in fixtures:
        try:
            first_source, first_tokens, first_diagnostics = _lex_once(root, fixture.relative_path)
            second_source, second_tokens, second_diagnostics = _lex_once(root, fixture.relative_path)
        except SourceLoadError as error:
            source_load_failures.append(
                {"path": fixture.relative_path, "code": error.code, "message": error.message}
            )
            continue
        except Exception as error:  # noqa: BLE001 - a host exception is a determinism failure.
            source_load_failures.append(
                {
                    "path": fixture.relative_path,
                    "code": "HOST_EXCEPTION",
                    "message": f"{type(error).__name__}: {error}",
                }
            )
            continue

        first_tokens_json = token_stream_snapshot(first_source, first_tokens)
        second_tokens_json = token_stream_snapshot(second_source, second_tokens)
        first_diagnostics_json = first_diagnostics.as_json()
        second_diagnostics_json = second_diagnostics.as_json()
        if first_tokens_json != second_tokens_json:
            mismatches.append({"path": fixture.relative_path, "stream": "tokens"})
        if first_diagnostics_json != second_diagnostics_json:
            mismatches.append({"path": fixture.relative_path, "stream": "diagnostics"})

        eof_ok = (
            bool(first_tokens)
            and first_tokens[-1].kind == "EOF"
            and sum(token.kind == "EOF" for token in first_tokens) == 1
            and bool(second_tokens)
            and second_tokens[-1].kind == "EOF"
            and sum(token.kind == "EOF" for token in second_tokens) == 1
        )
        if not eof_ok:
            invariant_failures.append(f"{fixture.relative_path}: EOF invariant")

        for label, source, tokens, diagnostics in (
            ("first", first_source, first_tokens, first_diagnostics),
            ("second", second_source, second_tokens, second_diagnostics),
        ):
            if not all(_span_within_source(token.span, source) for token in tokens):
                invariant_failures.append(f"{fixture.relative_path}: {label} token span bounds")
            if not all(
                diagnostic.span is None or _span_within_source(diagnostic.span, source)
                for diagnostic in diagnostics.items
            ):
                invariant_failures.append(f"{fixture.relative_path}: {label} diagnostic span bounds")

        token_count += len(first_tokens)
        diagnostic_count += len(first_diagnostics.items)
        _digest_record(
            combined_digest,
            kind=fixture.kind,
            relative_path=fixture.relative_path,
            token_snapshot=first_tokens_json,
            diagnostics_json=first_diagnostics_json,
        )
        _digest_record(
            token_digest,
            kind=fixture.kind,
            relative_path=fixture.relative_path,
            token_snapshot=first_tokens_json,
            diagnostics_json="",
        )
        _digest_record(
            diagnostic_digest,
            kind=fixture.kind,
            relative_path=fixture.relative_path,
            token_snapshot="",
            diagnostics_json=first_diagnostics_json,
        )

    all_deterministic = not mismatches and not invariant_failures and not source_load_failures
    return {
        "schema": SCHEMA,
        "scope": "lexer tokenization and diagnostics only",
        "fixture_count": len(fixtures),
        "valid_fixture_count": sum(item.kind == "valid" for item in fixtures),
        "invalid_fixture_count": sum(item.kind == "invalid" for item in fixtures),
        "token_count": token_count,
        "diagnostic_count": diagnostic_count,
        "source_load_failures": source_load_failures,
        "mismatches": mismatches,
        "invariant_failures": invariant_failures,
        "all_deterministic": all_deterministic,
        "all_eof_invariants_passed": not any("EOF invariant" in item for item in invariant_failures),
        "all_source_spans_within_bounds": not any("span bounds" in item for item in invariant_failures),
        "digests": {
            "combined_sha256": combined_digest.hexdigest(),
            "token_stream_sha256": token_digest.hexdigest(),
            "diagnostic_stream_sha256": diagnostic_digest.hexdigest(),
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Check deterministic tokenization of Arc fixture corpus")
    parser.add_argument(
        "--manifest",
        type=Path,
        default=Path("docs/task-101-tokenization-determinism.json"),
        help="path to the Task 101 manifest relative to the repository root",
    )
    args = parser.parse_args()
    root = REPOSITORY_ROOT
    manifest = json.loads((root / args.manifest).read_text(encoding="utf-8"))
    report = run_corpus(root, manifest)
    expected = manifest["expected"]
    report["expected_digest_match"] = report["digests"]["combined_sha256"] == expected["combined_sha256"]
    report["all_checks_passed"] = report["all_deterministic"] and report["expected_digest_match"]
    print(json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True))
    return 0 if report["all_checks_passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
