# Arc 0.1 string, character, and Unicode policy

> **Authoritative task:** 36. Freeze string literal quoting, escape sequences, raw strings if supported, interpolation rules, and Unicode indexing semantics.

This record is the normative Arc 0.1 freeze for the string boundary. The
language specification in `Arc.md` remains authoritative; this file makes the
selected Stage 0 subset explicit and testable.

## Quoting and escapes

- A normal string is double-quoted: `"..."`.
- A normal string is single-line. A literal newline is rejected with `ARC102`.
- The supported escape set is exactly `\n`, `\r`, `\t`, `\\`, `\"`, and
  `\u{HEX}`. `HEX` must name one Unicode scalar value.
- `\u{D800}` through `\u{DFFF}` are rejected because UTF-16 surrogate code
  points are not Unicode scalar values. Values above `U+10FFFF` are rejected.
- A character is single-quoted: `'...'`; after escape processing it contains
  exactly one Unicode scalar value. It uses the same escape set plus `\'`.
- Backslash-brace escapes are not part of the normal-string escape set. Literal
  braces use doubled braces instead.

## Raw strings

Arc 0.1 supports the `r"..."` raw-string spelling. A raw string is single-line,
does not process escapes, and does not interpolate. Its value contains the
characters between the quotes exactly as written, including backslashes and
braces. A quote terminates it; a raw string that needs a quote must use a future
raw-string form that is not yet part of Arc 0.1.

```arc
r"C:\\Arc\\{name}\\n"   // value: C:\\Arc\\{name}\\n
"line\nnext"             // value contains one LF
```

## Interpolation and brace balance

Normal strings are interpolation streams with balanced braces. A single `{` starts one embedded Arc
expression and its matching single `}` ends it. Matching is balanced, so nested
braces in the expression are counted; braces inside embedded quoted strings do
not affect the match. Empty and unbalanced interpolations are rejected with
`ARC108` during lexing. Raw strings never enter this rule.

- `"Hello {name}"` evaluates the expression `name`.
- `"{{literal}}"` produces `{literal}`.
- `"A {{ and }} B"` produces `A { and } B`.

The Stage 0 reference evaluator parses and evaluates each interpolation
expression separately. That evaluator is a reference execution path, not the
native compiler and not evidence of native code generation.

## Unicode indexing semantics

- Arc `string` values are immutable UTF-8 text at the language boundary.
- `string[index]` uses a zero-based Unicode-scalar index and returns `char`.
  It never returns a partial UTF-8 byte sequence.
- `string.length` counts Unicode scalar values in the Stage 0 subset.
- A Unicode scalar is a code point from `U+0000` through `U+10FFFF` excluding
  the surrogate range `U+D800..U+DFFF`.
- Unicode grapheme-cluster operations are intentionally separate from scalar
  indexing and belong to the future `Arc.Text` API.
- Explicit byte-oriented APIs are separate from `string[index]` and are not
  silently substituted for scalar indexing.
- A negative or out-of-range index raises the existing runtime diagnostic
  `ARC412`.

For example, `"A😀B"` has three scalar indices:

```text
scalar index:  0     1     2
value:         A     😀     B
UTF-8 bytes:   41   F0 9F 98 80   42
```

Index `1` returns the complete `😀` scalar; it cannot return one of its four
UTF-8 bytes. A future grapheme API may treat a sequence such as `e` plus a
combining mark as one user-perceived character, but that is deliberately not
what scalar indexing means.

## Stable diagnostics

| Code | Condition |
| --- | --- |
| `ARC102` | newline in a normal or raw string |
| `ARC103` | malformed or non-scalar `\u{HEX}` escape |
| `ARC104` | unsupported escape sequence |
| `ARC105` | unterminated string or raw string |
| `ARC107` | character is not exactly one Unicode scalar |
| `ARC108` | unbalanced or empty interpolation braces |
| `ARC412` | runtime string/array index is outside bounds |

