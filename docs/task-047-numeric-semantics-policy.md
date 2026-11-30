# Global Task 47 — integer numeric-semantics policy

Status: `verified` after the focused, complete-suite, audit, board, toolchain,
and clean-tree verification gates recorded below.

## Exact authoritative definition

Arc.md defines Task 47 as:

> Freeze integer overflow behavior, division/remainder behavior, divide-by-zero behavior, and checked versus wrapping arithmetic policy.

This record preserves that definition verbatim and covers each required part.

## Frozen Arc 0.1 policy

### Representation and range

Arc's `int` is a signed 64-bit integer. Its representable mathematical range
is:

```text
INT_MIN = -2^63     = -9223372036854775808
INT_MAX =  2^63 - 1 =  9223372036854775807
```

The range is the signed two's-complement range. The policy is about the Arc
value model; it is not permission for the temporary Python Stage 0 bootstrap to
leak Python's unbounded integer behavior into Arc programs.

### Checked overflow

Arc 0.1 checks the result of integer addition, subtraction, and multiplication.
If the result is below `INT_MIN` or above `INT_MAX`, evaluation fails with
`ARC439`, `signed 64-bit integer overflow`.

Worked boundaries:

```text
9223372036854775807 + 1  -> ARC439
(-9223372036854775807) - 2 -> ARC439
```

The same rule applies to unary negation: negating a representable integer is
checked before the result is returned. This matters for `INT_MIN`, whose
positive magnitude is not representable as a signed 64-bit integer.

### Division

Integer division truncates toward zero, rather than flooring toward negative
infinity. The sign of the quotient is negative exactly when one operand is
negative and the other is positive.

```text
 7 /  3 =  2
-7 /  3 = -2
 7 / -3 = -2
-7 / -3 =  2
```

The `INT_MIN / -1` quotient would be `2^63`, outside the `int` range, so it is
a checked-overflow failure (`ARC439`).

### Remainder

Remainder uses the same truncation-toward-zero quotient:

```text
a % b = a - (a / b) * b
```

Consequently, a nonzero remainder has the sign of the dividend or is zero:

```text
 -7 %  3 = -1
  7 % -3 =  1
 -7 % -3 = -1
```

`INT_MIN % -1` is `0` and is valid. The quotient that would overflow is not a
returned remainder value; the result is checked as the representable remainder.

### Divide-by-zero and remainder-by-zero

The divisor is checked before integer arithmetic:

| Operation | Runtime code | Meaning |
| --- | --- | --- |
| `a / 0` | `ARC423` | division by zero |
| `a % 0` | `ARC424` | remainder by zero |

These are distinct diagnostics so a caller, test, or future native runtime can
distinguish the failed operation. Task 48 separately owns the complete
floating-point zero, NaN, and infinity policy.

### Checked versus wrapping arithmetic

Checked arithmetic is the only Arc 0.1 integer arithmetic policy. The language
does not silently wrap modulo `2^64`, saturate, truncate, or adopt a host
language's overflow behavior. There is no implicit wrapping mode and no
wrapping operator in the frozen Arc 0.1 operator vocabulary.

If a later Arc edition adds wrapping arithmetic, it must specify an explicit
operator or conversion, its width, its behavior for every operand, and its IR
and native lowering. Such a later addition cannot change the meaning of the
Arc 0.1 operators documented here.

## Implementation and architecture boundary

The temporary Stage 0 reference evaluator implements the checks in
`compiler/stage0/arc0/evaluator.py`: `checked_int` enforces the signed 64-bit
range; `numeric` emits `ARC423` and `ARC424` before division/remainder; and
integer division/remainder use absolute magnitudes plus sign restoration to
implement truncation toward zero. The focused tests execute actual Arc source
through the public pipeline.

The reference evaluator remains separate from compiler and native compilation.
The present evidence verifies the source semantics through the reference path;
this is not native compilation, and it does not describe interpretation as
native compilation. The typed IR and
future backend must preserve these checks when the native implementation is
available.

## Coverage and evidence matrix

| Task 47 requirement | Evidence | Verification |
| --- | --- | --- |
| Integer overflow behavior | `int` range, `ARC439`, boundary examples, and checked policy in this record and `spec/numeric-semantics.md` | `test_checked_overflow_and_minimum_division_edge_case_are_runtime_failures` |
| Division behavior | Truncation-toward-zero table and `INT_MIN / -1` rule | `test_signed_integer_division_truncates_toward_zero_and_remainder_follows_dividend`; overflow test |
| Remainder behavior | Formula and sign examples in this record | `test_signed_integer_division_truncates_toward_zero_and_remainder_follows_dividend` |
| Divide-by-zero behavior | Distinct `ARC423` and `ARC424` table | `test_division_and_remainder_by_zero_are_distinct_runtime_failures` |
| Checked versus wrapping policy | Arc 0.1 checked-only rule and future-explicit-wrapping boundary | record/spec coverage test plus runtime overflow tests |
| Separation from native compilation | Explicit architecture boundary and Stage 0 statement | record/spec coverage test; `build_stage0.py --check` remains non-native |

## Verification record

The task was marked `verified` only after the following passed:

- Focused Task 47 tests: 5 tests, all passed.
- Focused Task 47 plus compiler and IR regression tests: 27 tests, all passed.
- Complete repository suite: 234 tests passed, 2 expected skips, in 114.879
  seconds.
- `python scripts/generate_task_audit.py`: passed and regenerated all 770
  individual records.
- `python scripts/generate_project_board.py`: passed and recorded Task 47 as
  verified with Task 48 next globally.
- `python scripts/check_documentation_links.py`: passed with zero errors.
- `python scripts/build_stage0.py --check`: passed; the result remains the
  temporary `bootstrap_compiler` and reports `native_output: false`.
- `python scripts/validate_toolchain_lock.py`: passed; no native x86-64
  Linux/ELF path is claimed on this Windows host.
- `git diff --check`: passed.

Implementation commit: `6c3949b` (`feat: verify task 47 integer semantics`).
Generated audit commit: `f6a524e` (`docs: refresh task 47 generated audit`).
Project-board commit: `d238907` (`docs: update task 47 project board`).
The final synchronized evidence commit is recorded in the task tracker and
Obsidian project note after this record is committed.
