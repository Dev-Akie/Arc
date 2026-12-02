# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from enum import Enum

from .source import SourceSpan


EDITOR_DIAGNOSTICS_SCHEMA = "arc-editor-diagnostics-v1"


class DiagnosticCategory(str, Enum):
    """Stable top-level classification for an Arc diagnostic."""

    SOURCE = "source"
    LEXICAL = "lexical"
    SYNTAX = "syntax"
    SEMANTIC = "semantic"
    RUNTIME = "runtime"
    COMPILER = "compiler"
    INTERNAL = "internal"


class DiagnosticSeverity(str, Enum):
    """Stable severity vocabulary shared by text and JSON diagnostics."""

    ERROR = "error"
    WARNING = "warning"
    NOTE = "note"
    HELP = "help"


@dataclass(frozen=True)
class ErrorCode:
    """Validated diagnostic-code metadata."""

    code: str
    category: DiagnosticCategory
    default_severity: DiagnosticSeverity = DiagnosticSeverity.ERROR


_ERROR_CODE_PATTERN = re.compile(r"^ARC(?P<number>[0-9]{3})$")


def resolve_error_code(code: str) -> ErrorCode:
    """Validate and classify one stable ``ARCnnn`` diagnostic identifier."""

    if not isinstance(code, str):
        raise ValueError("diagnostic code must be a string in the form ARCnnn")
    match = _ERROR_CODE_PATTERN.fullmatch(code.upper())
    if match is None:
        raise ValueError(f"invalid diagnostic code: {code!r}; expected ARCnnn")

    number = int(match.group("number"))
    if number < 100:
        category = DiagnosticCategory.SOURCE
    elif number < 200:
        category = DiagnosticCategory.LEXICAL
    elif number < 300:
        category = DiagnosticCategory.SYNTAX
    elif number < 400:
        category = DiagnosticCategory.SEMANTIC
    elif number < 500:
        category = DiagnosticCategory.RUNTIME
    elif number < 600:
        category = DiagnosticCategory.COMPILER
    else:
        category = DiagnosticCategory.INTERNAL
    return ErrorCode(f"ARC{number:03d}", category)


def _coerce_severity(severity: DiagnosticSeverity | str) -> DiagnosticSeverity:
    try:
        return severity if isinstance(severity, DiagnosticSeverity) else DiagnosticSeverity(str(severity).lower())
    except ValueError as error:
        allowed = ", ".join(level.value for level in DiagnosticSeverity)
        raise ValueError(f"invalid diagnostic severity {severity!r}; expected one of {allowed}") from error


def _coerce_category(category: DiagnosticCategory | str) -> DiagnosticCategory:
    try:
        return category if isinstance(category, DiagnosticCategory) else DiagnosticCategory(str(category).lower())
    except ValueError as error:
        allowed = ", ".join(item.value for item in DiagnosticCategory)
        raise ValueError(f"invalid diagnostic category {category!r}; expected one of {allowed}") from error


def _normalize_message(message: str) -> str:
    """Normalize platform line endings for deterministic diagnostic output."""

    return str(message).replace("\r\n", "\n").replace("\r", "\n")


@dataclass(frozen=True)
class Diagnostic:
    code: str
    severity: DiagnosticSeverity | str
    message: str
    span: SourceSpan | None = None
    hint: str | None = None
    category: DiagnosticCategory | str | None = None

    def __post_init__(self) -> None:
        metadata = resolve_error_code(self.code)
        severity = _coerce_severity(self.severity)
        category = metadata.category if self.category is None else _coerce_category(self.category)
        object.__setattr__(self, "code", metadata.code)
        object.__setattr__(self, "severity", severity)
        object.__setattr__(self, "category", category)
        object.__setattr__(self, "message", _normalize_message(self.message))
        if self.hint is not None:
            object.__setattr__(self, "hint", _normalize_message(self.hint))

    def to_dict(self) -> dict:
        item = {
            "code": self.code,
            "category": self.category.value,
            "severity": self.severity.value,
            "message": self.message,
        }
        if self.span is not None:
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


