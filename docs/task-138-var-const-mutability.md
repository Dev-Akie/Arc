<!-- SPDX-License-Identifier: Apache-2.0 -->

# Global Task 138 — `var` and `const` mutability

**Exact authoritative requirement:** “Enforce `var` mutability and `const`
reassignment restrictions.” (`Arc.md:8129`)

**Status:** `implemented_not_verified`. Existing Stage 0 semantics already match
Task49's frozen binding policy; this task adds Task138-specific acceptance
evidence and does not revise the language rule.

## Authoritative policy

Verified Task49 freezes that `var` bindings are mutable while `const` bindings
are immutable. A named lvalue must resolve to a mutable binding. The policy
assigns `ARC345` to assignment to an immutable binding. The same mutability
check applies before type checking both simple and compound assignments.

This Task138 record focuses on `var` and `const` value bindings. Function
parameter mutability and repeat-iteration binding immutability remain governed
by the existing Task49/Task54 policy. It does not expand array-element or
member assignment semantics beyond the frozen Arc 0.1 lvalue rules.

## Existing Stage 0 behavior

`Checker.check_variable` installs each symbol with mutability set from its
declaration kind: `var` is mutable and `const` is immutable. For a named
assignment target, `Checker.check_lvalue` reports `ARC345` when the resolved
symbol is immutable. The `Assign` expression checker calls `check_lvalue`
for both `=` and `+=`, `-=`, `*=`, `/=`, and `%=` before checking operation
types.

## Requirement evidence

| Requirement | Evidence | Direct check |
| --- | --- | --- |
| Use the exact Task138 definition | `Arc.md:8129`, this record, and the Task138 manifest | Evidence test checks exact text |
| Keep `var` bindings mutable | `Symbol(..., not declaration.is_const, ...)` in Stage 0 | Local `var` uses `=` and all five compound operators; module `var` is updated |
| Reject local `const` reassignment | `check_lvalue` checks `symbol.mutable` | Simple assignment and each compound operator produce `ARC345` |
| Reject module `const` reassignment | Module value uses the same symbol mutability rule | Global constant assignment produces `ARC345` |
| Preserve the verified Task49 rule | `spec/binding-policy.md` and Task49 | Evidence test checks the frozen `var`/`const` rule and diagnostic |
| Keep Task139 and Task140 separate | Exact roadmap definitions and individual audit rows | Generated audit leaves both tasks `implemented_not_verified` |

## Verification boundaries

Tests call the public Stage 0 `compile_source` and `run_source` APIs. The
reference evaluator result proves behavior for a valid sample only; it is not
native compilation or the compiler implementation. Python remains temporary
Stage 0. Native code generation and Arc compiler self-hosting remain future
requirements.

## Verification record

The test-first run executed four tests: all three behavior tests passed and
the evidence test failed because the Task138 record did not yet exist. Once
the record was added, a wording assertion exposed a mismatch between `Task 49`
and the repository's `Task49` identifier; the test was aligned to that existing
official label. The final focused tests pass 4/4 in 0.008 seconds, and related
Tasks41/49/54/107 binding, assignment, and loop regressions pass 31/31 in
0.040 seconds. Preliminary audit generation passes with 770 task records and
a 64-phase/860-task board; Task138 remains `implemented_not_verified`, and
Tasks139/140 remain separately `implemented_not_verified`. Documentation
links pass 277 checked / 55 local / 0 errors.
Stage0 validates as Python 3.13.17 with `native_output=false`; the toolchain
lock is valid with zero errors while native x86-64 Linux/ELF tools remain
unavailable on Windows. The earlier sanitized complete suite passed 748 tests
in 702.010 seconds (`OK`); the latest sanitized complete suite passes 749 tests
in 701.484 seconds (`OK`). Preliminary audit generation passed while Task138
remained `implemented_not_verified` and Tasks139/140 remained separate. Final
verified-state audit generation and the promoted-state roadmap-audit test are
pending, so Task138 is not verified. No commit or clean-tree result is claimed.
