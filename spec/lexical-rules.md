# SPDX-License-Identifier: Apache-2.0

# Arc 0.1 lexical rules

## Authoritative definition and scope

Global Task 62 in `Arc.md:8008` is:

> Write `spec/lexical-rules.md` with token definitions and examples.

This file is the normative lexical extract for Arc 0.1. `Arc.md` remains the
authoritative roadmap and language specification; the preceding policy
documents remain authoritative for their individual decisions:

- `spec/source-policy.md` owns UTF-8 decoding, BOM handling, newline
  normalization, and source-file identity.
- `spec/comment-policy.md` owns whitespace, indentation, comments, and
  documentation-comment attachment.
- `spec/identifier-policy.md` owns identifier characters, reserved words,
  contextual keywords, and naming conventions.
- `spec/numeric-literal-policy.md` owns numeric bases, separators, suffixes,
  exponents, ranges, and malformed-number diagnostics.
- `spec/Arc.ebnf` owns how the token stream is arranged into Arc 0.1 syntax.

The lexical layer converts one canonical source buffer into tokens. It does
not perform parsing, type checking, reference evaluation, IR lowering, native
code generation, or module discovery. Arc 0.1 accepts one source file per
invocation under Task 60; this document therefore describes one source buffer,
not a package-wide token stream.

## Source boundary and scanning order

The source loader first decodes strict UTF-8, removes one leading UTF-8 BOM,
normalizes CRLF to LF, and rejects a bare CR with `ARC005`. The lexer then
processes the canonical text from left to right. At each position it applies
the first applicable rule in this order:

1. Ignore a space, tab, or LF.
2. Retain a `///` documentation comment as one `DOC_COMMENT` token.
3. Skip a `//` line comment through LF or EOF.
4. Skip a `/* ... */` block comment through its first closing `*/`.
5. Scan the `r"..."` raw-string spelling before treating `r` as an
   identifier.
6. Scan an ASCII identifier or keyword.
7. Scan one complete numeric candidate and validate its base, separators,
   exponent, and suffix.
8. Scan a normal string or character literal.
9. Match the longest two-character operator before a one-character operator.
10. Match one punctuation character.
11. Report an unexpected character as `ARC100` and consume one source
    character so lexing can continue.

The longest-match rule applies to operators and numeric candidates. For
example, `>=` is one operator token, not `>` followed by `=`, and `0b102` is
one invalid numeric candidate, not a valid binary number followed by `2`.
Comments and literal contents are scanned before comment/operator characters
inside them can acquire token meaning.

## Token model

Each emitted token has the following observable fields in the Stage 0 token
model (`compiler/stage0/arc0/tokens.py`):

| Field | Meaning |
| --- | --- |
| `kind` | Stable category such as `IDENT`, `KEYWORD`, `INT`, `STRING`, or `EOF`; operators and punctuation use their own spelling as the kind. |
| `lexeme` | Exact source spelling consumed by the lexer, including prefixes, separators, suffixes, quotes, and escapes. |
| `span` | Source identity plus start/end source-buffer offsets and one-based line/column information. |
| `value` | Decoded identifier, numeric, string, character, or documentation-comment value when that category has one. |
| `interpolated` | `True` for normal strings and `False` for raw strings. |
| `numeric_base` | `2`, `8`, `10`, or `16` for numeric tokens. `None` otherwise. |
| `numeric_suffix` | The preserved fixed-width suffix, such as `i32` or `f64`, or `None`. |

The token kinds are:

