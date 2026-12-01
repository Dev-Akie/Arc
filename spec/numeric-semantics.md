# Arc 0.1 fixed-width numeric semantics

> **Authoritative definition:** “Write `spec/numeric-semantics.md` with
> fixed-width arithmetic and floating-point policy.” (`Arc.md:8011`, Global
> Task 65)

Verbatim Task 65 sentence: **Write `spec/numeric-semantics.md` with fixed-width arithmetic and floating-point policy.**

## Task 65 decision

This document is the normative Arc 0.1 numeric contract. It consolidates the
integer edge rules frozen by Global Task 47 and the floating-point rules frozen
by Global Task 48, then adds the complete fixed-width inventory and the
relationship between a source type's width and its arithmetic. A host language
must not silently widen, wrap, or replace these rules with whatever its native
integer or floating-point operations happen to do.

## Fixed-width integer inventory

Arc 0.1 has the following integer types. Signed values use two's-complement
representation; unsigned values range from zero through the maximum shown.
The signed integer and unsigned integer families are distinct types.
The beginner-facing `int` spelling is the canonical alias for `i64` and
`float` is the canonical alias for `f64`. The aliases do not introduce a
second arithmetic width.

| Type | Signed/unsigned | Minimum | Maximum | Width |
| --- | --- | ---: | ---: | ---: |
| `i8` | signed | -2^7 | 2^7 - 1 | 8 bits |
| `i16` | signed | -2^15 | 2^15 - 1 | 16 bits |
| `i32` | signed | -2^31 | 2^31 - 1 | 32 bits |
| `i64` / `int` | signed | -2^63 | 2^63 - 1 | 64 bits |
| `i128` | signed | -2^127 | 2^127 - 1 | 128 bits |
| `u8` | unsigned | 0 | 2^8 - 1 | 8 bits |
| `u16` | unsigned | 0 | 2^16 - 1 | 16 bits |
| `u32` | unsigned | 0 | 2^32 - 1 | 32 bits |
| `u64` | unsigned | 0 | 2^64 - 1 | 64 bits |
| `u128` | unsigned | 0 | 2^128 - 1 | 128 bits |

The source type is part of an expression's type identity. Arc does not
implicitly promote `i32` to `i64`, mix signed and unsigned operands, or choose
a wider type because a host operation would be convenient. An operation whose
operands have different numeric types requires an explicit conversion first.

## Integer arithmetic policy

- Addition, subtraction, and multiplication are checked for the selected
  width. A result outside the type's range raises a language-defined overflow
  failure; it never silently wraps or becomes an arbitrary-precision value.
- Arc 0.1 has no implicit wrapping mode and no wrapping operator. A future
  wrapping operation would need its own syntax, specification, diagnostics,
  and tests.
- Signed division truncates toward zero and signed remainder is
  `a - (a / b) * b`, so the remainder has the dividend's sign or is zero.
  Unsigned division and remainder use nonnegative quotient/remainder rules.
- Division by zero and remainder by zero are runtime failures before the
  arithmetic operation is attempted. `INT_MIN / -1` is an overflow because
  its mathematical quotient is not representable; `INT_MIN % -1` is zero.
- Literal values must fit their declared/frozen width. The temporary Stage 0
  evaluator currently executes the canonical `int`/`i64` path and reports
  `ARC439` for its checked signed-64 overflow, `ARC423` for division by zero,
  and `ARC424` for remainder by zero.

Worked examples:

```text
i8  127 + 1       -> checked overflow (not -128)
i8 -128 / -1      -> checked overflow
i16 -7 / 3        -> -2
i16 -7 % 3        -> -1
u8  255 + 1       -> checked overflow (not 0)
u8  7 / 3          -> 2, remainder 1
```

## Floating-point inventory and behavior

`f32` is IEEE-754 binary32 and `f64`/`float` is IEEE-754 binary64. Both use
round-to-nearest, ties-to-even for representable results. Signed zero,
subnormal values, positive and negative infinity, and NaN are distinct values
of the corresponding format. Arithmetic may produce infinity or NaN according
to IEEE-style rules, but Arc's checked zero-divisor rule still makes division
or remainder by either signed zero a runtime failure (`ARC423` or `ARC424`).

NaN is unordered: comparisons with NaN are false except `!=`, which is true.
`+0.0 == -0.0` is true. Same-sign infinities compare equal and order beyond
finite values. Floating remainder follows the dividend-sign `fmod` rule;
invalid non-finite remainder operands produce NaN after the explicit zero
divisor check.

Float conversions are explicit. Integer-to-float conversion rounds to the
target format. Float-to-integer conversion truncates toward zero only for a
finite, representable result; NaN, infinity, and out-of-range values fail with
`ARC427` on the supported Stage 0 path. Text conversion accepts finite decimal
text and case-insensitive `nan`, `inf`, and `infinity` spellings with an
optional sign; invalid text or finite-range overflow fails with `ARC430`.
Float-to-string uses lowercase `nan`, `inf`, and `-inf`, preserves `-0.0`,
and uses a shortest round-tripping decimal representation for finite values.

## Numeric relationships and conversion examples

```arc
public int main() {
    var ratio = ("1.5" -> f64);       // explicit text-to-f64 conversion
    var rounded = ((ratio + 0.5) -> int); // explicit truncating conversion
    return rounded;                    // 2
};
```

The expression `1 + 0.5` is not accepted merely because a host language can
coerce it; write an explicit conversion. Likewise, converting an `i64` value
to a narrower integer must be explicit and must check representability. A
conversion does not change the arithmetic policy of the target type.

## Implementation and evidence boundary

