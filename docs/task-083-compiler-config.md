<!-- SPDX-License-Identifier: Apache-2.0 -->

# Global Task 83 — compiler configuration object

Status: verified

## Exact authoritative definition

`Arc.md:8038` defines Global Task 83 as:

> Implement a compiler configuration object for edition, target, optimization
> mode, output path, and diagnostics format.

The exact requirement is: Implement a compiler configuration object for
edition, target, optimization mode, output path, and diagnostics format.

## Existing boundary

The preserved Stage 0 CLI currently exposes a hard-coded capability report and
a boolean JSON switch. Task 83 will introduce one immutable configuration
object covering the five authoritative fields and will use it for the version
report and command-line options. It will describe the selected target without
claiming that the unavailable x86-64 Linux/ELF native backend exists.

Python remains only the temporary Python Stage 0 bootstrap. The reference
evaluator remains separate from compiler/native compilation, and this
configuration object does not claim native output or Arc self-hosting.

## Verification plan

`tests/test_task_83_compiler_config.py` must pass before promotion. The
complete suite, normal generated audit, roadmap-audit suite, documentation
links, project-board validation, toolchain validation, clean public-clone
reproduction, and `git diff --check` must also pass.

## Verification evidence

- Implementation commit: `6bd9215bffd2365c0ad2fadb19ceca2c933bb62a`
  (`feat: implement task 83 compiler config`), pushed to
  `https://github.com/Dev-Akie/Arc.git` on `main`.
- Verified-state commit: `a36a4fb2896daaa71330039c796880da74170e72`
  (`docs: verify task 83 compiler config`), pushed to `main`.
- Focused Task 83 acceptance suite: 5/5 passed.
- Existing CLI/toolchain/Task 82 compatibility slice: 16/16 passed.
- Roadmap and project-board gate: 18/18 combined tests passed; the generated
  audit contains 770 individual records and the board contains 64 phases and
  860 tasks.
- Documentation links: `checked=173 local_links=53 errors=0`.
- Toolchain lock: `lock_valid=true`, bootstrap Python `3.13.17`, pinned host
  tools; native status remains honestly `blocked` on this Windows host because
  no verified x86-64 Linux/ELF assembler-linker path is available.
- Python byte-compilation and `git diff --check` passed.
- Complete local suite: 403 tests in 366.489 seconds, `OK`.
- Final public remote clean-clone reproduction at verified revision
  `a36a4fb2896daaa71330039c796880da74170e72`: `clone_mode=remote_git_clone`,
  `all_checks_passed=true`, 126/126 checks, no failures,
  `clean_git_clone=true`, and `clean_tree_after_checks=true`; its
  complete-suite check passed 403 tests in 40.804 seconds with two expected
  skips, its generated-audit check emitted 770 records, and its
  documentation-link check passed `checked=173 local_links=53 errors=0`.

Task 83 verifies the Stage 0 configuration boundary only. Python remains
temporary, the reference evaluator remains separate, native output is not
claimed, and Arc self-hosting remains incomplete.
