# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import re

from .diagnostics import DiagnosticBag
from .source import SourceFile, make_span
from .tokens import Token


# Arc 0.1 deliberately freezes the ASCII-only first stable identifier policy.
# Keep this inventory centralized so the lexer, parser, tests, and policy record
# cannot silently drift apart.  ``function`` is retained as an obsolete
# reserved spelling so the parser can issue the stable ARC200/ARC219 guidance.
RESERVED_WORDS = frozenset(
    {
        "var", "const", "type", "record", "struct", "class", "enum", "interface", "trait", "property",
        "public", "private", "protected", "internal", "static", "virtual", "abstract", "final",
        "extends", "implements", "new", "this", "super", "as", "is",
        "if", "else", "switch", "repeat", "while", "do", "break", "continue", "return",
        "throw", "try", "catch", "finally", "defer", "guard", "using", "assert",
        "async", "await", "spawn", "yield", "move", "borrow", "mut", "unsafe", "throws", "extern",
        "import", "export", "namespace", "package",
        "true", "false", "null", "void", "and", "or", "not",
        "function",
    }
)

# These spellings have meaning only in repeat/switch grammar positions.  They
# are still lexically reserved in Arc 0.1, so a declaration cannot quietly
# repurpose a grammar word as a binding name.
CONTEXTUAL_KEYWORDS = frozenset({"option", "default", "each", "from", "to", "step", "in"})
KEYWORDS = RESERVED_WORDS | CONTEXTUAL_KEYWORDS

TWO_CHAR_OPERATORS = {
    "==", "!=", "<=", ">=", "&&", "||", "+=", "-=", "*=", "/=", "%=", "->",
}
ONE_CHAR_OPERATORS = set("+-*/%<>=!&|^~")
PUNCTUATION = set("(){}[];,.:?")
WHITESPACE_CHARS = " \t\n"
INT_RE = re.compile(r"[0-9]+")
FLOAT_RE = re.compile(r"(?:[0-9]+\.[0-9]*|\.[0-9]+)(?:[eE][+-]?[0-9]+)?|[0-9]+[eE][+-]?[0-9]+")
IDENT_START_RE = re.compile(r"[A-Za-z_]")
IDENT_CONT_RE = re.compile(r"[A-Za-z0-9_]")


def is_unicode_scalar(value: int) -> bool:
    """Return whether *value* is a Unicode scalar value, not a surrogate."""

    return 0 <= value <= 0x10FFFF and not 0xD800 <= value <= 0xDFFF


def find_interpolation_end(text: str, opening: int) -> int | None:
    """Find the matching brace for an interpolation opening brace.

    Interpolation expressions may contain nested braces and quoted strings.
    Quotes and escaped quote characters are skipped so braces in an embedded
    string or character literal do not terminate the outer interpolation.
    """

    depth = 1
    index = opening + 1
    quote: str | None = None
    escaped = False
    while index < len(text):
        ch = text[index]
        if quote is not None:
            if escaped:
                escaped = False
            elif ch == "\\":
                escaped = True
            elif ch == quote:
                quote = None
            index += 1
            continue
        if ch in {"'", '"'}:
            quote = ch
        elif ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                return index
        index += 1
    return None


