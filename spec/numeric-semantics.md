# Arc 0.1 numeric semantics

- `int` is a signed 64-bit integer. Arithmetic overflow, division by zero, and remainder by zero are runtime errors in the reference evaluator.
- `float` is the host's IEEE-754-like double precision value. NaN and infinities are preserved by the host arithmetic implementation; conversion to `int` is checked and rejects non-finite or out-of-range values.
- Integer literals must fit signed 64-bit range.
- Mixed `int`/`float` arithmetic is rejected unless an explicit conversion is written.
- `int -> float` and `float -> int` are explicit conversions. `float -> int` truncates toward zero only when the value is finite and in range.
