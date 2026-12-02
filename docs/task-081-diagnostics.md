<!-- SPDX-License-Identifier: Apache-2.0 -->

# Global Task 81 — diagnostic contracts

Status: verified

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

## Verification evidence

Implementation commit: `124ed23fec60836468ffb6ff78da0a0ced875ec3`.

- `python -m unittest tests.test_task_81_diagnostics -q`: 4/4 passed.
- Diagnostic/compiler compatibility gate: 27/27 passed.
- Roadmap and project-board gate: 9/9 passed.
- Complete local suite: 394 tests passed in 369.562 seconds (`OK`).
- Documentation links: `checked=169 local_links=53 errors=0`.
- Toolchain lock validation: `lock_valid=true`; native status is honestly
  `blocked` because this Windows host has no verified x86-64 Linux/ELF
  assembler/linker path.
- `python -m compileall -q compiler scripts tests` and `git diff --check`
  passed.

- Normal audit generation from the clean repository exits successfully and
  emits 770 individual task records; the generated board contains 64 phases
  and 860 task cards.
- Final evidence-sync commit: `52dc4edf1544094a184d9ce96927fa95f46d1b66`
  (`docs: record task 81 clone evidence`) preserves the verified status and
  was pushed to `https://github.com/Dev-Akie/Arc.git`. The preceding
  assertion correction commit `602bd138ceec2da3e6c0a3a89198340a003594f0`
  fixed the clean-clone roadmap-audit expectation.
- The public clean-clone reproduction at that exact revision reports
  `all_checks_passed=true`, `126/126` checks, `clean_git_clone=true`,
  `clean_tree_after_checks=true`, 394 tests in 38.752 seconds with two
  expected skips, a passing 770-record audit, and documentation links
  `checked=169 local_links=53 errors=0`.

Task 82 remains a separate `implemented_not_verified` task and is not being
started out of sequence.
