<!-- SPDX-License-Identifier: Apache-2.0 -->

# Global Task 85 — front-end unit-test coverage

Status: verified

## Exact authoritative definition

`Arc.md:8040` defines Global Task 85 as:

> Add unit tests for command-line parsing, file loading, source mapping, and
> diagnostic formatting.

The exact requirement is: Add unit tests for command-line parsing, file
loading, source mapping, and diagnostic formatting.

## Coverage added

`tests/test_task_85_frontend_tests.py` is a dedicated cross-seam regression
gate. It tests public behavior rather than private helper layout:

| Required area | Evidence in the dedicated gate |
| --- | --- |
| Command-line parsing | version/configuration placement, `check`, missing arguments, and structured diagnostic mode through the `arc-seed` process boundary |
| File loading | valid UTF-8 identity/text preservation, invalid UTF-8 `ARC003`, and missing-file `ARC002` through `load_source_file` |
| Source mapping | character/byte offsets, line/column mapping, Unicode boundaries, and `SourceSpan` endpoints |
| Diagnostic formatting | stable JSON serialization, code/range fields, editor envelope, status, and repeated-output equality |

The existing focused tests remain separate and continue to cover their own
authoritative tasks: `tests/test_task_78_cli_arguments.py`,
`tests/test_task_79_source_file_loading.py`,
`tests/test_task_80_source_mapping.py`, and
`tests/test_task_81_diagnostics.py`. Task 85 adds the consolidated regression
seam; it does not redefine those earlier contracts.

Python remains only the temporary Stage 0 bootstrap. The reference evaluator
remains separate from compiler/native compilation, native output is not
claimed, and Arc self-hosting remains incomplete.

## Verification plan

The dedicated Task 85 suite must pass before promotion. The prior CLI,
source-loader, source-mapping, and diagnostic suites, the complete suite,
generated audit, project board, documentation links, toolchain validation,
clean public-clone reproduction, and `git diff --check` must also pass.

## Verification evidence

The initial test-first run failed because the dedicated Task 85 record and ADR
did not yet exist. Implementation commit
`9e43d25d0f61158ee5e013629900c4797c3b93af` (`feat: add task 85 frontend
tests`) was pushed to `https://github.com/Dev-Akie/Arc.git` on `main`.
The dedicated suite passed 6/6; the Task 78–81 plus Task 85 regression slice
passed 25/25; the final complete suite passed 414 tests in 387.725
seconds with `OK`; documentation links passed `checked=177 local_links=53
errors=0`; the board generated 64 phases and 860 tasks; toolchain validation
passed with `lock_valid=true`, bootstrap Python `3.13.17`, and native status
`blocked`; compileall and `git diff --check` passed. The pre-promotion public
remote clone at the implementation revision independently reported
`clone_mode=remote_git_clone`, `all_checks_passed=true`, 126/126 checks, no
failures, a clean clone/tree, 414 tests in 44.178 seconds with two expected
skips, a 770-record generated audit, and documentation links
`checked=177 local_links=53 errors=0`.

Verified-state commit
`4467a270765410fa39a9629a4a5382a642f842bb` (`docs: verify task 85 frontend
tests`) was pushed to `main`. A fresh public remote clone at that exact
revision independently reported `clone_mode=remote_git_clone`,
`all_checks_passed=true`, 126/126 checks with no failures,
`clean_git_clone=true`, `clean_tree_after_checks=true`, and a complete suite
of 414 tests in 44.522 seconds with two expected skips. It also emitted the
770-record generated audit and passed documentation links with
`checked=177 local_links=53 errors=0`.

Evidence-sync commit
`c3cb9b489c15e7d177628320e123553c177836d9` (`docs: record task 85 clone
evidence`) was pushed to `main`. A fresh public remote clone at that exact
revision independently reported `clone_mode=remote_git_clone`,
`all_checks_passed=true`, 126/126 checks with no failures,
`clean_git_clone=true`, `clean_tree_after_checks=true`, and a complete suite
of 414 tests in 44.194 seconds with two expected skips. It also emitted the
770-record generated audit and passed documentation links with
`checked=177 local_links=53 errors=0`. Task 85 is fully verified; Task 86 is
the next global task.
