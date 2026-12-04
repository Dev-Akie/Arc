<!-- SPDX-License-Identifier: Apache-2.0 -->

# Decision 0067: Task 125 terminal-color behavior

**Status:** verified for Global Task 125.

## Context

Global Task125 requires terminal color with a plain-text fallback. Existing
diagnostics have stable text and JSON renderers, so color must remain a CLI
presentation detail and must not alter JSON or diagnostic semantics.

## Decision

The Stage 0 CLI enables ANSI color only for text diagnostics sent to a stream
that reports TTY status. A non-empty `NO_COLOR`, `TERM=dumb`, unavailable TTY
detection, or redirected stream selects plain text. The diagnostic formatter
itself defaults to plain text and accepts an explicit color option. The CLI
colors only the severity word and resets immediately after it.

## Consequences

- Interactive error/warning/note/help severities are distinguishable by color.
- Scripts, pipes, and captured logs retain plain text.
- JSON output remains escape-free and structurally unchanged.
- The existing stable plain-text formatter remains the default for direct
  callers and compatibility tests.
- No Arc syntax, type-system, evaluator, or native-code-generation behavior
  changes.

## Verification evidence

`tests/test_task_125_terminal_color.py` passes 9/9. The Task125/Task81/Task123/
Task124/CLI regression slice passes 44/44, and the complete suite passes 695
tests in 617.318 seconds (`OK`). Documentation links pass 259 files / 53 local
links / 0 errors; Stage0 reports `native_output=false`; the toolchain lock,
compileall, and `git diff --check` pass. The final sanitized audit generation
exited 0 and wrote 770 individual task records and a 64-phase/860-card project
board, both classifying Task125 `verified`. The first generator attempt
exposed an incomplete inherited `GIT_CONFIG_*` override; successful reruns
removed only those process-local overrides and passed without changing Git's
machine or repository configuration.
