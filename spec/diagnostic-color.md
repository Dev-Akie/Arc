<!-- SPDX-License-Identifier: Apache-2.0 -->

# Arc diagnostic terminal-color policy

## Scope

Terminal color is a presentation choice for human-readable Stage 0 CLI
diagnostics. It does not change diagnostic identity, severity, source spans,
messages, hints, compiler results, or Arc syntax and type rules.

## Selection and fallback

- The CLI uses ANSI color for text diagnostics only when the destination stream
  reports TTY (terminal) status.
- Redirected output uses ordinary plain text, so logs and pipes do not contain
  terminal escape sequences.
- A non-empty `NO_COLOR` environment variable disables color.
- `TERM=dumb` disables color even when the stream reports a terminal.
- If terminal detection is absent or raises an ordinary stream error, the CLI
  falls back to plain text.
- The stable `format_diagnostic` API defaults to plain text. A caller must opt
  into color explicitly; the CLI owns automatic terminal detection.

## Colored fields

Only the severity word is decorated: errors use bold red, warnings bold yellow,
notes bold blue, and help messages bold cyan. The ANSI reset follows the word,
so the diagnostic code, message, source excerpt, underline, and hint remain
readable with their normal terminal colors.

## Structured output

JSON diagnostic payloads are never decorated, even when their destination is a
terminal. Their schema and values remain independent from the terminal
presentation policy.

## Verification boundary

The policy is verified by `tests/test_task_125_terminal_color.py`, which checks
interactive text, redirected fallback, `NO_COLOR`, `TERM=dumb`, JSON output,
and runtime diagnostics. Existing stable plain-text formatting is covered by
Task 81 and Task 123 compatibility tests. This policy changes no Arc grammar,
type-system rule, evaluator behavior, or native-compilation claim.
