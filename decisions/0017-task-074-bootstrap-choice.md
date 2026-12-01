<!-- SPDX-License-Identifier: Apache-2.0 -->

# ADR 0017: Global Task 74 bootstrap choice

Status: Accepted; Global Task 74 verified

Authority: Global Task 74 at `Arc.md:8029`:

> Finalize the documented bootstrap choice: temporary implementation-language seed compiler, or a deliberately larger assembly seed compiler.

## Decision

Select Python 3.13.17 as Arc's temporary Stage 0 implementation-language seed
compiler. A deliberately larger assembly seed compiler is not selected for the
initial compiler implementation. Python is available on the current Windows
host and is sufficient for the temporary direct Arc-source front end,
compiler-owned typed IR, tests, and independent reference-evaluator seam.

Assembly remains a possible future low-level implementation/backend tool, but
it is not the chosen seed-compiler implementation language. A full assembly
seed would impose disproportionate target-specific complexity on source
loading, lexing, parsing, diagnostics, semantic analysis, type checking,
reference evaluation, and IR verification before the Arc-written compiler
could replace it.

## Non-negotiable boundaries

- Python is temporary Stage 0 infrastructure, not a permanent Arc compiler.
- The Stage 0 compiler reads Arc source directly; it must not translate Arc
  source into Python or another high-level language.
- Python is not an Arc application runtime or a required dependency for
  ordinary compiled Arc applications.
- The reference evaluator remains a separate semantic oracle and is not native
  compilation.
- Arc owns the syntax, semantics, type system, compiler IR, native lowering
  contracts, runtime ABI, conformance tests, and self-hosting objective.

## Evidence

The choice is grounded in `decisions/0001-bootstrap-strategy.md`,
`decisions/0008-bootstrap-candidates.md`,
`decisions/0009-bootstrap-selection-and-backend.md`,
`decisions/0010-initial-subset-target-and-stage-plan.md`, and
`docs/bootstrap-dependency-register.json`. The Task 74 record is
`docs/task-074-bootstrap-choice.md`; its focused tests are
`tests/test_task_74_bootstrap_choice.py`.

The bootstrap exception ends only after Arc-written replacements compile under
the seed compiler, compile the supported compiler source tree, agree across
successive self-compilation generations, no longer require the Python source
implementation for a clean build, and pass native/conformance evidence.

The focused Task 74 suite passed 5/5; the complete suite passed 360 tests with
one expected skip; the normal audit emitted 770 records; documentation links,
the project board, Stage 0, toolchain validation, and `git diff --check` all
passed; and an independent public clone of
`3b55c77b8cd68c9e405ecf95f82363a4950c0588` passed all 126 recorded checks,
including 360 tests with two expected skips, with a clean tree. These checks
verify the decision record and its boundaries, not native compilation or
self-hosting.

No native output, permanent-Python, evaluator/native-equivalence, or Arc
self-hosting claim follows from this decision.
