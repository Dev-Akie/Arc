from __future__ import annotations

from dataclasses import dataclass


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