| Kind | Definition | Example |
| --- | --- | --- |
| `EOF` | Zero-width end-of-source marker. | end of `return 0;` |
| `IDENT` | ASCII identifier that is not in either keyword inventory. | `answer`, `FileReader` |
| `KEYWORD` | Reserved or contextual word, matched case-sensitively. | `public`, `option`, `true` |
| `INT` | Valid integer spelling, with optional base and integer suffix metadata. | `0x2A`, `42i64` |
| `FLOAT` | Valid decimal floating spelling, with optional `f32`/`f64` metadata. | `1.25e-4`, `1.0f64` |
| `STRING` | Normal or raw double-quoted string; decoded value is retained. | `"Arc"`, `r"\\n"` |
| `CHAR` | Single-quoted Unicode scalar literal; decoded scalar is retained. | `'A'`, `'\\u{1F680}'` |
| `DOC_COMMENT` | Retained `///` comment with one optional leading space removed from `value`. | `/// Main entry` |
| `INVALID_NUMBER` | A complete malformed numeric candidate; diagnostics carry `ARC109` or `ARC110`. | `0b102`, `1i7` |
| operator spelling | A recognized operator uses its exact spelling as both `kind` and `lexeme`. | `==`, `+=`, `~` |
| punctuation spelling | A recognized delimiter uses its exact spelling as both `kind` and `lexeme`. | `(`, `]`, `;` |

An unexpected non-token character does not produce an `INVALID` token; it
produces an `ARC100` diagnostic and is consumed. This distinction lets the
lexer recover and report more than one independent error without pretending
that an invalid character has grammatical meaning.

## Whitespace and comments

Whitespace is token separation, not syntax. Spaces, horizontal tabs, and
canonical LF are ignored. Indentation never creates tokens, and braces—not
indentation—define blocks. A bare CR has already been rejected by the source
loader.

| Spelling | Token behavior | Example |
| --- | --- | --- |
| `// ... LF` | Discard through but not including LF. | `x = 1; // note` |
| `// ... EOF` | Discard through end of source. | `x = 1; // final note` |
| `/// ...` | Emit one `DOC_COMMENT`; retain the line content. | `/// Entry point` |
| `/* ... */` | Discard through the first `*/`; may span lines and does not nest. | `/* explanation */` |
| `/** ... */` | Ordinary block comment, not a documentation token. | `/** not attached */` |

An unterminated block comment emits `ARC101`. Comment markers inside a
string or character literal are literal characters. Consecutive documentation
tokens may attach to the next declaration according to the separate comment
policy; the lexer itself only retains the token and its decoded content.

## Identifiers and keywords

Arc 0.1 uses the ASCII-only identifier policy:

```text
identifier-start  = "A" … "Z" | "a" … "z" | "_" ;
identifier-continue = identifier-start | "0" … "9" ;
identifier = identifier-start , { identifier-continue } ;
```

Identifiers are case-sensitive. `answer`, `Answer`, and `ANSWER` are three
different spellings. `item2` is one identifier; `2items` begins with an
integer token and is not an identifier. Non-ASCII identifier characters and
backtick-quoted names are rejected by the current Arc 0.1 boundary. UTF-8 is
still valid in source and string/character values.

The reserved inventory is exactly:

```text
var const type record struct class enum interface trait property
public private protected internal static virtual abstract final
extends implements new this super as is
if else switch repeat while do break continue return
throw try catch finally defer guard using assert
async await spawn yield move borrow mut unsafe throws extern
import export namespace package
true false null void and or not function
```

The contextual inventory is lexically reserved but receives grammar meaning
in specific constructs:

```text
option default each from to step in
```

Both inventories produce `KEYWORD` tokens and are case-sensitive. `if` is a
keyword while `If` is an `IDENT`. Words such as `case`, `match`, `for`, `loop`,
`fallthrough`, `web`, and `component` remain identifiers in this edition.

## Operators and punctuation

The lexer recognizes these two-character operators before any one-character
operator:

| Spelling | Example |
| --- | --- |
| `==` | `left == right` |
| `!=` | `left != right` |
| `<=` | `left <= right` |
| `>=` | `left >= right` |
| `&&` | `ready && enabled` |
| `||` | `ready || fallback` |
| `+=` | `total += value` |
| `-=` | `total -= value` |
| `*=` | `total *= factor` |
| `/=` | `total /= divisor` |
| `%=` | `total %= modulus` |
| `<<` | `value << amount` |
| `>>` | `value >> amount` |
| `->` | `text -> int` |

