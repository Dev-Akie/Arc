<!-- SPDX-License-Identifier: Apache-2.0 -->

# Global Task 138 — `var` and `const` mutability

**Exact authoritative requirement:** “Enforce `var` mutability and `const`
reassignment restrictions.” (`Arc.md:8129`)

**Status:** `verified`. Existing Stage 0 semantics already match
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
## Verification record

The test-first run executed four tests: all three behavior tests passed and
the evidence test failed because the Task138 record did not yet exist. Once
the record was added, a wording assertion exposed a mismatch between `Task 49`
and the repository's `Task49` identifier; the test was aligned to that existing
official label. Focused tests pass 4/4, and related Tasks41/49/54/107 binding,
assignment, and loop regressions pass 31/31. The earlier sanitized complete suite passed 749 tests in 701.484 seconds (`OK`); the latest full run passes 749 tests in 961.776 seconds (`OK`). Canonical sanitized audit generation passes
with 770 task records and a 64-phase/860-task board. After promoting the
manifest, the canonical generator and promoted-state audit-row regression both
pass; the generated record classifies Task138 `verified` and Tasks139/140
`implemented_not_verified`. Documentation links pass 277 checked / 55 local /
0 errors. Stage0 validates as Python 3.13.17 with `native_output=false`; the
toolchain lock is valid with zero errors while native x86-64 Linux/ELF tools
remain unavailable on Windows; compileall passes and `git diff --check` passes.
Existing Stage0 semantics and the Task49 policy already meet the acceptance
behavior, so no compiler source or normative language rule changed. Python
remains temporary Stage0; the reference evaluator is separate from native
compilation; Arc self-hosting remains incomplete.
