# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum

from .source import SourceSpan


class TokenKind(str, Enum):
    """Complete Arc 0.1 token inventory.

    Category members preserve the Stage 0 public token categories. Spelling
    members make every token-producing terminal in spec/Arc.ebnf explicit
    without changing the parser's existing string-compatible comparisons.
    Delimiters inside literals are payload, not standalone token kinds.
    """

    # Stable emitted categories.
    EOF = "EOF"
    IDENT = "IDENT"
    KEYWORD = "KEYWORD"
    INT = "INT"
    FLOAT = "FLOAT"
    STRING = "STRING"
    CHAR = "CHAR"
    DOC_COMMENT = "DOC_COMMENT"
    INVALID_NUMBER = "INVALID_NUMBER"

    # Reserved and contextual keyword spellings.
    VAR = "var"
    CONST = "const"
    TYPE = "type"
    RECORD = "record"
    STRUCT = "struct"
    CLASS = "class"
    ENUM = "enum"
    INTERFACE = "interface"
    TRAIT = "trait"
    PROPERTY = "property"
    PUBLIC = "public"
    PRIVATE = "private"
    PROTECTED = "protected"
    INTERNAL = "internal"
    STATIC = "static"
    VIRTUAL = "virtual"
    ABSTRACT = "abstract"
    FINAL = "final"
    EXTENDS = "extends"
    IMPLEMENTS = "implements"
    NEW = "new"
    THIS = "this"
    SUPER = "super"
    AS = "as"
    IS = "is"
    IF = "if"
    ELSE = "else"
    SWITCH = "switch"
    REPEAT = "repeat"
    WHILE = "while"
    DO = "do"
    BREAK = "break"
    CONTINUE = "continue"
    RETURN = "return"
    THROW = "throw"
    TRY = "try"
    CATCH = "catch"
    FINALLY = "finally"
    DEFER = "defer"
    GUARD = "guard"
    USING = "using"
    ASSERT = "assert"
    ASYNC = "async"
    AWAIT = "await"
    SPAWN = "spawn"
    YIELD = "yield"
    MOVE = "move"
    BORROW = "borrow"
    MUT = "mut"
    UNSAFE = "unsafe"
    THROWS = "throws"
    EXTERN = "extern"
    IMPORT = "import"
    EXPORT = "export"
    NAMESPACE = "namespace"
    PACKAGE = "package"
    TRUE = "true"
    FALSE = "false"
    NULL = "null"
    VOID = "void"
    AND = "and"
    OR = "or"
    NOT = "not"
    FUNCTION = "function"
    OPTION = "option"
    DEFAULT = "default"
    EACH = "each"
    FROM = "from"
    TO = "to"
    STEP = "step"
    IN = "in"

    # Type-name spellings from the frozen Arc 0.1 grammar.
    BOOL = "bool"
    I8 = "i8"
    I16 = "i16"
    I32 = "i32"
    I64 = "i64"
    I128 = "i128"
    U8 = "u8"
    U16 = "u16"
    U32 = "u32"
    U64 = "u64"
    U128 = "u128"
    F32 = "f32"
    F64 = "f64"
    STRING_TYPE = "string"
    INT_TYPE = "int"
    FLOAT_TYPE = "float"
    CHAR_TYPE = "char"

    # Operator spellings from the grammar and the selected 0.1 lexical set.
    EQUALS = "="
    PLUS_EQUALS = "+="
    MINUS_EQUALS = "-="
    STAR_EQUALS = "*="
    SLASH_EQUALS = "/="
    PERCENT_EQUALS = "%="
    LOGICAL_OR = "||"
    LOGICAL_AND = "&&"
    BITWISE_OR = "|"
    BITWISE_XOR = "^"
    BITWISE_AND = "&"
    EQUAL_EQUAL = "=="
    NOT_EQUAL = "!="
    LESS = "<"
    LESS_EQUAL = "<="
    GREATER = ">"
    GREATER_EQUAL = ">="
    SHIFT_LEFT = "<<"
    SHIFT_RIGHT = ">>"
    PLUS = "+"
    MINUS = "-"
    STAR = "*"
    SLASH = "/"
    PERCENT = "%"
    BANG = "!"
    TILDE = "~"
    ARROW = "->"

    # Punctuation spellings from the grammar.
    LPAREN = "("
    RPAREN = ")"
    LBRACKET = "["
    RBRACKET = "]"
    LBRACE = "{"
    RBRACE = "}"
    SEMICOLON = ";"
    COMMA = ","
    DOT = "."
    COLON = ":"
    QUESTION = "?"

    def __str__(self) -> str:
        return self.value

    @property
    def is_keyword(self) -> bool:
        return self in KEYWORD_KINDS

    @property
    def is_type_name(self) -> bool:
        return self in TYPE_NAME_KINDS

    @classmethod
    def from_spelling(cls, spelling: str) -> "TokenKind | None":
        """Return the exact token member for a grammar spelling, if any."""

        return SPELLING_TO_TOKEN_KIND.get(spelling)

    @classmethod
    def keyword_spellings(cls) -> tuple[str, ...]:
        return tuple(sorted(member.value for member in KEYWORD_KINDS))

    @classmethod
    def operator_spellings(cls) -> tuple[str, ...]:
        return tuple(sorted(member.value for member in OPERATOR_KINDS))

    @classmethod
    def punctuation_spellings(cls) -> tuple[str, ...]:
        return tuple(sorted(member.value for member in PUNCTUATION_KINDS))


