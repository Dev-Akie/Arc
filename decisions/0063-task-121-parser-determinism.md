<!-- SPDX-License-Identifier: Apache-2.0 -->

# Decision 0063 — verify parser determinism at the parser boundary

**Status:** accepted for Global Task 121 evidence.

## Context

The earlier Task 72 checks repeated compilation over representative examples,
but Task 121 requires parser determinism and AST equivalence. Task 118 now has
the complete positive grammar matrix, and Task 119 has the negative parser
matrix, so both can be used as the authoritative test corpus.

## Decision

Run the lexer and parser directly in two independent Stage 0 Python processes,
using different `PYTHONHASHSEED` values. Compare canonical AST structure,
recursive spans, diagnostics, and expected parse outcomes for all 108 Task 118
and Task 119 cases. Record SHA-256 digests per category in the deterministic
report. Include spans independently because `ast_to_data` intentionally omits
span metadata.

## Boundaries

- This is a Stage 0 parser check, not a native compilation claim.
- The reference evaluator is not used and remains separate from the compiler.
- Python remains temporary bootstrap tooling, never Arc's permanent compiler.
- No authoritative Arc grammar or type-system specification changes.
- The two-process corpus check is repeatable evidence, not an exhaustive proof
  over every possible source program.
- An Arc-written compiler and genuine self-hosting remain required roadmap
  outcomes.

## Evidence

See `docs/task-121-parser-determinism.md`,
`docs/task-121-parser-determinism.json`,
`docs/task-121-parser-determinism-report.json`, and
`tests/test_task_121_parser_determinism.py`.