The one-character operator inventory is:

| Spelling | Role in the lexical contract |
| --- | --- |
| `+` | addition or unary plus |
| `-` | subtraction or unary minus |
| `*` | multiplication |
| `/` | division |
| `%` | remainder |
| `<` | less-than |
| `>` | greater-than |
| `=` | assignment |
| `!` | logical negation |
| `&` | selected bitwise-and syntax |
| `\|` | selected bitwise-or syntax |
| `^` | selected bitwise-xor syntax |
| `~` | selected bitwise-not syntax |

The selected shift operators `<<` and `>>` are matched as two-character
tokens before the one-character `<` and `>` forms. Their integer typing,
overflow, and shift-count semantics remain governed by the Arc 0.1 operator
policy and later integer implementation tasks; this lexical rule only defines
their token boundary.

The selected bitwise operators are lexical Arc 0.1 forms even though their
temporary Stage 0 typing, evaluation, and lowering remain later work under
the Task 43 policy boundary. This document does not turn them into a claim of
native or reference-evaluator support.

Punctuation is:

| Spelling | Typical use |
| --- | --- |
| `(` `)` | grouping, calls, and conditions |
| `{` `}` | blocks, switch options, and interpolation source text |
| `[` `]` | array literals and indexing |
| `;` | simple and completed-block statement terminators |
| `,` | argument, parameter, and array separators |
| `.` | member access and decimal literal spelling |
| `:` | declaration/type and switch syntax |
| `?` | reserved punctuation for later grammar use |

## Numeric literal tokens

Numeric scanning retains the exact lexeme and produces `INT` or `FLOAT` with
`numeric_base` and `numeric_suffix` metadata. The approved integer prefixes
are `0b`/`0B`, `0o`/`0O`, and `0x`/`0X`; an unprefixed number is decimal and a
leading zero does not select octal. Decimal floating forms include `12.5`,
`.5`, `1.`, `1e3`, and `1.25e-4`. Separators are allowed only between digits
in one run.

The suffix inventory is:

```text
i8 i16 i32 i64 i128
u8 u16 u32 u64 u128
f32 f64
```

A leading `+` or `-` is a separate operator token. Thus `-0x2A` is `-`,
`INT("0x2A")`, not one signed-number token.

| Source | Token sequence and metadata | Decoded value |
| --- | --- | ---: |
| `42` | `INT`, base 10, no suffix | 42 |
| `0b1010` | `INT`, base 2, no suffix | 10 |
| `0o755` | `INT`, base 8, no suffix | 493 |
| `0xFF` | `INT`, base 16, no suffix | 255 |
| `1_000` | `INT`, base 10, no suffix | 1000 |
| `12.5` | `FLOAT`, base 10, no suffix | 12.5 |
| `1.25e-4` | `FLOAT`, base 10, no suffix | 0.000125 |
| `42i32` | `INT`, base 10, suffix `i32` | 42 |
| `1.5f32` | `FLOAT`, base 10, suffix `f32` | 1.5 |

Malformed numeric candidates remain one `INVALID_NUMBER` token. `ARC109`
covers invalid base digits, missing digits, separators, decimal shapes, and
exponents; `ARC110` covers unknown or incompatible suffixes. Later semantic
range checks use `ARC321`, `ARC350`, or `ARC352` as documented by the numeric
policy.

## String and character tokens

Normal strings use double quotes. The supported simple escapes are `\n`,
`\r`, `\t`, `\\`, and `\"`; Unicode scalar escapes use `\u{HEX}`. Normal
strings retain a decoded `value` and validate balanced interpolation braces:

```arc
"plain text"
"line\nnext"
"Hello, {name}!"
"literal braces: {{ and }}"
"rocket: \u{1F680}"
```

The raw form is `r"..."`. Backslashes, braces, and interpolation-looking
text are value characters; `interpolated` is false:

```arc
r"\n is two characters"
r"{not an expression}"
```

