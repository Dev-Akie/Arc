# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


SOURCE_ENCODING = "UTF-8"
CANONICAL_NEWLINE = "\n"
ALLOWED_NEWLINE_FORMS = ("LF", "CRLF")


class SourceLoadError(Exception):
    """A stable, user-facing failure from the canonical source loader."""

    def __init__(self, code: str, message: str) -> None:
        super().__init__(message)
        self.code = code
        self.message = message


@dataclass(frozen=True)
class SourceFile:
    path: str
    text: str


@dataclass(frozen=True)
class SourceSpan:
    source: SourceFile
    start: int
    end: int
    line: int
    column: int
    end_line: int | None = None
    end_column: int | None = None

    @property
    def lexeme(self) -> str:
        return self.source.text[self.start:self.end]

    @property
    def display_end_line(self) -> int:
        return self.end_line if self.end_line is not None else self.line

    @property
    def display_end_column(self) -> int:
        return self.end_column if self.end_column is not None else self.column + max(1, self.end - self.start)

    def short(self) -> str:
        return f"{self.source.path}:{self.line}:{self.column}"


def make_span(source: SourceFile, start: int, end: int, line: int, column: int) -> SourceSpan:
    segment = source.text[start:end]
    newlines = segment.count("\n")
    if newlines:
        end_line = line + newlines
        end_column = len(segment.rsplit("\n", 1)[-1]) + 1
    else:
        end_line = line
        end_column = column + max(1, end - start)
    return SourceSpan(source, start, end, line, column, end_line, end_column)


def load_source_file(path_text: str | Path) -> SourceFile:
    """Load one Arc source file using Arc's frozen source policy.

    The loader is deliberately independent from diagnostics and the compiler
    pipeline.  It returns a source identity plus decoded text on success and
    raises a stable ``SourceLoadError`` code on file or encoding failures so
    every front-end entry point can render the same diagnostic.  Arc source is
    strict UTF-8, permits LF and CRLF line endings, and stores only LF in the
    canonical in-memory source buffer.  A leading UTF-8 BOM is an optional
    encoding signature and is removed; a bare CR is rejected rather than
    silently treated as whitespace.
    """

    requested_path = str(path_text)
    path = Path(path_text)
    try:
        raw = path.read_bytes()
    except FileNotFoundError:
        raise SourceLoadError("ARC002", f"source file not found: {requested_path}") from None
    except OSError as error:
        detail = error.strerror or error.__class__.__name__
        raise SourceLoadError(
            "ARC004",
            f"cannot read source file: {requested_path}: {detail}",
        ) from None

    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        raise SourceLoadError("ARC003", f"source file is not valid {SOURCE_ENCODING}: {requested_path}") from None

    # A BOM is an optional UTF-8 encoding signature, not an Arc character.
    if text.startswith("\ufeff"):
        text = text[1:]

    # Arc permits LF and CRLF input.  Keep one canonical in-memory newline
    # form so spans, diagnostics, formatter checks, and every front-end entry
    # point observe the same source buffer.  A lone CR is deliberately not a
    # third line-ending spelling: accepting it would make line accounting
    # depend on the lexer instead of this canonical source boundary.
    text = text.replace("\r\n", CANONICAL_NEWLINE)
    if "\r" in text:
        raise SourceLoadError(
            "ARC005",
            f"source file contains an unsupported bare CR newline; use LF or CRLF: {requested_path}",
        )
    return SourceFile(requested_path, text)
