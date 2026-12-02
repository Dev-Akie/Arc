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
    "==", "!=", "<=", ">=", "&&", "||", "+=", "-=", "*=", "/=", "%=", "<<", ">>", "->",
}
ONE_CHAR_OPERATORS = set("+-*/%<>=!&|^~")
PUNCTUATION = set("(){}[];,.:?")
WHITESPACE_CHARS = " \t\n"
IDENT_START_RE = re.compile(r"[A-Za-z_]")
IDENT_CONT_RE = re.compile(r"[A-Za-z0-9_]")

# Numeric syntax is frozen by Global Task 37.  The token/AST metadata keeps
# the source spelling available for the formatter and for the later
# fixed-width type work.  Stage 0 currently executes the default int/float
# forms plus the i64/f64 aliases; the other suffixes are recognized at the
# lexical boundary and rejected by the current checker until Task 39/91
# supplies their complete type semantics.
INTEGER_SUFFIXES = frozenset({"i8", "i16", "i32", "i64", "i128", "u8", "u16", "u32", "u64", "u128"})
FLOAT_SUFFIXES = frozenset({"f32", "f64"})
NUMERIC_SUFFIXES = INTEGER_SUFFIXES | FLOAT_SUFFIXES
BASE_PREFIXES = {"0b": 2, "0B": 2, "0o": 8, "0O": 8, "0x": 16, "0X": 16}
DIGITS_BY_BASE = {2: "01", 8: "01234567", 10: "0123456789", 16: "0123456789abcdefABCDEF"}
DIGIT_RUN = r"[0-9](?:_?[0-9])*"
DECIMAL_FLOAT_RE = re.compile(
    rf"(?:(?:{DIGIT_RUN}\.(?:{DIGIT_RUN})?|\.{DIGIT_RUN})(?:[eE][+-]?{DIGIT_RUN})?|{DIGIT_RUN}[eE][+-]?{DIGIT_RUN})"
)
DECIMAL_INT_RE = re.compile(DIGIT_RUN)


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
                self._scan_whitespace()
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

    def _scan_whitespace(self) -> None:
        """Consume one contiguous canonical whitespace run.

        The source loader has already normalized legal CRLF input to LF and
        rejected bare CR.  Keeping the run scan here separate from token
        recognition makes the whitespace boundary explicit while routing each
        consumed character through ``_advance_char`` so line and column
        positions remain exact at the next token and at EOF.
        """

        while self.index < len(self.text) and self.text[self.index] in WHITESPACE_CHARS:
            self._advance_char()

    def _emit(
        self,
        kind: str,
        lexeme: str,
        start: int,
        line: int,
        column: int,
        value: object | None = None,
        interpolated: bool = True,
        numeric_base: int | None = None,
        numeric_suffix: str | None = None,
    ) -> None:
        self.tokens.append(
            Token(
                kind,
                lexeme,
                make_span(self.source, start, self.index, line, column),
                value,
                interpolated,
                numeric_base,
                numeric_suffix,
            )
        )

    def _skip_line_comment(self) -> None:
        """Discard an ordinary ``//`` comment through LF or end of source."""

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
        """Discard a non-nesting ``/* ... */`` comment or report ARC101."""

        start, line, column = self.index, self.line, self.column
        self._advance_char(2)
        while self.index < len(self.text) and not self.text.startswith("*/", self.index):
            self._advance_char()
        if self.index >= len(self.text):
            self.diagnostics.add("ARC101", "unterminated block comment", make_span(self.source, start, self.index, line, column))
            return
        self._advance_char(2)

    def _scan_identifier(self, start: int, line: int, column: int) -> None:
        """Consume one ASCII identifier and classify exact keywords."""

        while self.index < len(self.text) and IDENT_CONT_RE.fullmatch(self.text[self.index]):
            self._advance_char()
        lexeme = self.text[start:self.index]
        kind = "KEYWORD" if lexeme in KEYWORDS else "IDENT"
        self._emit(kind, lexeme, start, line, column, lexeme)

    def _scan_number(self, start: int, line: int, column: int) -> None:
        # Consume a whole candidate before validating it.  This prevents
        # malformed forms such as ``0b102`` or ``1__0`` from being split into
        # apparently valid tokens and producing misleading parser errors.
        candidate_end = self.index
        based = self.text[start:start + 2] in BASE_PREFIXES
        exponent_seen = False
        suffix_seen = False
        while candidate_end < len(self.text):
            ch = self.text[candidate_end]
            if based and ch.isascii() and (ch.isalnum() or ch == "_"):
                candidate_end += 1
                continue
            if ch.isdigit() or ch in "._":
                candidate_end += 1
                continue
            if ch in "eE":
                exponent_seen = True
                candidate_end += 1
                continue
            if (
                ch in "+-"
                and candidate_end > start
                and self.text[candidate_end - 1] in "eE"
            ):
                candidate_end += 1
                continue
            # Keep a suffix-like sequence attached only when its marker is
            # followed by a digit.  This preserves the older, valid lexical
            # boundary ``9lives`` -> INT + IDENT while still making ``1i7``
            # and ``1f128`` one malformed numeric candidate.
            if (
                not based
                and not exponent_seen
                and not suffix_seen
                and ch in "iuf"
                and candidate_end + 1 < len(self.text)
                and self.text[candidate_end + 1].isdigit()
            ):
                suffix_seen = True
                candidate_end += 1
                continue
            if (exponent_seen or suffix_seen) and ch.isascii() and (ch.isalnum() or ch == "_"):
                candidate_end += 1
                continue
            break
        lexeme = self.text[start:candidate_end]
        self._advance_char(candidate_end - self.index)

        parsed = self._parse_numeric_candidate(lexeme, start, line, column)
        if parsed is None:
            self._emit("INVALID_NUMBER", lexeme, start, line, column)
            return
        kind, value, base, suffix = parsed
        self._emit(kind, lexeme, start, line, column, value, True, base, suffix)

    def _parse_numeric_candidate(
        self,
        lexeme: str,
        start: int,
        line: int,
        column: int,
    ) -> tuple[str, object, int, str | None] | None:
        """Validate one complete numeric candidate and decode its value.

        An unsuffixed valid spelling is preferred before trying a suffix.  It
        matters for hexadecimal values such as ``0xdeadbeef64``, whose final
        characters could otherwise be mistaken for the ``f64`` suffix.
        """

        parsed = self._parse_numeric_core(lexeme, None)
        if parsed is not None:
            return parsed

        for suffix in sorted(NUMERIC_SUFFIXES, key=len, reverse=True):
            if not lexeme.endswith(suffix) or len(lexeme) == len(suffix):
                continue
            parsed = self._parse_numeric_core(lexeme[: -len(suffix)], suffix)
            if parsed is not None:
                return parsed

        if self._looks_like_unknown_suffix(lexeme):
            self.diagnostics.add(
                "ARC110",
                "unknown or incompatible numeric literal suffix",
                make_span(self.source, start, self.index, line, column),
            )
        else:
            self.diagnostics.add(
                "ARC109",
                "invalid numeric literal; check its base digits, separators, exponent, and suffix",
                make_span(self.source, start, self.index, line, column),
            )
        return None

    def _parse_numeric_core(
        self,
        core: str,
        suffix: str | None,
    ) -> tuple[str, object, int, str | None] | None:
        base = 10
        digits = core
        if len(core) >= 2 and core[:2] in BASE_PREFIXES:
            base = BASE_PREFIXES[core[:2]]
            digits = core[2:]
            if not self._valid_digit_run(digits, base):
                return None
            try:
                integer_value = int(digits.replace("_", ""), base)
            except (ValueError, OverflowError):
                return None
            if suffix in FLOAT_SUFFIXES:
                try:
                    value = float(integer_value)
                except (OverflowError, ValueError):
                    return None
                return "FLOAT", value, base, suffix
            if suffix is not None and suffix not in INTEGER_SUFFIXES:
                return None
            return "INT", integer_value, base, suffix

        if DECIMAL_FLOAT_RE.fullmatch(core):
            if suffix in INTEGER_SUFFIXES:
                return None
            try:
                value = float(core.replace("_", ""))
            except (ValueError, OverflowError):
                return None
            return "FLOAT", value, 10, suffix

        if DECIMAL_INT_RE.fullmatch(core):
            try:
                integer_value = int(core.replace("_", ""), 10)
            except (ValueError, OverflowError):
                return None
            if suffix in FLOAT_SUFFIXES:
                try:
                    value = float(integer_value)
                except (OverflowError, ValueError):
                    return None
                return "FLOAT", value, 10, suffix
            if suffix is not None and suffix not in INTEGER_SUFFIXES:
                return None
            return "INT", integer_value, 10, suffix

        return None

    @staticmethod
    def _valid_digit_run(digits: str, base: int) -> bool:
        if not digits or digits[0] == "_" or digits[-1] == "_" or "__" in digits:
            return False
        allowed = set(DIGITS_BY_BASE[base])
        return all(char in allowed or char == "_" for char in digits)

    @staticmethod
    def _looks_like_unknown_suffix(lexeme: str) -> bool:
        if len(lexeme) >= 2 and lexeme[:2] in BASE_PREFIXES:
            return False
        # ``e``/``E`` is part of an exponent and therefore malformed exponent
        # diagnostics belong to ARC109, not the suffix diagnostic.
        if "e" in lexeme or "E" in lexeme:
            return False
        return any(char.isalpha() for char in lexeme)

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
