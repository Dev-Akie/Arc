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

## Other numeric boundaries

- `float` is the host's IEEE-754-like double precision value. NaN and infinities are preserved by the host arithmetic implementation; conversion to `int` is checked and rejects non-finite or out-of-range values. Task 48 owns the complete floating-point policy.
- Integer literals must fit signed 64-bit range.
- Mixed `int`/`float` arithmetic is rejected unless an explicit conversion is written.
- `int -> float` and `float -> int` are explicit conversions. `float -> int` truncates toward zero only when the value is finite and in range.
