# Global Task 48 — floating-point policy

Status: `verified` after the focused, compiler/IR, complete-suite, audit,
project-board, toolchain, and clean-tree gates recorded below.

## Exact authoritative definition

Arc.md defines Task 48 as:

> Freeze floating-point behavior, conversions, comparisons, and the handling of NaN and infinities.

This record preserves the exact definition and closes the Arc 0.1 floating-
point decisions. The reference evaluator remains separate; this record is not native compilation and does not describe interpretation as native compilation.

## Frozen Arc 0.1 behavior

### Format, precision, and special values

The source spelling `float` and its `f64` alias denote IEEE-754 binary64. A
binary64 value has a sign bit, an 11-bit exponent, and a 52-bit stored
significand fraction (53 significant bits for normal values). Finite results
use round-to-nearest, ties-to-even. Signed zero, subnormal values, positive and
negative infinity, and NaN are part of the value model.

The language inventory also includes `f32`, which is IEEE-754 binary32 with a
sign bit, 8-bit exponent, and 23-bit fraction, using the same default rounding
rule. The current Python Stage 0 and typed IR intentionally erase the width to
one floating lane; this is a bootstrap limitation, not a claim that native f32
execution already exists. The `float`/`f64` behavior below is executable in the
current reference path.

### Arithmetic and remainder

For finite operands, `+`, `-`, `*`, and `/` produce the correctly rounded
format result, subject to the Arc zero-divisor rule. NaN participates in the
usual unordered/propagating behavior, and infinities follow signed IEEE-style
arithmetic for operations that have a defined result. Floating-point overflow
is not an integer-style `ARC439` trap; it produces a signed infinity. Invalid
operations such as infinity minus infinity produce NaN.

Arc deliberately checks zero divisors before floating arithmetic:

| Operation | Result |
| --- | --- |
| `x / +0.0` or `x / -0.0` | `ARC423` division by zero |
| `x % +0.0` or `x % -0.0` | `ARC424` remainder by zero |

This is a language safety decision even though an unconstrained IEEE hardware
division may produce infinity or NaN. It preserves the Task 47 diagnostic
identity for division and remainder and avoids platform-dependent exception
modes.

Floating remainder uses truncation-based `fmod` semantics:

```text
 -7.0 %  3.0 = -1.0
  7.0 % -3.0 =  1.0
```

The nonzero remainder follows the dividend's sign. If a non-finite operand
makes `fmod` invalid, the result is NaN; the explicit zero-divisor diagnostic
has priority.

### Comparisons

Floating equality is not a total order:

```text
NaN == NaN       -> false
NaN != NaN       -> true
NaN <  1.0       -> false
NaN >  1.0       -> false
+0.0 == -0.0     -> true
+infinity > 1.0 -> true
+infinity == +infinity -> true
```

An ordering comparison is false if either operand is NaN. Positive and negative
infinity compare beyond every finite value, while same-signed infinities are
equal. This policy prevents an accidental host-language total-order extension
from changing Arc's behavior.

### Conversions

Conversions are explicit and checked at the source boundary:

- `int -> float`/`f64` rounds to binary64; `int -> f32` is reserved for the
  width-preserving native implementation while Stage 0 uses its erased float
  lane.
- `float`/`f64 -> int` truncates toward zero only when the value is finite and
  inside the signed 64-bit range. NaN, either infinity, and an out-of-range
  value raise `ARC427`.
- `string -> float`/`f64` accepts finite decimal text and the case-insensitive
  special spellings `nan`, `inf`, and `infinity`, with optional signs. Invalid
  text or a decimal value outside finite f64 range raises `ARC430`.
- `float -> string` and printing use lowercase `nan`, `inf`, and `-inf`, retain
  `-0.0`, and use the shortest round-tripping spelling for finite values.

### NaN and infinity production

Non-finite float literals are not silently accepted as ordinary decimal
literals. The current source path produces special values through explicit
string conversion, and arithmetic then preserves the comparison and
propagation rules above. This keeps the syntax boundary explicit while still
making the special-value policy testable.

## Implementation boundary

`compiler/stage0/arc0/evaluator.py` implements the current executable subset:
it normalizes `float`/`f32`/`f64` conversion targets, parses the documented
finite and special float text, checks float-to-int conversion, formats special
values canonically, preserves IEEE-style comparisons, retains checked zero
divisors, and uses `math.fmod` for floating remainder.

The reference evaluator remains separate from compiler and native compilation.
The typed IR represents floating values and conversion instructions, but the
test-only IR harness is not a native backend and is not used to claim native
execution. Python remains only the temporary Stage 0 bootstrap; Arc's eventual
self-hosted compiler must preserve this policy in its own typed IR and native
lowering.

## Coverage and evidence matrix

| Task 48 requirement | Evidence | Verification |
| --- | --- | --- |
| Floating-point behavior and format | Binary64/binary32, rounding, signed zero, subnormals, overflow, and remainder policy in this record and `spec/numeric-semantics.md` | policy/spec coverage plus finite arithmetic and fmod tests |
| Conversions | `f64` alias, explicit numeric/text conversions, `ARC427`, `ARC430`, and stable formatting | `test_finite_float_arithmetic_and_f64_alias_conversion_are_checked`; `test_nonfinite_float_to_int_and_invalid_text_to_float_are_checked` |
| Comparisons | NaN unordered, infinity ordering, and signed-zero equality table | `test_nan_is_unordered_and_infinity_has_ieee_style_ordering` |
| NaN handling | explicit production through text, propagation/unordered comparisons, canonical `nan` spelling | special-value and record/spec tests |
| Infinity handling | signed infinity text, ordering, checked conversion, canonical `inf`/`-inf` spelling | special-value and conversion tests |
| Stage/evaluator boundary | explicit non-native and separate-reference-evaluator statements | record coverage test; Stage 0 check reports `native_output: false` |

## Verification record

Task 48 is marked `verified` only after all of the following pass:

- Focused Task 48 suite: 5 tests, all passed.
- Task 48 plus compiler/IR regression slice: 27 tests, all passed.
- Complete repository suite: 239 tests passed, 2 expected skips in 129.174
  seconds (`python -m unittest discover -s tests -q`).
- `python scripts/generate_task_audit.py`: passed and emitted all 770 records.
- `python scripts/generate_project_board.py`: passed with Task 49 next globally.
- Documentation links passed with `checked=121 local_links=53 errors=0`;
  `python scripts/build_stage0.py --check` passed with
  `native_output: false`; toolchain lock validation passed with native status
  `blocked`; and `git diff --check` passed. Native x86-64 Linux/ELF remains
  unavailable.

Implementation commit: `0ba0e282a063023c32783134ab56b1e8bf2ed8fb`
(`feat: verify task 48 floating-point policy`). Synchronized evidence commit:
`2045dfb46509d3c636acc096ba24053a53df798a`
(`docs: record task 48 verification evidence`). The next global task is Task
49.
