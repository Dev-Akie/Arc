<!-- SPDX-License-Identifier: Apache-2.0 -->

# Decision 0065 — numbered source snippets and span underlining

**Status:** Accepted for Global Task 123 implementation.

## Context

The Stage 0 text formatter prints a source line and one caret at the diagnostic
start. It does not show a line-number gutter, underline the complete span, or
render all lines of a multi-line span. Task 81's deterministic formatting
contract and JSON diagnostic channel must remain covered.

## Decision

Keep the `path:line:column: severity code: message` header and add one-based
numbered source lines plus aligned caret rows for each line in the span. Treat
source offsets as half-open. Use one caret for empty spans/boundaries, expand
tabs to eight-cell stops, and align basic combining and East Asian wide
characters to terminal display cells. Keep hints after the excerpt and leave
JSON structure unchanged.

Update Task 81's exact-format regression to the stable numbered-gutter form;
add Task 123 tests for single-line and partial/multi-line spans, EOF point
spans, multi-digit gutters, tabs/Unicode, no-span diagnostics, and CLI text
versus JSON output.

## Boundaries

- Diagnostic IDs and their meanings from Task 122 remain unchanged.
- Arc grammar and type-system specifications remain unchanged.
- Python remains the temporary Stage 0 bootstrap only.
- The reference evaluator remains separate from the compiler.
- No native-compilation or self-hosting completion is claimed.

## Evidence

See `spec/diagnostic-snippets.md`, `docs/task-123-diagnostic-snippets.md`,
`docs/task-123-diagnostic-snippets.json`, and
`tests/test_task_123_diagnostic_snippets.py`.

