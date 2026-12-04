<!-- SPDX-License-Identifier: Apache-2.0 -->

# Global Task 125 — terminal color with plain-text fallback

**Authoritative definition (`Arc.md:8107`):** “Support terminal color with a plain-text fallback.”

**Status:** `verified`

## Implementation

`compiler/stage0/arc0/cli.py` detects whether the diagnostic destination is a
TTY and falls back to plain text for redirected output, a non-empty
`NO_COLOR`, `TERM=dumb`, or a stream without usable terminal detection.
`compiler/stage0/arc0/diagnostics.py::format_diagnostic` can color the severity
word when explicitly requested while retaining plain text as its default.
Errors are bold red, warnings bold yellow, notes bold blue, and help messages
bold cyan. The CLI applies that option only to human-readable text diagnostics,
including runtime failures. Structured JSON remains escape-free.

The exact behavior is frozen in `spec/diagnostic-color.md` and
`decisions/0067-task-125-terminal-color.md`.

## Test-first evidence

`tests/test_task_125_terminal_color.py` was added before the implementation.
The red baseline failed for interactive compile and runtime diagnostics because
neither path emitted ANSI color, and because the Task 125 evidence artifacts
were absent. The tests cover colored TTY output, redirected plain text,
`NO_COLOR`, `TERM=dumb`, JSON output while attached to a terminal, runtime
diagnostics, and the required evidence files. Existing Task 81 and Task 123
tests protect stable default plain text.

## Verification

The focused Task125 suite passes 9/9. The Task125/Task81/Task123/Task124/CLI
regression slice passes 44/44. The complete suite passes 695 tests in 617.318
seconds (`OK`). Documentation links pass 259 Markdown files checked / 53 local
links / 0 errors. The Stage0 manifest check passes with Python 3.13.17 and
`native_output=false`; the toolchain lock is valid, with the x86-64 Linux/ELF
assembler-linker unavailable on this Windows host. `compileall` and
`git diff --check` pass.

The first audit-generator attempt reached the audit write, then its registered
Task30 clean-clone gate failed because the host injected an incomplete
`GIT_CONFIG_*` override into test subprocesses (`git init` reported missing
`GIT_CONFIG_VALUE_0`). The full suite and subsequent audit generation were
rerun with those environment-only overrides removed from the test process.
The sanitized generator's final status-sync run exited 0 and wrote 770
individual task records plus the 64-phase/860-card board. It classifies
Task125 `verified` in both generated artifacts. No machine or repository Git
configuration was changed.

## Boundaries

This is presentation-only behavior in the temporary Python Stage 0 CLI.
Python remains temporary, the reference evaluator remains separate from the
compiler/native path, and native code generation and Arc self-hosting remain
future requirements.

**Next global task:** Task 126, only after Task125 is fully verified and committed.

Verified-state implementation commit: `a44c82dd90e5faff282fc0add191e80eb09d3e2a` (`feat(diagnostics): add terminal color fallback`).
