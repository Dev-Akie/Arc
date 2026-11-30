# Global Task 39 — primitive type policy

Freeze primitive types for Arc 0.1: `bool`, fixed-width signed integers,
fixed-width unsigned integers, `f32`, `f64`, and `string`.

Status: `verified`

Authoritative definition: `Arc.md:7979`

> Freeze primitive types for Arc 0.1: `bool`, fixed-width signed integers,
> fixed-width unsigned integers, `f32`, `f64`, and `string`.

## Frozen Arc 0.1 inventory

The required primitive inventory is closed for the Arc 0.1 edition:

| Family | Frozen names | Contract |
| --- | --- | --- |
| Boolean | `bool` | Two logical values, `true` and `false`. |
| Signed integer | `i8`, `i16`, `i32`, `i64`, `i128` | Two's-complement integers with the named bit width. |
| Unsigned integer | `u8`, `u16`, `u32`, `u64`, `u128` | Non-negative integers with the named bit width. |
| Binary floating point | `f32`, `f64` | IEEE-754 binary values with the named precision. |
| Text | `string` | UTF-8 text with Arc's Unicode-scalar indexing policy. |

The width and precision names are part of the language type identity, not
comments or platform-dependent aliases. A target must preserve their stated
width/precision when the native type and runtime tasks are implemented.

## Preserved beginner aliases

Existing verified syntax uses `int` and `float`, including the exact Task 38
entry point `public int main()`. They remain stable beginner-facing source
spellings for the `i64` and `f64` representations:

| Source spelling | Stable representation | Exact-spelling caveat |
| --- | --- | --- |
| `int` | signed 64-bit integer (`i64`) | `main` must use the literal spelling `int`. |
| `float` | `f64` | It remains a convenience spelling, not a second precision. |

The Stage 0 type compatibility relation treats these aliases as the same
representation for ordinary declarations and function signatures, while the
entry-point checker keeps the exact `int` spelling required by Task 38.

## Scope boundary

The temporary Python Stage 0 front end now registers every frozen primitive name, parses
the names in the authoritative grammar, checks them in function signatures,
and classifies integer and floating families for the existing expression
rules. The current bootstrap IR maps all integer widths to its single integer
lane and both floating widths to its single floating lane. Width-specific
range/overflow behavior, f32 rounding, native ABI layout, and numeric-suffix
execution remain later numeric-semantics and backend work; this record does
  not relabel that partial representation as complete native type semantics.
  This is not native compilation.

`char`, `byte`, `void`/`unit`, and `null` are intentionally outside this
Task 39 inventory. Their inclusion or deferral is the separate Task 40
decision. The existing Stage 0 `char` and `void` subset remains preserved for
the earlier verified front-end contracts until that decision is recorded.

## Evidence matrix

| Requirement | Evidence |
| --- | --- |
| `bool` | `TYPE_REGISTRY` and `PRIMITIVE_TYPE_NAMES` register `bool`; type-spec and focused tests cover it. |
| Fixed-width signed integers | `i8`, `i16`, `i32`, `i64`, and `i128` are registered, accepted by the parser, and exercised in a typed function signature. |
| Fixed-width unsigned integers | `u8`, `u16`, `u32`, `u64`, and `u128` are registered, accepted by the parser, and exercised in a typed function signature. |
| `f32` and `f64` | Both names are registered and accepted in typed signatures; the bootstrap width-erasure boundary is explicit. |
| `string` | `string` remains in the frozen registry and typed-signature checks; existing string/interpolation/Unicode tests remain green. |
| Authoritative syntax | `spec/Arc.ebnf` lists the complete primitive type-name set and `spec/type-system.md` gives the normative inventory and alias rule. |
| Existing entry point | `public int main()` remains accepted while `public i64 main()` is rejected with `ARC306`. |

## Verification record

Test-first work added `tests/test_task_39_primitive_types.py` before this
record existed. Its initial red run failed during import because the frozen
type registry API was absent. After the registry, parser type-name inventory,
grammar, and specification were updated, the focused suite passed all 4 tests.
The complete test suite, generated audit, documentation links, Stage 0
manifest, toolchain lock, and `git diff --check` are required before the task
is committed as verified. Python remains only the temporary Stage 0 bootstrap;
the evaluator remains separate from compiler/native compilation; and no
self-hosting claim follows from this type-inventory freeze.
