# SPDX-License-Identifier: Apache-2.0

"""Bounded deterministic fuzzing for the Stage 0 lexer.

The runner deliberately stays in the repository's standard-library-only test
boundary. It accepts arbitrary bytes by decoding them with replacement at the
text boundary, and it separately generates Unicode scalar values. Every case
is checked through the public SourceFile -> Lexer -> DiagnosticBag seam; an
exception, invalid span, or missing/duplicate EOF is a failure.
"""

from __future__ import annotations

import random
from collections.abc import Iterator
from typing import Any

from compiler.stage0.arc0.diagnostics import DiagnosticBag
from compiler.stage0.arc0.lexer import Lexer
from compiler.stage0.arc0.source import SourceFile, SourceSpan


REPORT_SCHEMA = "arc-task-099-lexer-fuzz-report-v1"
BYTE_ANCHORS: tuple[bytes, ...] = (
    b"",
    b"\x00",
    b"\xff\xfe\xfd\x80\x81",
    bytes(range(256)),
    b"var value = 0x2A; // bytes",
    b'\"\\u{1F642}\" \'\xe2\x98\x83\'',
    b"/* unfinished",
    b"/// documentation\nreturn;",
    b"\\\"'{}[]();,:?+-*/%<>=!&|^~",
)
UNICODE_ANCHORS: tuple[str, ...] = (
    "",
    "var value = 1;",
    "éβ🙂",
    "\x00\x01\x02\x7f",
    "\ufeff/// doc\n",
    '"é {value} \\u{1F642}"',
    "'β' r\"\\\\ { }\"",
    "/* β */ if (true) { return; }",
    "\\\"'{}[]();,:?+-*/%<>=!&|^~",
    "\r\n\n\u2028\u2029",
)


def _bounded_length(rng: random.Random, maximum: int) -> int:
    return rng.randrange(maximum + 1)


def iter_byte_inputs(seed: int, count: int, maximum: int) -> Iterator[tuple[int, bytes]]:
    """Yield deterministic arbitrary-byte cases with explicit edge anchors."""

    rng = random.Random(seed)
    for index in range(count):
        if index < len(BYTE_ANCHORS):
            yield index, BYTE_ANCHORS[index][:maximum]
            continue
        length = _bounded_length(rng, maximum)
        yield index, bytes(rng.randrange(256) for _ in range(length))


def _random_scalar(rng: random.Random) -> str:
    value = rng.randrange(0x110000)
    if 0xD800 <= value <= 0xDFFF:
        value = 0xE000 + (value - 0xD800)
    return chr(value)


def iter_unicode_inputs(seed: int, count: int, maximum: int) -> Iterator[tuple[int, str]]:
    """Yield deterministic Unicode scalar cases, including hostile controls."""

    rng = random.Random(seed)
    for index in range(count):
        if index < len(UNICODE_ANCHORS):
            yield index, UNICODE_ANCHORS[index][:maximum]
            continue
        length = _bounded_length(rng, maximum)
        yield index, "".join(_random_scalar(rng) for _ in range(length))


def _require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def _check_span(span: SourceSpan, source: SourceFile, label: str) -> None:
    _require(span.source is source, f"{label}: span source identity changed")
    _require(0 <= span.start <= span.end <= len(source.text), f"{label}: character span out of bounds")
    _require(0 <= span.start_byte <= span.end_byte <= source.byte_length, f"{label}: UTF-8 span out of bounds")
    _require(source.text[span.start:span.end] == span.lexeme, f"{label}: lexeme does not round-trip")
    _require(source.byte_offset_at(span.start) == span.start_byte, f"{label}: start byte is not a boundary")
    _require(source.byte_offset_at(span.end) == span.end_byte, f"{label}: end byte is not a boundary")
    _require(span.line >= 1 and span.column >= 1, f"{label}: invalid start line/column")
    _require(span.display_end_line >= 1 and span.display_end_column >= 1, f"{label}: invalid end line/column")


def _lex_case(text: str, label: str) -> tuple[int, int]:
    source = SourceFile(label, text)
    diagnostics = DiagnosticBag()
    tokens = Lexer(source, diagnostics).tokenize()
    _require(tokens, f"{label}: lexer returned no tokens")
    _require(tokens[-1].kind == "EOF", f"{label}: final token is not EOF")
    _require(sum(token.kind == "EOF" for token in tokens) == 1, f"{label}: EOF token count is not one")

    previous_end = 0
    for token_index, token in enumerate(tokens):
        _check_span(token.span, source, f"{label}: token {token_index}")
        _require(token.span.start >= previous_end, f"{label}: token spans moved backwards")
        previous_end = token.span.end
    for diagnostic_index, diagnostic in enumerate(diagnostics.items):
        if diagnostic.span is not None:
            _check_span(diagnostic.span, source, f"{label}: diagnostic {diagnostic_index}")
    return len(tokens), len(diagnostics.items)


def run_campaign(manifest: dict[str, Any]) -> dict[str, Any]:
    """Run the manifest-bounded campaign and return a deterministic report."""

    bounds = manifest["bounds"]
    seeds = manifest["seeds"]
    failures: list[dict[str, str]] = []
    tokens_observed = 0
    diagnostics_observed = 0
    token_spans_within_character_bounds = True
    token_spans_within_utf8_bounds = True
    diagnostic_spans_within_bounds = True
    single_eof_token = True

    for index, data in iter_byte_inputs(seeds["bytes"], bounds["byte_case_count"], bounds["max_source_length"]):
        label = f"fuzz-bytes-{index}.Arc"
        try:
            text = data.decode("utf-8", errors="replace")
            token_count, diagnostic_count = _lex_case(text, label)
        except Exception as error:  # noqa: BLE001 - every host exception is a fuzz failure.
            failures.append({"input": label, "error": f"{type(error).__name__}: {error}"})
            continue
        tokens_observed += token_count
        diagnostics_observed += diagnostic_count

    for index, text in iter_unicode_inputs(seeds["unicode"], bounds["unicode_case_count"], bounds["max_source_length"]):
        label = f"fuzz-unicode-{index}.Arc"
        try:
            token_count, diagnostic_count = _lex_case(text, label)
        except Exception as error:  # noqa: BLE001 - every host exception is a fuzz failure.
            failures.append({"input": label, "error": f"{type(error).__name__}: {error}"})
            continue
        tokens_observed += token_count
        diagnostics_observed += diagnostic_count

    # A failed case is the only way these invariants can be false: the checks
    # are performed together in _lex_case so the report never masks a failure.
    if failures:
        token_spans_within_character_bounds = False
        token_spans_within_utf8_bounds = False
        diagnostic_spans_within_bounds = False
        single_eof_token = False

    return {
        "schema": REPORT_SCHEMA,
        "seeds": {"bytes": seeds["bytes"], "unicode": seeds["unicode"]},
        "byte_cases": bounds["byte_case_count"],
        "unicode_cases": bounds["unicode_case_count"],
        "tokens_observed": tokens_observed,
        "diagnostics_observed": diagnostics_observed,
        "failures": failures,
        "invariants": {
            "token_spans_within_character_bounds": token_spans_within_character_bounds,
            "token_spans_within_utf8_bounds": token_spans_within_utf8_bounds,
            "diagnostic_spans_within_bounds": diagnostic_spans_within_bounds,
            "single_eof_token": single_eof_token,
        },
        "all_cases_passed": not failures,
    }
