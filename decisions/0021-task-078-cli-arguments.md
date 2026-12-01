<!-- SPDX-License-Identifier: Apache-2.0 -->

# ADR 0021: Global Task 78 CLI argument contract

Status: Accepted; implementation complete, verification pending for Global Task 78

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
