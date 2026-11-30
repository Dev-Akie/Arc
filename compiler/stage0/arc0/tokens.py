# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

from dataclasses import dataclass

from .source import SourceSpan


@dataclass(frozen=True)
class Token:
    kind: str
    lexeme: str
    span: SourceSpan
    value: object | None = None
    # Normal strings are evaluated for interpolation.  Raw strings retain
    # their source text and explicitly disable interpolation.
    interpolated: bool = True
    # Numeric metadata is retained so the parser, formatter, and later
    # fixed-width type work do not have to reconstruct the spelling from a
    # normalized Python value.  These fields are None for non-numeric tokens.
    numeric_base: int | None = None
    numeric_suffix: str | None = None

    def is_word(self, word: str) -> bool:
        return self.lexeme == word

    def describe(self) -> str:
        escaped = self.lexeme.replace("\\", "\\\\").replace("'", "\\'").replace("\n", "\\n")
        return f"{self.kind} '{escaped}' {self.span.line}:{self.span.column}"
