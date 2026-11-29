<!-- SPDX-License-Identifier: Apache-2.0 -->

# Global Task 29 — roadmap deviation decision log

## Authoritative requirement

> 29. Create a decision log explaining every deliberate deviation from this
> roadmap.

This record preserves the exact Task 29 definition from `Arc.md` and points to
the canonical log at `docs/roadmap-deviation-log.md`.

## Deliverable

`docs/roadmap-deviation-log.md` records nine deliberate deviations or
interpretive choices found in the implementation history and current project
records. Each entry has a rationale, impact, evidence, and exit or correction
rule. It separately records required boundaries and blockers that are not
deviations, including the temporary Python 3.13.17 Stage 0 boundary, separate
reference evaluator, unavailable native toolchain, no-transpilation rule,
Apache License 2.0 decision, and the unrelated `Dev-Akie/CITE-Track` project.

The log preserves the authoritative syntax/type-system specification and the
official global task numbering. It does not mark Task 812's out-of-sequence
implementation as a prerequisite, does not turn the repository board into a
hosted GitHub Projects claim, and does not claim native compilation or
self-hosting.

## Verification

`tests/test_task_29_decision_log.py` checks the exact requirement, the nine
entry IDs, required rationale/impact/evidence/exit-or-correction fields,
evidence references, boundary language, and the verified status record.

Status after verification: `verified`. The focused Task 29 suite passed 5
tests; the focused roadmap-audit suite passed 4 tests; the complete repository
suite passed 156 tests; `scripts/generate_task_audit.py` emitted 770 individual
records with Task 29 `verified`; documentation links passed with
`checked=97 local_links=51 errors=0`; the deterministic Stage 0 manifest check
passed; the toolchain validator reported `lock_valid=true` with native status
`blocked`; and `git diff --check` passed. The decision log is a project-record
deliverable; it does not itself implement typed HIR, native code generation,
runtime, Arc-written compiler source, or self-hosting.
