# Task 36 — String and Unicode policy

## Authoritative definition

> **Task 36:** Freeze string literal quoting, escape sequences, raw strings if supported, interpolation rules, and Unicode indexing semantics.

The exact definition is preserved from `Arc.md`. This task freezes the
language contract; it does not claim that the Stage 0 Python bootstrap is the
permanent compiler implementation.

## Decision and scope

Arc 0.1 uses double-quoted normal strings, the finite escape set documented in
`spec/string-policy.md`, and single-quoted one-scalar characters. Arc 0.1 also
supports `r"..."` raw strings. Normal strings interpolate balanced braces around
`{expression}`
segments; doubled `{{` and `}}` are literal braces. Raw strings preserve every
character between their quotes and never interpolate.

String indexing is Unicode-scalar indexing and returns `char`; it is not byte
indexing and not grapheme-cluster indexing. The future `Arc.Text` API owns
grapheme operations, while explicit byte APIs remain distinct.

## Required-topic evidence

| Requirement | Frozen rule | Evidence |
| --- | --- | --- |
| String quoting | Normal strings use `"..."`; raw strings use `r"..."`; both are single-line in Arc 0.1. | `spec/string-policy.md`; lexer tests |
| Escape sequences | Exactly `\n`, `\r`, `\t`, `\\`, `\"`, `\u{HEX}` for strings, plus `\'` for chars; scalar validity is checked. | `compiler/stage0/arc0/lexer.py`; malformed-escape tests |
| Raw strings | Backslashes and braces are literal; interpolation and escape processing are disabled. | `Token.interpolated`; raw-string tests; formatter test |
| Interpolation | Single braces delimit balanced expressions; doubled braces are literal; raw strings bypass interpolation. | `find_interpolation_end`; ARC108 tests; evaluator comparison |
| Unicode indexing | `string[index]` returns one Unicode scalar as `char`; `.length` counts scalars; no partial UTF-8 bytes. | semantic/lowering/IR updates; `A😀B` evaluator test |
| Grapheme distinction | Grapheme operations are separate future `Arc.Text` APIs. | normative policy and worked example |
| Byte distinction | Byte-level access is separate and never substituted for scalar indexing. | normative policy and worked example |

## Worked examples

### Escapes

```arc
"A\n\t\\\u{1F600}"
```

The value contains `A`, a line feed, a tab, a backslash, and `😀`. A surrogate
escape such as `"bad\u{D800}"` is rejected with `ARC103`; `\q` is rejected with
`ARC104`.

### Raw text and interpolation

```arc
var name = "Arc";
print("Hello {name} {{literal}}!"); // Hello Arc {literal}!
print(r"C:\\Arc\\{name}\\n");       // C:\\Arc\\{name}\\n
```

The second print does not substitute `name`, decode `\\`, or turn `\\n` into a
line feed. A normal string with `{name` or a stray `}` is a lexical `ARC108`
error. Nested expression braces are matched before the evaluator parses the
embedded expression.

### Scalar indexing versus bytes and graphemes

```text
"A😀B"
  scalar index:  0     1     2
  scalar:        A     😀     B
  UTF-8 bytes:   41   F0 9F 98 80   42
```

`text[1]` returns `😀` as one `char`, and `text.length` is `3`. It does not
return byte `F0`, and it does not promise a user-perceived grapheme cluster.

## Common mistakes and misconceptions

1. Treating a UTF-8 byte as a `char`. Arc `char` is one Unicode scalar.
2. Treating scalar indexing as grapheme indexing. Combining marks and emoji
   sequences require the future text API when user-perceived clusters matter.
3. Assuming every backslash escape is accepted. The escape set is closed.
4. Assuming braces are always interpolation. `{{` and `}}` are literal pairs,
   and raw strings do not interpolate.
5. Assuming raw strings decode `\n` or `\\`. They preserve those characters.
6. Treating the Stage 0 evaluator as native compilation. It is a reference
   execution path while the Arc compiler progresses toward native codegen and
   eventual self-hosting.

## Verification evidence

Test-first evidence was added in `tests/test_task_36_string_policy.py` before
the implementation changes. The tests cover the authoritative definition,
escape decoding, raw preservation, balanced interpolation, malformed escapes,
character scalar validation, Unicode-scalar indexing, bounds failures, and
formatter round-tripping. The focused test command and complete-suite result
are recorded in the task tracker and project note after the green run.

## Implementation boundary

The Stage 0 Python lexer, parser, type checker, formatter, reference evaluator,
and typed-IR seam implement this policy for the current bootstrap. The
reference evaluator remains separate from native compilation. No Python code is
presented as Arc's permanent compiler; the roadmap still requires native code
generation followed by an Arc implementation of the compiler and self-hosting.

