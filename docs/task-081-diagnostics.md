<!-- SPDX-License-Identifier: Apache-2.0 -->

# Global Task 81 — diagnostic contracts

Status: implemented_not_verified

## Exact authoritative definition

`Arc.md:8036` defines Global Task 81 as:

> Implement diagnostic categories, severity levels, error codes, and stable
> error-message formatting.

The exact requirement is: Implement diagnostic categories, severity levels,
error codes, and stable error-message formatting.

## Existing implementation boundary

The Stage 0 diagnostic seam currently lives in
`compiler/stage0/arc0/diagnostics.py`. The implementation must preserve the
existing `Diagnostic`, `DiagnosticBag`, `RuntimeFailure`, CLI text/JSON
channels, and all existing `ARCnnn` identifiers while adding explicit
category/severity metadata, centralized code-range classification, and a
deterministic formatter.

Python remains only the temporary Stage 0 bootstrap. These diagnostic
contracts are compiler-front-end data contracts; they do not turn the
reference evaluator into native compilation and do not claim Arc self-hosting.

## Verification plan

`tests/test_task_81_diagnostics.py` must pass before promotion. The complete
suite, normal generated audit, roadmap-audit suite, documentation links,
project-board validation, toolchain validation, clean public-clone
reproduction, and `git diff --check` must also pass.
