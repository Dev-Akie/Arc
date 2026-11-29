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

    def is_word(self, word: str) -> bool:
        return self.lexeme == word

    def describe(self) -> str:
        escaped = self.lexeme.replace("\\", "\\\\").replace("'", "\\'").replace("\n", "\\n")
        return f"{self.kind} '{escaped}' {self.span.line}:{self.span.column}"
