<!-- SPDX-License-Identifier: Apache-2.0 -->

# ADR 0019: Global Task 76 Stage 0/Arc boundary

Status: Accepted; Global Task 76 verified

Authority: Global Task 76 at `Arc.md:8031`:

> Define the boundary between Stage 0 and Arc: Stage 0 may implement the compiler, but must not transpile Arc source into another high-level language.

## Decision

Stage 0 may implement the compiler's temporary front end, semantic checks,
compiler-owned IR, verifier, and bounded tools. It must not transpile Arc
source into another high-level language. Python is temporary Stage 0 only and
is not a permanent Arc compiler, application runtime, or high-level
translation target.

Arc owns the authoritative syntax, semantics, type system, typed HIR/MIR,
verified lowering contracts, runtime ABI, and eventual native compiler. A
low-level backend may be used behind those Arc-owned contracts, but a foreign
high-level compiler may not be used as the ordinary meaning of Arc programs.

## Evidence and separations

`decisions/0007-self-hosting-policy.md`, `0008-bootstrap-candidates.md`,
`0009-bootstrap-selection-and-backend.md`, `0010-initial-subset-target-and-
stage-plan.md`, and `docs/bootstrap-dependency-register.json` establish the
prior policy and replacement criteria. The reference evaluator remains a separate semantic oracle and is not native compilation. Native output remains
unavailable on the current Windows host. The Arc-written compiler and
self-hosting generations remain required future evidence.

The deterministic Stage 0 check therefore reports a bootstrap compiler
manifest with `native_output=false`; it is not a translated Arc program. The
focused boundary test is `tests/test_task_76_stage0_arc_boundary.py`.

## Verification evidence

The implementation and evidence commit is
`1abd2e7993c47e4e9e9dde1166d13d647aa30117`. The focused Task 76 suite passed
5/5; the complete local suite passed 370 tests in 288.015 seconds; normal
audit generation emitted 770 records; documentation links passed
`159/53/0`; the project-board suite passed 5/5; Stage 0 reported
`bootstrap_compiler`/`native_output=false`; toolchain validation reported
`lock_valid=true` with native status `blocked`; reproducibility reported
`clean_copy=true`, `manifest_match=true`, and `tests_passed=true`; and
`git diff --check` passed.

An independent public clone of `https://github.com/Dev-Akie/Arc.git` at the
same revision reported `all_checks_passed=true`,
`clean_git_clone=true`, `clean_tree_after_checks=true`, no hidden local files,
and 370 tests with two expected skips. Global Task 76 is therefore verified;
the result remains limited to the temporary Stage 0/Arc boundary.
