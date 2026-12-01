# SPDX-License-Identifier: Apache-2.0

# Global Task 63 — Arc 0.1 type-system specification

Status: `verified`

## Exact authoritative definition

`Arc.md:8009` defines Task 63 as:

> Write `spec/type-system.md` with every 0.1 type and conversion rule.

## Deliverable

`spec/type-system.md` is the normative Arc 0.1 type-system extract. It records
the complete primitive inventory and deferred names, canonical alias and array
identity, binding/annotation/inference limits, expression typing, explicit
conversion matrix, numeric and text conversion behavior, stable diagnostics,
examples, and the implementation boundary.

## Requirement evidence

| Requirement | Evidence |
| --- | --- |
| Exact roadmap definition | `Arc.md:8009`, this record, and `tests/test_task_63_type_system.py` |
| Every 0.1 type | `spec/type-system.md` primitive inventory, stable aliases, `char`/`void` membership, and `byte`/`unit`/`null` deferral |
| Type identity and arrays | `spec/type-system.md` canonical alias, structural array, homogeneous literal, empty-array, and no-covariance rules; `semantics.py` `same_type`/`array_of` |
| Binding and inference | `spec/type-system.md` and existing `spec/binding-policy.md`/`spec/type-annotation-policy.md`; Tasks 41–42 tests |
| Expression typing | `spec/type-system.md` expression table; `semantics.py` checker; compiler/IR regression slice |
| Every explicit conversion class | `spec/type-system.md` conversion matrix covers identity, numeric-to-numeric, numeric/string, string/bool, string/char, char/string, arrays, `void`, and deferred names |
| Conversion diagnostics | `spec/type-system.md` `ARC335`, `ARC426`–`ARC433`, and Stage 0 `ARC350` boundary; focused positive/negative pipeline tests |
| Honest implementation boundary | `spec/type-system.md` and this record state Python is temporary, the reference evaluator is separate, typed IR is width-erased, and this is not native compilation or self-hosting |

## Test-first verification plan

`tests/test_task_63_type_system.py` was added before the completed
specification and initially failed because this public Task 63 record did not
exist. It verifies the exact definition and required sections, inventory and
conversion alignment with `ArcType`/`Checker.valid_conversion`, supported
reference-path conversions, negative `ARC335` and no-widening cases, and the
fixed-width `ARC350`/non-native boundary. Final verification also requires the
Task 39/40/42/47/48 policy suites, compiler/IR regressions, complete suite,
generated audit, documentation/toolchain checks, clean clone, and
`git diff --check`.

## Verification record

The focused Task 63 suite passes 4/4; the Task 63 plus Task 39, 40, 42, 47,
and 48 policy suites plus compiler/IR regression slice passes 48/48 in 0.320
seconds; and the complete suite passes 315 tests with `OK` and 2 expected
skips in 233.194 seconds. The standalone roadmap audit passes 4/4 in 114.572
seconds and the audit generator emits 770 individual records. Documentation
links report `checked=140 local_links=53 errors=0`; the Stage 0 manifest reports
`native_output=false`; toolchain validation reports `lock_valid=true` with
native status `blocked`; the project board emits 64 phases and 860 tasks; and
`git diff --check` passes.

The independent contributor reproduction against implementation commit
`5c9033d8a42c23c8da7128bfd8f6e3c8e035cc06` passes all 26 checks with
`clean_git_clone=true`, `all_checks_passed=true`, and
`clean_tree_after_checks=true`. Its nested complete suite passes 315 tests with
2 expected skips in 24.530 seconds and its generated audit emits 770 records.
The final synchronized documentation state was independently reproduced at
`47813de42ea62ed81b195d150415d0beb019aa83`; that run again passed all 26
checks with `clean_git_clone=true`, `all_checks_passed=true`, and
`clean_tree_after_checks=true`, and its nested complete suite passed 315 tests
with 2 expected skips in 34.398 seconds.

## Current limitations

The document is normative, but the temporary Stage 0 implementation is not a
complete width-preserving native type implementation. Fixed-width numeric
suffix execution remains an explicit `ARC350` bootstrap boundary; current
typed IR erases integer/floating widths; and the evaluator supports a bounded
conversion subset. These limitations remain recorded rather than reclassified
as native compilation. The separate reference evaluator is a distinct semantic
oracle, Python remains temporary, and Arc self-hosting is not claimed.

## Verification boundary

Task 63 is verified against the exact definition after the required focused,
complete-suite, audit, documentation, toolchain, clean-clone, and diff gates.
Task 64 remains the next global task and must not start in this run.
