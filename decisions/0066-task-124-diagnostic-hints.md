<!-- SPDX-License-Identifier: Apache-2.0 -->

# Decision 0066 — evidence-bounded diagnostic hints

**Status:** Accepted and verified for Global Task 124.

## Context

The diagnostic model already carries an optional hint into human-readable and
JSON output, and the parser had one legacy-keyword hint. Other semantic errors
had no suggestion mechanism. Task 124 requires suggestions only when compiler
evidence can justify them.

## Decision

Offer identifier suggestions only for a unique, case-sensitive, one-edit
candidate in the namespace relevant to the error. Search visible lexical
bindings for unknown values, declared functions and the two built-ins for
unknown calls, and visible mutable bindings for unknown assignment targets.
Do not choose among ties, search unrelated namespaces, suggest immutable
assignment targets, or apply edits. Keep syntax hints tied to explicit Arc
grammar facts, and do not prescribe an optional visibility modifier.

## Verification plan

Test positive and negative name-resolution cases, syntax hints, text and JSON
determinism, then run the full suite, audit generation, documentation checks,
Stage 0/toolchain checks, compileall, and `git diff --check`. Task 124 verification passed: 15/15 focused tests; 57/57 related regressions; 686 complete-suite tests in 618.962 seconds; documentation links 256/53/0; Stage0 manifest `native_output=false`; valid toolchain lock; compileall; `git diff --check`; and final audit/board generation with Task124 `verified` in both artifacts.

## Boundaries

- The Arc grammar and type-system specifications are unchanged.
- Python remains the temporary Stage 0 bootstrap.
- The reference evaluator remains separate from the compiler.
- No native-compilation or self-hosting completion is claimed.

Implementation/evidence commit: `74f569976486d0d28756a8d567707f36db3a580d` (`feat(diagnostics): add safe name suggestions`).
