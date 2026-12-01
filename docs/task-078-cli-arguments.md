<!-- SPDX-License-Identifier: Apache-2.0 -->

# Global Task 78 — CLI argument parsing

Status: implemented_not_verified

## Exact authoritative definition

`Arc.md:8033` defines Global Task 78 as:

> Implement command-line argument parsing for `check`, `tokens`, `ast`,
> `build`, `run` (only when safe/available), and `version` commands.

The exact requirement is: Implement command-line argument parsing for `check`, `tokens`, `ast`, `build`, `run` (only when safe/available), and `version` commands.

## Implementation boundary

The public Stage 0 entry point is `python -m compiler.stage0.arc0`, whose
program name is `arc-seed`. `compiler/stage0/arc0/cli.py` now declares the
supported command set, requires a source path for source-oriented commands,
and accepts `--json` either before or after the selected command. The required
commands are:

| Command | Stage 0 behavior |
|---|---|
| `check SOURCE` | Compile and report diagnostics; return zero only when the source is accepted. |
| `tokens SOURCE` | Print the deterministic token stream and diagnostics. |
| `ast SOURCE` | Print the JSON AST representation and diagnostics. |
| `build SOURCE` | Refuse safely with a clear native-backend-unavailable result; it does not pretend to build native code. |
| `run SOURCE` | Run the separate reference evaluator and propagate its Arc exit code; this is not native compilation. |
| `version` | Print the Stage 0 version/capability report, including the temporary Python and unavailable-native boundaries. |

The existing `ir` and `fmt` commands remain available as Stage 0 tools. Their
source argument and JSON option use the same parser contract.

## Evidence

`tests/test_task_78_cli_arguments.py` exercises every required command,
positive AST/token/check/run/version behavior, safe `build` refusal, JSON
option placement, missing/unknown argument rejection, and reference-evaluator
exit-code propagation. The existing `tests/test_cli.py` remains part of the
complete CLI regression surface.

The temporary Python Stage 0 remains only a bootstrap. The reference evaluator
remains separate from compiler/native compilation and remains a semantic
oracle. The reference evaluator remains separate; native output is unavailable
on the current host,
and the long-term requirement remains an Arc-written self-hosted compiler.

## Verification plan

The focused Task 78 suite, complete test suite, normal generated audit,
documentation-link gate, project-board generation, clean public clone, and
`git diff --check` must pass before this record is promoted to `verified`.
