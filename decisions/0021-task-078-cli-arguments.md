<!-- SPDX-License-Identifier: Apache-2.0 -->

# ADR 0021: Global Task 78 CLI argument contract

Status: Accepted; Global Task 78 verified

Authority: Global Task 78 at `Arc.md:8033`:

> Implement command-line argument parsing for `check`, `tokens`, `ast`,
> `build`, `run` (only when safe/available), and `version` commands.

## Decision

Keep `python -m compiler.stage0.arc0` as the public Stage 0 command entry
point. Use explicit subcommands for `check`, `tokens`, `ast`, `build`, `run`,
and `version`; require a source path for source-oriented commands; and accept
the `--json` output option before or after the selected command. Preserve the
existing `ir` and `fmt` Stage 0 tools without changing their semantics.

`build` must fail safely while native output is unavailable. `run` may execute
only the separate reference evaluator and must not be described as native
compilation. Python remains temporary Stage 0 only and Arc's long-term
self-hosting requirement is unchanged.

## Evidence

The parser implementation is in `compiler/stage0/arc0/cli.py`. Public CLI
behavior is tested by `tests/test_task_78_cli_arguments.py` and the existing
`tests/test_cli.py` suite. The task record defines the command-by-command
behavior and the evidence required for final promotion.

## Verification

The implementation commit is
`a2756cebd880c480dedda1257bfb563c492ccd1c`; the verification commit is
`48a5ae5d39042c1ca35263b6a4aac4dae828a6c8`. The focused Task 78 suite passed
5/5, the combined CLI suite passed 10/10, and the final complete local suite
passed 380 tests in 333.220 seconds. The normal generated audit, roadmap-audit
suite (4/4), documentation links (`163/53/0`), project-board tests (5/5),
toolchain validation, public-clone reproduction, and `git diff --check` all
passed. The public clone at the verification commit reported
`all_checks_passed=true`.
The native backend remains unavailable, `run` is still the separate reference
evaluator, and no permanent-Python, native-output, or self-hosting claim is
made.
