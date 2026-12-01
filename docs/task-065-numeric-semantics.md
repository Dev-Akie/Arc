# Global Task 65 — fixed-width arithmetic and floating-point policy

Status: `verified`

## Exact authoritative definition

Arc.md defines Task 65 as:

> Write `spec/numeric-semantics.md` with fixed-width arithmetic and
> floating-point policy.

Verbatim Task 65 sentence: **Write `spec/numeric-semantics.md` with fixed-width arithmetic and floating-point policy.**

The exact source is `Arc.md:8011`; the normative artifact is
`spec/numeric-semantics.md`.

## Completed contract

The Task 65 section at the beginning of `spec/numeric-semantics.md` now
defines:

The signed integer and unsigned integer families are distinct fixed-width
numeric families, not host-language implementation aliases.

- the complete signed `i8`/`i16`/`i32`/`i64`/`i128` and unsigned
  `u8`/`u16`/`u32`/`u64`/`u128` inventory, ranges, widths, two's-complement
  signed representation, distinct signed-integer/unsigned-integer families,
  and `int`/`float` aliases;
- no implicit numeric widening or signed/unsigned mixing;
- checked addition, subtraction, multiplication, division, and remainder,
  including overflow, divide-by-zero, `INT_MIN / -1`, and the explicit absence
  of implicit wrapping;
- IEEE-754 binary32 `f32` and binary64 `f64`/`float`, round-to-nearest,
  ties-to-even, signed zero, subnormals, infinities, NaN, ordering, remainder,
  and checked zero divisors;
- explicit integer/float/text conversions, representability/range rules, and
  stable diagnostics for the supported Stage 0 conversion path;
- worked examples, relationships between width/type/conversion rules, and the
  boundary between normative semantics and the current bootstrap.

The older Task 47 and Task 48 sections remain preserved below the new Task 65
front section as their historical policy records; they are consistent with the
consolidated Task 65 contract.

The reference evaluator remains separate from compiler/native compilation and
is not the actual compiler.

## Evidence matrix

| Requirement | Evidence | Limitation |
| --- | --- | --- |
| Exact Task 65 definition | This record and the Task 65 section of `spec/numeric-semantics.md` reproduce `Arc.md:8011`. | The roadmap definition is unchanged. |
| Fixed-width arithmetic | Type inventory/range table, checked arithmetic rules, conversion boundaries, `semantics.py` registry, and integer edge tests. | Stage 0 executes canonical signed-64 values; width-preserving native IR/backend work remains later. |
| Floating-point policy | Binary32/binary64 format, rounding, signed zero, NaN/infinity comparisons, remainder, and conversion rules in the normative spec and float edge tests. | Stage 0's typed IR uses one width-erased float lane; no native f32 claim is made. |
| Runtime diagnostics | `ARC439`, `ARC423`, `ARC424`, `ARC427`, and `ARC430` are exercised by the separate reference evaluator tests. | Future widths/backends must preserve the contract and may need additional precisely specified range diagnostics. |
| Honest architecture boundary | The spec and record state Python is temporary, the evaluator is separate, and this is not native compilation or self-hosting. | Native code generation and Arc self-hosting remain incomplete. |

## Test-first verification

`tests/test_task_65_numeric_semantics.py` was added before this dedicated
record and initially failed because the record did not exist, the spec lacked
the complete fixed-width inventory, and an invalid float conversion test used
an incompatible `int main` return expression. The corrected suite checks the
record/spec contract, source registry/alias alignment, signed integer edge
behavior, IEEE-style float behavior, and explicit conversion diagnostics.

## Verification record

- Focused Task 65 suite: 4 tests passed.
- Task 65 plus Task 47/48/type/compiler/IR regression slice: 44 tests passed
  in 0.497 seconds.
- Complete repository suite: 323 tests passed with `OK` in 218.368 seconds.
- Standalone roadmap audit: 4 tests passed with `OK` in 116.241 seconds.
- Audit generation: 770 individual task records emitted; Task 65 is
  `verified` and Task 66 remains `implemented_not_verified`.
- Documentation links: `checked=142 local_links=53 errors=0`.
- Stage 0 check: `bootstrap_compiler`, `native_output=false`.
- Toolchain validation: `lock_valid=true`; native status `blocked` because the
  current Windows host has no verified x86-64 Linux/ELF assembler-linker path.
- Project board generation: 64 phases and 860 task cards.
- `git diff --check`: passed.

Independent clean-clone reproduction against synchronized revision
`7fbf751902a71d7339bb04d99570194622cd1776`: all 26 checks passed with
`clean_git_clone=true`, `all_checks_passed=true`, and
`clean_tree_after_checks=true`; the nested suite passed 323 tests with 2
expected skips in 24.714 seconds. The clone also verified documentation
links `checked=142 local_links=53 errors=0`, 770 generated audit records,
Stage 0 `bootstrap_compiler`/`native_output=false`, and locked toolchain
status `blocked` for native generation.

The final evidence-record commit follows this clean-clone reproduction and
contains only synchronized Task 65 records; the reproduced implementation and
verification result are preserved unchanged.

## Honest limits

The policy is normative, but the temporary Stage 0 implementation does not
yet provide width-preserving native arithmetic, a native f32 backend, or an
Arc-written/self-hosted compiler. The separate reference evaluator is not
native compilation, and Python is not Arc's permanent compiler.
