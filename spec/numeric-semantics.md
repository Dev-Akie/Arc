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