@dataclass(frozen=True)
class CompilerError:
    """Structured internal compiler failure without host-process termination."""

    diagnostic: Diagnostic
    phase: str

    def __post_init__(self) -> None:
        phase = str(self.phase).strip().lower()
        if not phase:
            raise ValueError("compiler error phase must not be empty")
        object.__setattr__(self, "phase", phase)

    @classmethod
    def from_diagnostic(cls, diagnostic: Diagnostic) -> "CompilerError":
        return cls(diagnostic, diagnostic.category.value)

    @property
    def code(self) -> str:
        return self.diagnostic.code

    @property
    def category(self) -> DiagnosticCategory:
        return self.diagnostic.category

    @property
    def severity(self) -> DiagnosticSeverity:
        return self.diagnostic.severity

    @property
    def message(self) -> str:
        return self.diagnostic.message

    @property
    def span(self) -> SourceSpan | None:
        return self.diagnostic.span

    def to_dict(self) -> dict:
        item = self.diagnostic.to_dict()
        item["phase"] = self.phase
        return item


class DiagnosticBag:
    def __init__(self) -> None:
        self.items: list[Diagnostic] = []

    def add(
        self,
        code: str,
        message: str,
        span: SourceSpan | None = None,
        severity: DiagnosticSeverity | str = DiagnosticSeverity.ERROR,
        hint: str | None = None,
        category: DiagnosticCategory | str | None = None,
    ) -> None:
        self.items.append(Diagnostic(code, severity, message, span, hint, category))

    @property
    def has_errors(self) -> bool:
        return any(item.severity == DiagnosticSeverity.ERROR for item in self.items)

    def extend(self, other: "DiagnosticBag") -> None:
        self.items.extend(other.items)

    def as_json(self) -> str:
        return json.dumps(
            [item.to_dict() for item in self.items],
            ensure_ascii=False,
            indent=2,
            sort_keys=True,
        )

    def as_editor_dict(
        self,
        *,
        command: str,
        source: str | None = None,
        configuration: object | None = None,
        status: str | None = None,
    ) -> dict[str, object]:
        """Return a stable envelope intended for editor and language tooling."""

        if configuration is None:
            configuration_data = None
        elif hasattr(configuration, "to_dict"):
            configuration_data = configuration.to_dict()
        else:
            configuration_data = dict(configuration)  # type: ignore[arg-type]
        return {
            "schema": EDITOR_DIAGNOSTICS_SCHEMA,
            "tool": "arc-seed",
            "command": str(command),
            "source": None if source is None else str(source),
            "configuration": configuration_data,
            "status": status or ("error" if self.has_errors else "ok"),
            "diagnostics": [item.to_dict() for item in self.items],
        }

    def as_editor_json(
        self,
        *,
        command: str,
        source: str | None = None,
        configuration: object | None = None,
        status: str | None = None,
    ) -> str:
        return json.dumps(
            self.as_editor_dict(
                command=command,
                source=source,
                configuration=configuration,
                status=status,
            ),
            ensure_ascii=False,
            indent=2,
            sort_keys=True,
        )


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
    return f"{location}: {diagnostic.severity.value} {diagnostic.code}: {diagnostic.message}{excerpt}{suffix}"


class CompilerFailure(Exception):
    """Internal exception used to abort one parse/check operation after a diagnostic."""


class RuntimeFailure(Exception):
    def __init__(
        self,
        code: str,
        message: str,
        span: SourceSpan | None = None,
        severity: DiagnosticSeverity | str = DiagnosticSeverity.ERROR,
        category: DiagnosticCategory | str | None = None,
    ) -> None:
        metadata = resolve_error_code(code)
        self.code = metadata.code
        self.severity = _coerce_severity(severity)
        self.category = metadata.category if category is None else _coerce_category(category)
        self.message = _normalize_message(message)
        self.span = span
        super().__init__(self.message)
