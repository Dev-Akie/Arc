<!-- SPDX-License-Identifier: Apache-2.0 -->

# Global Task 83 — compiler configuration object

Status: implemented_not_verified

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
