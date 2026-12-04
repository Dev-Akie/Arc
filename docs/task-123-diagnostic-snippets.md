<!-- SPDX-License-Identifier: Apache-2.0 -->

# Global Task 123 — diagnostic source snippets

**Authoritative definition (`Arc.md:8105`):** “Render source snippets with line/column indicators and underline spans.”

**Status:** `verified`

## Implementation

`compiler/stage0/arc0/diagnostics.py::format_diagnostic` retains the stable
`path:line:column` diagnostic header and now delegates source excerpts to
`_render_source_snippet`. The renderer displays numbered lines, computes
caret rows from half-open source offsets, and spans every line touched by a
diagnostic. Tab expansion and Unicode display widths keep the underline
aligned in terminal output. Hints remain after the excerpt; JSON remains
structured and unchanged.

## Test-first evidence

The initial Task 123 acceptance run failed on the existing behavior: it
printed no line-number gutter, underlined only the start position, omitted
later lines in a multi-line span, and omitted a final empty line for an EOF
point span. The tests cover these cases plus partial endpoints, a two-digit
line number, tab/wide/combining characters, missing spans, and CLI text versus
JSON output. Task 81's exact-format test now pins the deterministic numbered
gutter and complete span underline.

## Boundaries

This implementation extends human-readable Stage 0 compiler diagnostics. It
does not change Task 122 diagnostic codes, JSON fields, Arc syntax, or the
type system. Python remains temporary Stage 0; the reference evaluator remains
separate; no native compilation is claimed. Native code generation and the
Arc-written self-hosted compiler remain required future goals.

## Verification

The Task123 focused suite passes 11/11; Task81's stable diagnostic formatter
tests pass 4/4 with the updated exact output; the related Task59/CLI/
Task80/Task85/Task122 regression slice passes 42/42; and the complete suite
passes 671 tests in 611.731 seconds (`OK`). Documentation links pass 253
checked / 53 local / 0 errors; Stage 0 reports `native_output=false`; the
toolchain lock is valid with native Linux/ELF output unavailable on this host;
compileall and `git diff --check` pass. The final generated audit and board
write 770 individual task records and a 64-phase/860-task board; both classify
Task123 as `verified`.

**Next global task:** Task124, only after Task123 is verified and committed.

Verified-state commit: `4ef59e201d6a0f99fc0ce0407d7ff16f01d1927d` (`feat(diagnostics): render numbered source spans`).
