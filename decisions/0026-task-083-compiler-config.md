<!-- SPDX-License-Identifier: Apache-2.0 -->

# ADR 0026: Global Task 83 compiler configuration

Status: Accepted; Global Task 83 verified

Authority: Global Task 83 at `Arc.md:8038`:

> Implement a compiler configuration object for edition, target, optimization
> mode, output path, and diagnostics format.

## Decision

Represent the five compiler-selection fields as one immutable
`CompilerConfig`: edition, target, optimization mode, optional output path,
and diagnostics format. Validate non-empty edition/target values and the
Stage 0-supported optimization and diagnostic-format vocabularies. Preserve
the existing CLI commands while allowing configuration options before or after
the subcommand, and expose the normalized object in the version report.

The target field records intent and does not claim that the unavailable
x86-64 Linux/ELF assembler-linker path or native backend exists. Python is the
temporary Python Stage 0 bootstrap, the reference evaluator remains separate,
and Arc self-hosting remains a future requirement.

## Evidence

The implementation boundary is `compiler/stage0/arc0/config.py` and
`compiler/stage0/arc0/cli.py`. Dedicated acceptance coverage is
`tests/test_task_83_compiler_config.py`.

## Verification

Implementation commit `6bd9215bffd2365c0ad2fadb19ceca2c933bb62a` was pushed to
`https://github.com/Dev-Akie/Arc.git`, followed by verified-state commit
`a36a4fb2896daaa71330039c796880da74170e72`. The focused Task 83 suite passed 5/5;
the compatibility slice passed 16/16; the roadmap/board gate passed 18/18
combined tests; the complete suite passed 403 tests in 366.489 seconds with
`OK`; documentation links passed `checked=173 local_links=53 errors=0`;
toolchain validation passed with native status `blocked`; and `git diff --check`
passed. The final public remote clean-clone reproduction at
`a36a4fb2896daaa71330039c796880da74170e72` reported `all_checks_passed=true`,
126/126 checks, no failures, `clean_git_clone=true`,
`clean_tree_after_checks=true`, 403 tests in 40.804 seconds with two expected
skips, a 770-record generated audit, and
documentation links `checked=173 local_links=53 errors=0`. These checks verify
the temporary Python Stage 0 boundary only and do not claim native compilation,
evaluator/native merger, or Arc self-hosting.