KEYWORD_KINDS = frozenset(
    {
        TokenKind.VAR,
        TokenKind.CONST,
        TokenKind.TYPE,
        TokenKind.RECORD,
        TokenKind.STRUCT,
        TokenKind.CLASS,
        TokenKind.ENUM,
        TokenKind.INTERFACE,
        TokenKind.TRAIT,
        TokenKind.PROPERTY,
        TokenKind.PUBLIC,
        TokenKind.PRIVATE,
        TokenKind.PROTECTED,
        TokenKind.INTERNAL,
        TokenKind.STATIC,
        TokenKind.VIRTUAL,
        TokenKind.ABSTRACT,
        TokenKind.FINAL,
        TokenKind.EXTENDS,
        TokenKind.IMPLEMENTS,
        TokenKind.NEW,
        TokenKind.THIS,
        TokenKind.SUPER,
        TokenKind.AS,
        TokenKind.IS,
        TokenKind.IF,
        TokenKind.ELSE,
        TokenKind.SWITCH,
        TokenKind.REPEAT,
        TokenKind.WHILE,
        TokenKind.DO,
        TokenKind.BREAK,
        TokenKind.CONTINUE,
        TokenKind.RETURN,
        TokenKind.THROW,
        TokenKind.TRY,
        TokenKind.CATCH,
        TokenKind.FINALLY,
        TokenKind.DEFER,
        TokenKind.GUARD,
        TokenKind.USING,
        TokenKind.ASSERT,
        TokenKind.ASYNC,
        TokenKind.AWAIT,
        TokenKind.SPAWN,
        TokenKind.YIELD,
        TokenKind.MOVE,
        TokenKind.BORROW,
        TokenKind.MUT,
        TokenKind.UNSAFE,
        TokenKind.THROWS,
        TokenKind.EXTERN,
        TokenKind.IMPORT,
        TokenKind.EXPORT,
        TokenKind.NAMESPACE,
        TokenKind.PACKAGE,
        TokenKind.TRUE,
        TokenKind.FALSE,
        TokenKind.NULL,
        TokenKind.VOID,
        TokenKind.AND,
        TokenKind.OR,
        TokenKind.NOT,
        TokenKind.FUNCTION,
        TokenKind.OPTION,
        TokenKind.DEFAULT,
        TokenKind.EACH,
        TokenKind.FROM,
        TokenKind.TO,
        TokenKind.STEP,
        TokenKind.IN,
    }
)

TYPE_NAME_KINDS = frozenset(
    {
        TokenKind.BOOL,
        TokenKind.I8,
        TokenKind.I16,
        TokenKind.I32,
        TokenKind.I64,
        TokenKind.I128,
        TokenKind.U8,
        TokenKind.U16,
        TokenKind.U32,
        TokenKind.U64,
        TokenKind.U128,
        TokenKind.F32,
        TokenKind.F64,
        TokenKind.STRING_TYPE,
        TokenKind.INT_TYPE,
        TokenKind.FLOAT_TYPE,
        TokenKind.CHAR_TYPE,
        TokenKind.VOID,
    }
)

OPERATOR_KINDS = frozenset(
    {
        TokenKind.EQUALS,
        TokenKind.PLUS_EQUALS,
        TokenKind.MINUS_EQUALS,
        TokenKind.STAR_EQUALS,
        TokenKind.SLASH_EQUALS,
        TokenKind.PERCENT_EQUALS,
        TokenKind.LOGICAL_OR,
        TokenKind.LOGICAL_AND,
        TokenKind.BITWISE_OR,
        TokenKind.BITWISE_XOR,
        TokenKind.BITWISE_AND,
        TokenKind.EQUAL_EQUAL,
        TokenKind.NOT_EQUAL,
        TokenKind.LESS,
        TokenKind.LESS_EQUAL,
        TokenKind.GREATER,
        TokenKind.GREATER_EQUAL,
        TokenKind.SHIFT_LEFT,
        TokenKind.SHIFT_RIGHT,
        TokenKind.PLUS,
        TokenKind.MINUS,
        TokenKind.STAR,
        TokenKind.SLASH,
        TokenKind.PERCENT,
        TokenKind.BANG,
        TokenKind.TILDE,
        TokenKind.ARROW,
    }
)

PUNCTUATION_KINDS = frozenset(
    {
        TokenKind.LPAREN,
        TokenKind.RPAREN,
        TokenKind.LBRACKET,
        TokenKind.RBRACKET,
        TokenKind.LBRACE,
        TokenKind.RBRACE,
        TokenKind.SEMICOLON,
        TokenKind.COMMA,
        TokenKind.DOT,
        TokenKind.COLON,
        TokenKind.QUESTION,
    }
)

SPELLING_TO_TOKEN_KIND = {
    member.value: member
    for member in (*KEYWORD_KINDS, *TYPE_NAME_KINDS, *OPERATOR_KINDS, *PUNCTUATION_KINDS)
}


@dataclass(frozen=True)
class Token:
    kind: TokenKind | str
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

    def __post_init__(self) -> None:
        if isinstance(self.kind, TokenKind):
            return
        try:
            normalized = TokenKind(self.kind)
        except ValueError:
            return
        object.__setattr__(self, "kind", normalized)

    def is_word(self, word: str) -> bool:
        return self.lexeme == word

    def describe(self) -> str:
        escaped = self.lexeme.replace("\\", "\\\\").replace("'", "\\'").replace("\n", "\\n")
        return f"{self.kind} '{escaped}' {self.span.line}:{self.span.column}"
