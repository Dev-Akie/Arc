# SPDX-License-Identifier: Apache-2.0

"""Deterministic token-stream serialization for lexer golden tests."""

from __future__ import annotations

import json
from collections.abc import Iterable
from typing import Any

from .source import SourceFile
from .tokens import Token


SNAPSHOT_SCHEMA = "arc-token-stream-v1"


def _json_value(value: object | None) -> Any:
    """Return a JSON-compatible token value without lossy stringification."""

    if value is None or isinstance(value, (bool, int, float, str)):
        return value
    raise TypeError(f"token value is not JSON-compatible: {type(value).__name__}")


def _token_data(token: Token) -> dict[str, Any]:
    span = token.span
    return {
        "interpolated": token.interpolated,
        "kind": str(token.kind),
        "lexeme": token.lexeme,
        "numeric_base": token.numeric_base,
        "numeric_suffix": token.numeric_suffix,
        "span": {
            "column": span.column,
            "end": span.end,
            "end_byte": span.end_byte_offset,
            "end_column": span.display_end_column,
            "end_line": span.display_end_line,
            "line": span.line,
            "start": span.start,
            "start_byte": span.start_byte_offset,
        },
        "value": _json_value(token.value),
    }


def token_stream_snapshot(source: SourceFile, tokens: Iterable[Token]) -> str:
    """Serialize *tokens* into the canonical Arc token-stream snapshot format.

    The source identity is included so a golden file cannot silently compare
    tokens produced for a different fixture. Token spans and lexer metadata
    are retained exactly; JSON key ordering, indentation, Unicode handling,
    and the final newline are fixed for stable diffs and reproducible output.
    """

    token_list = list(tokens)
    for token in token_list:
        if token.span.source is not source:
            raise ValueError("every token span must refer to the supplied source")
    payload = {
        "schema": SNAPSHOT_SCHEMA,
        "source": source.identity,
        "tokens": [_token_data(token) for token in token_list],
    }
    return json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
