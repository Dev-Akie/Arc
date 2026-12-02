<!-- SPDX-License-Identifier: Apache-2.0 -->

# Global Task 86 — clean-checkout Stage 0 build test

Status: verified

## Exact authoritative definition

`Arc.md:8041` defines Global Task 86 as:

> Add a clean-checkout build test for the Stage 0 executable.

The exact requirement is: Add a clean-checkout build test for the Stage 0
executable.

## Decision and implementation boundary

The clean-checkout gate is `scripts/check_clean_checkout_stage0.py`. It clones
a committed source repository into an isolated temporary directory using Git,
checks that the checkout starts without hidden or untracked project files,
runs `scripts/build_stage0.py --check` twice, and requires identical
`arc-stage0-build-manifest-v1` output. It then runs the declared Stage 0
entry point, `python -m compiler.stage0.arc0 version`, and checks a valid Arc
example from the clean checkout.

The Stage 0 executable in this task is the declared temporary Python entry
point. The manifest explicitly reports `native_output=false`; native output is not claimed;
this task does not claim native executable generation, a permanent
Python compiler, reference-evaluator/native equivalence, or Arc self-hosting.
Python remains temporary
Stage 0 only, and the reference evaluator remains separate from
compiler/native compilation.

## Verification plan

`tests/test_task_86_clean_checkout.py` creates a temporary committed source
repository so the test exercises a real clean Git clone without depending on
the current working tree's uncommitted files. The public reproduction gate
also runs the script against the authoritative remote `main` branch. Task 86
is not verified until the focused test, complete suite, generated audit,
documentation, toolchain, diff, commit, push, and public clean-clone checks
pass.

## Verification evidence

The initial test-first run was intentionally red because the Task 86 record,
ADR, and clean-checkout script did not yet exist. The implementation now has
the focused gate passing 2/2; the complete local suite passes 416 tests in
455.687 seconds with `OK`; the roadmap/audit gate passes 6/6; documentation
links pass `checked=179 local_links=53 errors=0`; the board generates 64 phases
and 860 tasks; toolchain validation passes with `lock_valid=true`, bootstrap
Python `3.13.17`, and native status `blocked`; compileall and
`git diff --check` pass. Implementation commit
`ea250be60f58298929a099c8e583fd318cf873c4` (`feat: add task 86 clean
checkout build test`) and verified-state commit
`4978b1df9dc93266d454c5b6aff6602dea32ddc4`
(`docs: verify task 86 clean checkout build`) were pushed to `main`. A fresh
public remote clone at the verified-state revision passed the contributor gate
with `all_checks_passed=true`, `clone_mode=remote_git_clone`,
`revision=4978b1df9dc93266d454c5b6aff6602dea32ddc4`,
`clean_git_clone=true`, `clean_tree_after_checks=true`, and 127/127 checks,
including the dedicated `clean-checkout Stage 0 executable` check. Its
complete suite passed 416 tests in 54.122 seconds with two expected skips; its
generated audit emitted 770 records; and documentation links passed
`checked=179 local_links=53 errors=0`.

Task 86 is verified for the temporary Python Stage 0 clean-checkout
entry-point/build boundary only; native output, permanent Python,
evaluator/native equivalence, and Arc self-hosting are not claimed.
