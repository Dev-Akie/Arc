# Arc 0.1 numeric literal policy

Freeze numeric literal syntax, bases, separators, suffixes, exponents, and invalid literal diagnostics.

> **Authoritative task:** 37. Freeze numeric literal syntax, bases, separators,
> suffixes, exponents, and invalid literal diagnostics.

This file is the implementation-facing extract for Global Task 37. `Arc.md`
remains the authoritative language specification; this extract makes the
selected Arc 0.1 literal boundary precise enough for the lexer, formatter,
checker, and future typed compiler stages to test.

## Accepted forms

Arc 0.1 has four integer bases:

| Spelling | Base | Digit alphabet | Example | Value |
| --- | ---: | --- | --- | ---: |
| decimal | 10 | `0`–`9` | `1_000` | 1000 |
| binary | 2 | `0`–`1` | `0b1010` or `0B1010` | 10 |
| octal | 8 | `0`–`7` | `0o755` or `0O755` | 493 |
| hexadecimal | 16 | `0`–`9`, `a`–`f`, `A`–`F` | `0xFF` or `0XFF` | 255 |

An unprefixed leading zero does not select octal: `0123` is decimal 123. A
unary sign is never part of a numeric literal.
Hexadecimal floating-point notation is not part of Arc 0.1. The approved
floating forms are decimal and include:

```text
12.5       .5          1.          1.25e-4
1e3        1E+3        1_000.25_0  1.0e-3
```

At least one decimal digit must occur on one side of a decimal point. An
exponent is `e` or `E`, optionally followed by `+` or `-`, followed by one or
more decimal digits. An exponent makes the literal floating-point even when
there is no decimal point.

## Separators

The underscore separator is allowed only between two digits in the same digit
run. It is never allowed at the beginning or end of a run, doubled, directly
after a base prefix, directly before or after `.`, or directly before or after
the exponent marker or exponent sign.

```arc
var population = 1_000_000;
var mask = 0xFF_F0;
var fraction = 12_345.67_89e-2;
```

The base digit alphabet still applies when separators are present. Therefore
`0b102`, `0x_FF`, `1__0`, and `1e_3` are invalid literals rather than a valid
literal followed by another token.

## Suffixes and default types

The frozen suffix inventory is:

```text
i8  i16  i32  i64  i128
u8  u16  u32  u64  u128
f32 f64
```

Integer suffixes select signed or unsigned fixed-width integer types. `f32`
and `f64` select floating-point types; a decimal integer may use an `f32` or
`f64` suffix when a floating value is intended. Integer suffixes cannot be
attached to a floating spelling. A suffix is adjacent to the literal and is
not separated by whitespace.

An unsuffixed integer has contextual type; absent context its default is `int`
(the stable signed 64-bit type). An unsuffixed floating literal has contextual
type; absent context its default is `float` (the stable `f64` alias). A leading
`+` or `-` is a unary operator and is never part of the numeric token:
`-0x2A` tokenizes as `-` followed by the integer literal `0x2A`.

The Stage 0 bootstrap currently executes the default `int`/`float` forms and
the equivalent `i64`/`f64` spellings. It recognizes every frozen suffix in the
lexer and AST, but reports `ARC350` for fixed-width types not yet supplied by
the Stage 0 type checker. This is an honest bootstrap boundary, not a claim
that Python is Arc's permanent compiler or that the reference evaluator is
native compilation.

## Range and invalid-literal diagnostics

The lexer consumes a malformed numeric candidate as one unit so that invalid
digits and separators cannot silently split into valid-looking tokens.

| Code | Meaning | Examples |
| --- | --- | --- |
| `ARC109` | malformed numeric spelling: missing base digits, invalid base digit, invalid separator, malformed exponent, or malformed decimal shape | `0x`, `0b102`, `0o8`, `1__0`, `1e_3` |
| `ARC110` | unknown or incompatible numeric suffix | `1i7`, `1.0u8`, `1f128` |
| `ARC321` | unsuffixed/default integer is outside signed 64-bit range | `9223372036854775808` |
| `ARC350` | a recognized fixed-width suffix is not yet available in the Stage 0 checker | `1u8` on the current bootstrap |
| `ARC352` | floating literal is outside the finite `f64` range | `1e9999` |

The lexer reports a diagnostic rather than crashing or reading beyond the
candidate. The checker performs range validation after parsing. Future typed
stages will replace the Stage 0 `ARC350` boundary with the complete selected
width/range rules; they must preserve the source spelling and diagnostic
categories unless the authoritative specification is deliberately revised.

## Worked examples and relationships

`0x2A + 0b10 + 1_000` evaluates as `42 + 2 + 1000`, producing 1044. The
literal base changes representation, not the mathematical integer value.
`1.25e-4` means `1.25 × 10⁻⁴`; the exponent is decimal scientific notation,
not a bit shift. `-0x2A` first constructs 42 and then applies unary negation,
which keeps tokenization, precedence, and overflow checking separate.

```text
source spelling       lexer token/value       default kind
0xFF                  INT / 255               int
0b1010                INT / 10                int
1_000_000             INT / 1000000           int
12.5                  FLOAT / 12.5            float (f64)
1.25e-4               FLOAT / 0.000125        float (f64)
42i64                 INT / 42, suffix i64    i64 (Stage 0 alias int)
1.5f32                FLOAT / 1.5, suffix f32 f32 (future Stage 0 type)
```

## Common mistakes

1. Treating a leading sign as part of the literal; it is a unary operator.
2. Assuming `0123` is octal; Arc uses an explicit `0o` prefix.
3. Placing separators beside punctuation or the exponent marker.
4. Assuming hexadecimal floating-point notation or arbitrary suffix names are
   accepted.
5. Treating a lexically recognized `u8`/`f32` suffix as proof that the current
   Stage 0 checker implements that fixed-width type.
6. Treating the reference evaluator's value as native code generation; it is a
   separate semantic oracle while native backend and self-hosting work remain.

## Verification evidence

`tests/test_task_37_numeric_policy.py` verifies the definition, all approved
bases, separators, floating forms, exponents, suffix metadata, unary-sign
tokenization, invalid diagnostics, range boundaries, evaluator behavior, and
formatter round-tripping. Existing compiler and IR tests provide regression
coverage for the unchanged expression pipeline. The audit generator will
mark Task 37 `verified` only after this focused suite, the complete suite,
audit generation, documentation/link/toolchain gates, and `git diff --check`
pass.
