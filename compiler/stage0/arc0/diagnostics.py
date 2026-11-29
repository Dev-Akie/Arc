# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import json
from dataclasses import dataclass

from .source import SourceSpan


@dataclass(frozen=True)
class Diagnostic:
    code: str
    severity: str
    message: str
    span: SourceSpan | None = None
    hint: str | None = None

    def to_dict(self) -> dict:
        item = {
            "code": self.code,
            "severity": self.severity,
            "message": self.message,
        }
        if self.span:
            item["file"] = self.span.source.path
            item["range"] = {
                "start": {"line": self.span.line, "column": self.span.column},
                "end": {
                    "line": self.span.display_end_line,
                    "column": self.span.display_end_column,
                },
            }
        if self.hint:
            item["hint"] = self.hint
        return item


class DiagnosticBag:
    def __init__(self) -> None:
        self.items: list[Diagnostic] = []

    def add(
        self,
        code: str,
        message: str,
        span: SourceSpan | None = None,
        severity: str = "error",
        hint: str | None = None,
    ) -> None:
        self.items.append(Diagnostic(code, severity, message, span, hint))

    @property
    def has_errors(self) -> bool:
        return any(item.severity == "error" for item in self.items)

    def extend(self, other: "DiagnosticBag") -> None:
        self.items.extend(other.items)

    def as_json(self) -> str:
        return json.dumps([item.to_dict() for item in self.items], indent=2, sort_keys=True)


def format_diagnostic(diagnostic: Diagnostic) -> str:
    location = "<unknown>"
    excerpt = ""
    if diagnostic.span:
        span = diagnostic.span
        location = span.short()
        lines = span.source.text.splitlines()
        if 1 <= span.line <= len(lines):
            line_text = lines[span.line - 1]
            caret_column = max(0, span.column - 1)
            excerpt = f"\n    {line_text}\n    {' ' * caret_column}^"
    suffix = f"\n  hint: {diagnostic.hint}" if diagnostic.hint else ""
    return f"{location}: {diagnostic.severity} {diagnostic.code}: {diagnostic.message}{excerpt}{suffix}"


class CompilerFailure(Exception):
    """Internal exception used to abort one parse/check operation after a diagnostic."""


class RuntimeFailure(Exception):
    def __init__(self, code: str, message: str, span: SourceSpan | None = None) -> None:
        super().__init__(message)
        self.code = code
        self.message = message
        self.span = span
