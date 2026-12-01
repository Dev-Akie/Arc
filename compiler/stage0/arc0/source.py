# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

from bisect import bisect_right
from dataclasses import dataclass, field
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
    line_starts: tuple[int, ...] = field(init=False)
    byte_line_starts: tuple[int, ...] = field(init=False)
    _char_to_byte: tuple[int, ...] = field(init=False, repr=False, compare=False)
    _byte_to_char: tuple[int | None, ...] = field(init=False, repr=False, compare=False)

    def __post_init__(self) -> None:
        """Build immutable character/line/UTF-8 offset maps for this source."""

        char_to_byte = [0]
        for character in self.text:
            char_to_byte.append(char_to_byte[-1] + len(character.encode(SOURCE_ENCODING)))

        line_starts = [0]
        byte_line_starts = [0]
        for character_index, character in enumerate(self.text):
            if character == CANONICAL_NEWLINE:
                next_character = character_index + 1
                line_starts.append(next_character)
                byte_line_starts.append(char_to_byte[next_character])

        byte_to_char: list[int | None] = [None] * (char_to_byte[-1] + 1)
        for character_index, byte_offset in enumerate(char_to_byte):
            byte_to_char[byte_offset] = character_index

        object.__setattr__(self, "line_starts", tuple(line_starts))
        object.__setattr__(self, "byte_line_starts", tuple(byte_line_starts))
        object.__setattr__(self, "_char_to_byte", tuple(char_to_byte))
        object.__setattr__(self, "_byte_to_char", tuple(byte_to_char))

    @property
    def identity(self) -> str:
        """Return the stable source identity used by diagnostics and spans."""

        return self.path

    @property
    def source_id(self) -> str:
        """Alias for callers that use an explicit source-id vocabulary."""

        return self.identity

    @property
    def byte_length(self) -> int:
        """Return the UTF-8 byte length of the canonical in-memory text."""

        return self._char_to_byte[-1]

    @property
    def char_to_byte_offsets(self) -> tuple[int, ...]:
        """Return the character-boundary to UTF-8-byte-boundary map."""

        return self._char_to_byte

    def byte_offset_at(self, character_offset: int) -> int:
        """Convert a Python text index to a UTF-8 byte offset."""

        if not 0 <= character_offset <= len(self.text):
            raise ValueError(f"character offset out of range: {character_offset}")
        return self._char_to_byte[character_offset]

    def char_offset_at_byte(self, byte_offset: int) -> int:
        """Convert an exact UTF-8 byte boundary to a Python text index."""

        if not 0 <= byte_offset <= self.byte_length:
            raise ValueError(f"byte offset out of range: {byte_offset}")
        character_offset = self._byte_to_char[byte_offset]
        if character_offset is None:
            raise ValueError(f"byte offset is inside a UTF-8 code point: {byte_offset}")
        return character_offset

    def line_column_at(self, character_offset: int) -> tuple[int, int]:
        """Return a one-based line/column pair for a character boundary."""

        if not 0 <= character_offset <= len(self.text):
            raise ValueError(f"character offset out of range: {character_offset}")
        line_index = bisect_right(self.line_starts, character_offset) - 1
        return line_index + 1, character_offset - self.line_starts[line_index] + 1


@dataclass(frozen=True)
class SourceSpan:
    source: SourceFile
    start: int
    end: int
    line: int
    column: int
    end_line: int | None = None
    end_column: int | None = None
    start_byte: int | None = None
    end_byte: int | None = None

    def __post_init__(self) -> None:
        if self.start_byte is None:
            object.__setattr__(self, "start_byte", self.source.byte_offset_at(self.start))
        if self.end_byte is None:
            object.__setattr__(self, "end_byte", self.source.byte_offset_at(self.end))

    @property
    def lexeme(self) -> str:
        return self.source.text[self.start:self.end]

    @property
    def display_end_line(self) -> int:
        return self.end_line if self.end_line is not None else self.line

    @property
    def display_end_column(self) -> int:
        if self.end_column is not None:
            return self.end_column
        return self.source.line_column_at(self.end)[1]

    @property
    def start_byte_offset(self) -> int:
        return self.start_byte if self.start_byte is not None else self.source.byte_offset_at(self.start)

    @property
    def end_byte_offset(self) -> int:
        return self.end_byte if self.end_byte is not None else self.source.byte_offset_at(self.end)

    def short(self) -> str:
        return f"{self.source.path}:{self.line}:{self.column}"


def make_span(
    source: SourceFile,
    start: int,
    end: int,
    line: int | None = None,
    column: int | None = None,
) -> SourceSpan:
    if line is None or column is None:
        line, column = source.line_column_at(start)
    segment = source.text[start:end]
    newlines = segment.count("\n")
    if newlines:
        end_line, end_column = source.line_column_at(end)
    else:
        end_line = line
        end_column = column + max(1, end - start)
    return SourceSpan(
        source,
        start,
        end,
        line,
        column,
        end_line,
        end_column,
        source.byte_offset_at(start),
        source.byte_offset_at(end),
    )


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
