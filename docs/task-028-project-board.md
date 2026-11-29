<!-- SPDX-License-Identifier: Apache-2.0 -->

# Global Task 28 — project board

## Authoritative requirement

> 28. Create a project board with all phases and task IDs from this roadmap;
> do not track the whole project as one issue.

This record preserves the exact Global Task 28 definition from `Arc.md`.

## Board decision

Arc uses a repository-controlled, generated project board at
`docs/project-board.md`, with machine-readable data at
`docs/project-board.json`. The generator reads the authoritative phase and
task definitions from `Arc.md`, preserving the global sequence rather than
copying or redefining it in a separate source of truth.

The board contains all 64 roadmap phases (A–AE, AF–AK, AL–AQ, AR–AW, AX–BC,
and BD–BL) and all 860 task IDs. Every task is a separate card under its
phase lane. The board imports current statuses from the individual 1–770
audit and the 771–860 tracker; it does not turn a roadmap phase into one issue
or silently infer completion from the presence of a task number.

No external GitHub Projects board, hosted dashboard, URL, permission, or
credential is claimed. The repository-controlled board is the reproducible
artifact available in the current environment; GitHub repository governance
remains separately evidenced by the Task 25 records.

## Verification

`tests/test_task_28_project_board.py` verifies the exact requirement, board
schema and scope, all 64 phases, all 860 consecutive task IDs, authoritative
task definitions, phase ranges, separate task-card headings, and the absence
of an external-hosted-board claim. `scripts/generate_project_board.py` fails
closed on phase-count, task-count, or global-sequence gaps.

Status after verification: `verified`. The focused Task 28 suite passed 5
tests; the focused roadmap-audit suite passed 4 tests; the complete repository
suite passed 151 tests; `scripts/generate_task_audit.py` emitted 770 individual
records with Task 28 `verified`; documentation links passed with
`checked=95 local_links=51 errors=0`; the deterministic Stage 0 manifest check
passed; the toolchain validator reported `lock_valid=true` with native status
`blocked`; and `git diff --check` passed. This milestone verifies project
tracking coverage and reproducibility only. It does not claim that any
compiler phase, native backend, self-hosted compiler, or external hosted
project board exists.
