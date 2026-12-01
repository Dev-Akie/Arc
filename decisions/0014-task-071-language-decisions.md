<!-- SPDX-License-Identifier: Apache-2.0 -->

# ADR 0014: Task 71 language decision ledger

Status: Accepted and verified for Global Task 71

Authority: Global Task 71 at `Arc.md:8017`:

> Create a language decision record for every disputed or deferred syntax/semantics point.

## Decision

Maintain one auditable language-decision ledger for every disputed or
explicitly deferred syntax/semantics point. The ledger covers the Arc 0.1
B1–B3 freeze tasks, the existing Arc 0.1 subset/type-membership records, the
final syntax-decision table, and the unresolved future-edition decision table.
Each entry records the problem, alternatives, chosen rule, rejected
alternatives, compatibility impact, security impact, performance impact,
examples, and tests, as required by `Arc.md:6488`.

The detailed human-readable ledger is
`docs/task-071-language-decisions.md`; the machine-readable inventory is
`docs/task-071-language-decisions.json`. Existing Task 32–60 policy records
remain authoritative for their topics. This ADR and the Task 71 ledger make
their status and boundaries explicit without claiming that a design decision
is an implementation.

Inventory IDs: LDR-A01, LDR-A02, LDR-A03, LDR-A04, LDR-A05, LDR-A06,
LDR-A07, LDR-A08, LDR-A09, LDR-A10, LDR-A11, LDR-A12, LDR-A13, LDR-A14,
LDR-A15, LDR-A16, LDR-A17, LDR-A18, LDR-A19, LDR-A20, LDR-A21, LDR-A22,
LDR-F01, LDR-F02, LDR-F03, LDR-F04, LDR-F05, LDR-F06, LDR-F07, LDR-F08,
LDR-F09, LDR-F10, LDR-F11, LDR-F12, LDR-F13, LDR-F14.

## Status rules

- `accepted` means the rule is part of the documented Arc 0.1 or current
  language contract and has an existing policy/specification boundary.
- `deferred` means the point is intentionally outside Arc 0.1 or awaits a
  later edition; it is not silently skipped and is not implementation
  evidence.
- Future feature records must receive their own implementation, tests, and
  migration/edition decisions before their status can change.

## Boundaries

Python remains only the temporary Stage 0 bootstrap. The reference evaluator
remains separate from compiler/native compilation. The ledger verifies
decision coverage through source/specification artifacts and tests; it does not
claim native code generation, evaluator/native equivalence, permanent Python,
or Arc self-hosting. Task 72's grammar ambiguity review and Task 73's edition
freeze remain separate roadmap tasks.

## Evidence

- `docs/task-071-language-decisions.json` contains one complete record for
  each covered point and preserves the authoritative inventory references.
- `docs/task-071-language-decisions.md` renders each `LDR-*` entry with all
  required fields.
- `tests/test_task_71_language_decisions.py` checks the exact definition,
  manifest schema, record-field completeness, authority links, section
  coverage, accepted/deferred vocabulary, and the bootstrap/evaluator/native
  boundaries.

No Task 72 work is included in this ADR.

## Verification record

The test-first focused gate passed 4/4 in 0.016 seconds after the initial
artifact-missing red run. The complete local repository suite passed 346 tests
with 2 expected skips; the normal generated audit emitted 770 records; and an
independent final clean clone of public `Dev-Akie/Arc` at revision
`b1dc1336723fe5872c526cd76ddef8aba58e8074` passed all 126 recorded checks,
including its 346-test suite, with a clean tree. The synchronized verification
commit is `b1dc1336723fe5872c526cd76ddef8aba58e8074` (`docs: verify task 71
language decisions`). These checks verify the
decision-record coverage only. They do not implement deferred features or
claim native compilation, permanent Python, evaluator/native equivalence, or
Arc self-hosting.