class Lexer:
    def __init__(self, source: SourceFile, diagnostics: DiagnosticBag | None = None) -> None:
        self.source = source
        self.text = source.text
        self.diagnostics = diagnostics or DiagnosticBag()
        self.index = 0
        self.line = 1
        self.column = 1
        self.tokens: list[Token] = []

    def tokenize(self) -> list[Token]:
        while self.index < len(self.text):
            ch = self.text[self.index]
            if ch in WHITESPACE_CHARS:
                self._advance_char()
                continue
            if self.text.startswith("///", self.index):
                self._scan_documentation_comment()
                continue
            if self.text.startswith("//", self.index):
                self._skip_line_comment()
                continue
            if self.text.startswith("/*", self.index):
                self._skip_block_comment()
                continue
            start, line, column = self.index, self.line, self.column
            if ch == "r" and self.index + 1 < len(self.text) and self.text[self.index + 1] == '"':
                self._scan_raw_string(start, line, column)
            elif IDENT_START_RE.fullmatch(ch):
                self._scan_identifier(start, line, column)
            elif ch.isdigit() or (ch == "." and self.index + 1 < len(self.text) and self.text[self.index + 1].isdigit()):
                self._scan_number(start, line, column)
            elif ch == '"':
                self._scan_string(start, line, column)
            elif ch == "'":
                self._scan_char(start, line, column)
            elif self.text[self.index:self.index + 2] in TWO_CHAR_OPERATORS:
                lexeme = self.text[self.index:self.index + 2]
                self._advance_char(2)
                self._emit(lexeme, lexeme, start, line, column)
            elif ch in ONE_CHAR_OPERATORS:
                self._advance_char()
                self._emit(ch, ch, start, line, column)
            elif ch in PUNCTUATION:
                self._advance_char()
                self._emit(ch, ch, start, line, column)
            else:
                span = make_span(self.source, start, start + 1, line, column)
                self.diagnostics.add("ARC100", f"unexpected character {ch!r}", span)
                self._advance_char()
        eof_span = make_span(self.source, self.index, self.index, self.line, self.column)
        self.tokens.append(Token("EOF", "", eof_span))
        return self.tokens

    def _advance_char(self, count: int = 1) -> None:
        for _ in range(count):
            if self.index >= len(self.text):
                return
            ch = self.text[self.index]
            self.index += 1
            if ch == "\n":
                self.line += 1
                self.column = 1
            else:
                self.column += 1

    def _emit(
        self,
        kind: str,
        lexeme: str,
        start: int,
        line: int,
        column: int,
        value: object | None = None,
        interpolated: bool = True,
    ) -> None:
        self.tokens.append(
            Token(
                kind,
                lexeme,
                make_span(self.source, start, self.index, line, column),
                value,
                interpolated,
            )
        )

    def _skip_line_comment(self) -> None:
        while self.index < len(self.text) and self.text[self.index] != "\n":
            self._advance_char()

    def _scan_documentation_comment(self) -> None:
        start, line, column = self.index, self.line, self.column
        self._advance_char(3)
        content_start = self.index
        while self.index < len(self.text) and self.text[self.index] != "\n":
            self._advance_char()
        content = self.text[content_start:self.index]
        if content.startswith(" "):
            content = content[1:]
        span = make_span(self.source, start, self.index, line, column)
        self.tokens.append(Token("DOC_COMMENT", self.text[start:self.index], span, content))

    def _skip_block_comment(self) -> None:
        start, line, column = self.index, self.line, self.column
        self._advance_char(2)
        while self.index < len(self.text) and not self.text.startswith("*/", self.index):
            self._advance_char()
        if self.index >= len(self.text):
            self.diagnostics.add("ARC101", "unterminated block comment", make_span(self.source, start, self.index, line, column))
            return
        self._advance_char(2)

    def _scan_identifier(self, start: int, line: int, column: int) -> None:
        while self.index < len(self.text) and IDENT_CONT_RE.fullmatch(self.text[self.index]):
            self._advance_char()
        lexeme = self.text[start:self.index]
        kind = "KEYWORD" if lexeme in KEYWORDS else "IDENT"
        self._emit(kind, lexeme, start, line, column, lexeme)

    def _scan_number(self, start: int, line: int, column: int) -> None:
        remaining = self.text[self.index:]
        float_match = FLOAT_RE.match(remaining)
        if float_match:
            lexeme = float_match.group(0)
            self._advance_char(len(lexeme))
            try:
                value = float(lexeme)
            except ValueError:
                value = None
            self._emit("FLOAT", lexeme, start, line, column, value)
            return
        int_match = INT_RE.match(remaining)
        assert int_match is not None
        lexeme = int_match.group(0)
        self._advance_char(len(lexeme))
        try:
            value = int(lexeme, 10)
        except ValueError:
            value = None
        self._emit("INT", lexeme, start, line, column, value)

    def _scan_raw_string(self, start: int, line: int, column: int) -> None:
        # Arc's supported raw spelling is r"...".  The backslash, brace, and
        # interpolation characters are all ordinary value characters here.
        self._advance_char(2)
        value_start = self.index
        terminated = False
        while self.index < len(self.text):
            ch = self.text[self.index]
            if ch == '"':
                value = self.text[value_start:self.index]
                self._advance_char()
                terminated = True
                break
            if ch == "\n":
                self.diagnostics.add(
                    "ARC102",
                    "newline is not allowed in a raw string literal",
                    make_span(self.source, start, self.index, line, column),
                )
                break
            self._advance_char()
        if not terminated:
            self.diagnostics.add(
                "ARC105",
                "unterminated raw string literal",
                make_span(self.source, start, self.index, line, column),
            )
            value = self.text[value_start:self.index]
        self._emit("STRING", self.text[start:self.index], start, line, column, value, False)

    def _validate_interpolation(self, text: str, start: int, line: int, column: int) -> None:
        index = 0
        while index < len(text):
            if text[index:index + 2] in {"{{", "}}"}:
                index += 2
                continue
            if text[index] == "}":
                self.diagnostics.add(
                    "ARC108",
                    "unbalanced closing brace in string interpolation",
                    make_span(self.source, start, self.index, line, column),
                )
                index += 1
                continue
            if text[index] != "{":
                index += 1
                continue
            close = find_interpolation_end(text, index)
            if close is None:
                self.diagnostics.add(
                    "ARC108",
                    "unbalanced opening brace in string interpolation",
                    make_span(self.source, start, self.index, line, column),
                )
                return
            if not text[index + 1:close].strip():
                self.diagnostics.add(
                    "ARC108",
                    "string interpolation expression cannot be empty",
                    make_span(self.source, start, self.index, line, column),
                )
            index = close + 1

    def _scan_string(self, start: int, line: int, column: int) -> None:
        self._advance_char()
        value_chars: list[str] = []
        terminated = False
        while self.index < len(self.text):
            ch = self.text[self.index]
            if ch == '"':
                self._advance_char()
                terminated = True
                break
            if ch == "\n":
                self.diagnostics.add("ARC102", "newline is not allowed in a string literal", make_span(self.source, start, self.index, line, column))
                break
            if ch != "\\":
                value_chars.append(ch)
                self._advance_char()
                continue
            escape_start = self.index
            self._advance_char()
            if self.index >= len(self.text):
                break
            esc = self.text[self.index]
            simple = {"n": "\n", "r": "\r", "t": "\t", "\\": "\\", '"': '"'}
            if esc in simple:
                value_chars.append(simple[esc])
                self._advance_char()
            elif esc == "u" and self.index + 1 < len(self.text) and self.text[self.index + 1] == "{":
                self._advance_char(2)
                hex_start = self.index
                while self.index < len(self.text) and self.text[self.index] != "}":
                    self._advance_char()
                digits = self.text[hex_start:self.index]
                if self.index >= len(self.text) or not digits or not re.fullmatch(r"[0-9A-Fa-f]+", digits):
                    self.diagnostics.add("ARC103", "invalid Unicode escape; expected \\u{HEX}", make_span(self.source, escape_start, self.index, line, column))
                else:
                    try:
                        scalar = int(digits, 16)
                        if not is_unicode_scalar(scalar):
                            raise ValueError
                        # Preserve escaped braces as literal-brace pairs in
                        # the interpolation stream.  This keeps \u{7B}/\u{7D}
                        # literal rather than turning them into expressions.
                        if scalar == ord("{"):
                            value_chars.extend(("{", "{"))
                        elif scalar == ord("}"):
                            value_chars.extend(("}", "}"))
                        else:
                            value_chars.append(chr(scalar))
                    except (ValueError, OverflowError):
                        self.diagnostics.add("ARC103", "invalid Unicode scalar value", make_span(self.source, escape_start, self.index, line, column))
                if self.index < len(self.text) and self.text[self.index] == "}":
                    self._advance_char()
            else:
                self.diagnostics.add("ARC104", f"invalid escape sequence \\{esc}", make_span(self.source, escape_start, self.index + 1, line, column))
                self._advance_char()
        if not terminated:
            self.diagnostics.add("ARC105", "unterminated string literal", make_span(self.source, start, self.index, line, column))
        value = "".join(value_chars)
        if terminated:
            self._validate_interpolation(value, start, line, column)
        self._emit("STRING", self.text[start:self.index], start, line, column, value, True)

    def _scan_char(self, start: int, line: int, column: int) -> None:
        self._advance_char()
        value_chars: list[str] = []
        terminated = False
        if self.index >= len(self.text):
            self.diagnostics.add("ARC106", "unterminated character literal", make_span(self.source, start, self.index, line, column))
        else:
            ch = self.text[self.index]
            if ch == "\\":
                escape_start = self.index
                self._advance_char()
                if self.index >= len(self.text):
                    self.diagnostics.add("ARC106", "unterminated character literal", make_span(self.source, start, self.index, line, column))
                else:
                    esc = self.text[self.index]
                    simple = {"n": "\n", "r": "\r", "t": "\t", "\\": "\\", "'": "'"}
                    if esc in simple:
                        value_chars.append(simple[esc])
                        self._advance_char()
                    elif esc == "u" and self.index + 1 < len(self.text) and self.text[self.index + 1] == "{":
                        self._advance_char(2)
                        hex_start = self.index
                        while self.index < len(self.text) and self.text[self.index] != "}":
                            self._advance_char()
                        digits = self.text[hex_start:self.index]
                        if self.index >= len(self.text) or not digits or not re.fullmatch(r"[0-9A-Fa-f]+", digits):
                            self.diagnostics.add("ARC103", "invalid Unicode escape; expected \\u{HEX}", make_span(self.source, escape_start, self.index, line, column))
                        else:
                            scalar = int(digits, 16)
                            if is_unicode_scalar(scalar):
                                value_chars.append(chr(scalar))
                            else:
                                self.diagnostics.add("ARC103", "invalid Unicode scalar value", make_span(self.source, escape_start, self.index, line, column))
                        if self.index < len(self.text) and self.text[self.index] == "}":
                            self._advance_char()
                    else:
                        self.diagnostics.add("ARC104", f"invalid escape sequence \\{esc}", make_span(self.source, escape_start, self.index + 1, line, column))
                        self._advance_char()
            elif ch == "\n":
                self.diagnostics.add("ARC107", "character literal must contain exactly one Unicode scalar", make_span(self.source, start, self.index + 1, line, column))
            else:
                value_chars.append(ch)
                self._advance_char()
            if self.index < len(self.text) and self.text[self.index] == "'":
                self._advance_char()
                terminated = True
            else:
                while self.index < len(self.text) and self.text[self.index] not in {"'", "\n"}:
                    self._advance_char()
                if self.index < len(self.text) and self.text[self.index] == "'":
                    self._advance_char()
                    terminated = True
                self.diagnostics.add("ARC107", "character literal must contain exactly one Unicode scalar", make_span(self.source, start, self.index, line, column))
        if not terminated and self.index >= len(self.text):
            self.diagnostics.add("ARC106", "unterminated character literal", make_span(self.source, start, self.index, line, column))
        value = value_chars[0] if len(value_chars) == 1 else None
        self._emit("CHAR", self.text[start:self.index], start, line, column, value)