Normal and raw strings cannot contain a physical LF. `ARC102` reports a
newline, `ARC103` an invalid Unicode escape/scalar, `ARC104` an invalid simple
escape, `ARC105` an unterminated string, and `ARC108` unbalanced or empty
interpolation.

Character tokens use single quotes and contain exactly one Unicode scalar
after escape processing:

```arc
'A'
'\n'
'\u{1F680}'
'\\'
'\''
```

`ARC106` covers an unterminated character; `ARC107` covers a character with
zero or multiple scalars. A string index yields a Unicode `char` value rather
than a partial UTF-8 byte; byte and grapheme operations are explicit later
APIs.

## Tokenization examples

For this source:

```arc
/// entry
public int main() { return 0x2A + 1_000; };
```

the meaningful token sequence is:

```text
DOC_COMMENT("/// entry")
KEYWORD("public") KEYWORD("int") IDENT("main")
PUNCTUATION("(") PUNCTUATION(")") PUNCTUATION("{")
KEYWORD("return") INT("0x2A", base=16) OPERATOR("+")
INT("1_000", base=10) PUNCTUATION(";") PUNCTUATION("}")
PUNCTUATION(";") EOF
```

The compact spelling-oriented representation is:

```text
DOC_COMMENT public int main ( ) { return 0x2A + 1_000 ; } ; EOF
```

`(` and `)` are punctuation tokens whose `kind` and `lexeme` are their
one-character spellings. Whitespace and the documentation token's attachment
to `main` are separate concerns: the lexer retains the documentation token;
the parser/AST policy decides attachment.

For `a>=b && c!=d`, longest matching produces:

```text
IDENT(a) >= IDENT(b) && IDENT(c) != IDENT(d) EOF
```

not `>` plus `=`, nor `!` plus `=`. For `-0x2A`, it produces `-`, `INT`,
`EOF` after the integer's base metadata is decoded.

## Invalid lexical forms

| Source | Result | Diagnostic |
| --- | --- | --- |
| `@` | no invalid token; consume one character | `ARC100` unexpected character |
| `/* never closes` | no comment token; scan reaches EOF | `ARC101` unterminated block comment |
| `"line` followed by LF | partial `STRING` recovery | `ARC102` newline in string |
| `"\\q"` | `STRING` recovery | `ARC104` invalid escape |
| `'ab'` | `CHAR` recovery | `ARC107` not exactly one scalar |
| `0b102` | one `INVALID_NUMBER` | `ARC109` malformed numeric |
| `1i7` | one `INVALID_NUMBER` | `ARC110` unknown/incompatible suffix |
| `"{ }"` | `STRING` token with diagnostic | `ARC108` empty interpolation expression |
| `éclair` as a name | `é` is rejected; later text is recovered lexically | `ARC100` unsupported identifier character |

The lexer records diagnostics in source order and continues where recovery is
safe. A successful tokenization is not a successful parse or type check.

## Source-span metadata

Every emitted token carries the source path, start/end source-buffer offsets,
one-based starting line/column, and computed ending line/column. The EOF token
is zero-width at the final cursor. Documentation comments and literals span
their entire source spelling. The Stage 0 implementation stores offsets in
the canonical Python text buffer; future native/self-hosted front ends must
preserve the same observable file/line/column contract and make any
byte-offset refinement explicit in the authoritative specification.

## Verification boundary

`tests/test_task_62_lexical_rules.py` verifies this exact Task 62 definition,
the complete token-kind inventory, every lexer operator/punctuation/keyword
spelling, valid token metadata, raw-string behavior, source spans, and stable
invalid diagnostics. Existing Task 32, 33, 35, and 37 tests remain regression
evidence for their specialized policy decisions.

The current tests exercise the temporary Python Stage 0 lexer and the
separate reference evaluator only where existing integration tests require it.
They do not describe lexing or evaluation as native compilation. Python
remains a temporary Stage 0 bootstrap; native code generation, an Arc-written
compiler, and self-hosting remain later roadmap work.