`compiler/stage0/arc0/semantics.py` registers the complete named fixed-width
inventory and canonical `int`/`float` aliases. The temporary Stage 0 evaluator
executes the tested signed-64 and floating subset with checked edges; its IR
currently erases integer/floating widths, so it is not evidence of a native
width-preserving backend. The separate reference evaluator is semantic
evidence, not the actual compiler.

This task is **not native compilation**. Python remains only the temporary
Stage 0 bootstrap; the reference evaluator remains separate from
compiler/native compilation; selected fixed-width native ABI behavior, native
code generation, an Arc-written compiler, evaluator/native equivalence, and
self-hosting remain later work. The normative rules above must be preserved by
those future implementations rather than retrofitted from host behavior.

# Arc 0.1 numeric semantics

## Global Task 47 integer policy

The authoritative Task 47 definition is: “Freeze integer overflow behavior,
division/remainder behavior, divide-by-zero behavior, and checked versus
wrapping arithmetic policy.”

Task 47 freezes integer overflow behavior, division/remainder behavior,
divide-by-zero behavior, and checked versus wrapping arithmetic policy.

The normative integer policy is:

- `int` is a signed 64-bit two's-complement value with the mathematical range
  `-2^63` through `2^63 - 1` (`-9223372036854775808` through
  `9223372036854775807`).
- Every `int` `+`, `-`, and `*` operation is checked. A result outside that
  range raises runtime diagnostic `ARC439` (`signed 64-bit integer overflow`).
  It does not silently become a Python arbitrary-precision value, wrap modulo
  `2^64`, or truncate to a smaller value.
- Integer division truncates toward zero. For example, `-7 / 3` is `-2` and
  `7 / -3` is `-2`.
- Integer remainder is defined from truncation-toward-zero division as
  `a % b = a - (a / b) * b`. The remainder therefore has the sign of the
  dividend (or is zero): `-7 % 3` is `-1`, and `7 % -3` is `1`.
- Integer division by zero raises `ARC423` (`division by zero`), and integer
  remainder by zero raises `ARC424` (`remainder by zero`). These checks happen
  before attempting the arithmetic operation.
- The `INT_MIN / -1` quotient is mathematically `2^63`, outside the `int`
  range, and therefore raises `ARC439`. `INT_MIN % -1` is zero and is valid
  because its remainder is representable; the quotient is not materialized as
  an `int` result for the remainder operation.
- Checked arithmetic is the only Arc 0.1 integer arithmetic policy. No wrapping operator or implicit
  wrapping mode is part of this language edition. A future wrapping operation
  would need an explicit, separately specified operator and tests; it must not
  be inferred from host-language behavior.

The reference evaluator remains separate from compiler and native compilation.
Its checked arithmetic is executable evidence for the Arc 0.1 contract, not a
claim that Python is Arc's permanent compiler or that an unavailable native
backend has already implemented these traps. Future IR/native work must either
preserve the same checks or lower them to an equivalent target-defined trap.

## Global Task 48 floating-point policy

The authoritative Task 48 definition is: “Freeze floating-point behavior,
conversions, comparisons, and the handling of NaN and infinities.”

Arc 0.1 freezes the following floating-point behavior:

- The beginner-facing `float` spelling and the `f64` spelling denote IEEE-754
  binary64 values. Finite literals and results use round-to-nearest, ties-to-even,
  with signed zero, subnormal values, positive/negative infinity, and NaN
  as distinct runtime representations. The language-level `f32` type remains
  the IEEE-754 binary32 type with the same rounding rule; the temporary Stage 0
  IR currently erases the width to its single floating lane and does not claim
  native f32 execution.
- Finite `+`, `-`, `*`, and `/` use the target floating format's IEEE-style
  result and may produce signed zero, infinity, or NaN. NaN is unordered and
  propagates through arithmetic. Arc retains its checked zero-divisor policy:
  `float / ±0.0` raises `ARC423`, and `float % ±0.0` raises `ARC424`, rather
  than silently adopting a host's infinity result.
- Floating remainder is the truncation-based `fmod` operation: a nonzero
  remainder follows the dividend's sign. Invalid non-finite `fmod` operands
  produce NaN; the explicit zero-divisor diagnostic still takes precedence.
- Equality follows IEEE unordered comparison: every comparison involving NaN
  is false except `!=`, which is true. `+0.0 == -0.0` is true. Infinities
  compare larger or smaller than every finite value according to their sign,
  and equal to the same-signed infinity.
- Numeric conversions are explicit. Integer-to-float conversion rounds to the
  target format; float-to-`int` truncates toward zero only for a finite value in
  the signed 64-bit range and raises `ARC427` for NaN, infinity, or an
  out-of-range value. `string -> float` accepts finite decimal text plus the
  case-insensitive spellings `nan`, `inf`, and `infinity` with an optional sign;
  invalid text and finite-range overflow raise `ARC430`.
- Float-to-string uses stable lowercase `nan`, `inf`, and `-inf` spellings and
  preserves `-0.0`; finite values use the host's shortest round-tripping
  decimal spelling. This formatting policy is observable through `print` and
  interpolation.

The float policy is intentionally explicit where raw IEEE behavior would be
unsafe for a language runtime: zero divisors are Arc runtime errors even though
some IEEE hardware operations produce infinity or NaN. No host-language
implementation detail may silently change these decisions.

## Other numeric boundaries

- Task 48 above is the complete Arc 0.1 floating-point policy. It supersedes
  the earlier shorthand that described `float` only as a host IEEE-754-like
  value.
- Integer literals must fit signed 64-bit range.
- Mixed `int`/`float` arithmetic is rejected unless an explicit conversion is written.
- `int -> float` and `float -> int` are explicit conversions. `float -> int` truncates toward zero only when the value is finite and in range.
