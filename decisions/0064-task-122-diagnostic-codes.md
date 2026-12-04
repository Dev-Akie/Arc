<!-- SPDX-License-Identifier: Apache-2.0 -->

# Decision 0064 — stable lexer/parser diagnostic code assignments

**Status:** Accepted for Global Task 122 evidence.

## Context

Global Task81 established diagnostic categories and numeric ranges, and the
Stage0 lexer/parser already emit `ARCnnn` diagnostics. However, one complete
catalog mapping each lexer/parser code to its stable semantic condition was
not present. The roadmap requires this policy before source tooling work
continues.

## Decision

Record every literal diagnostic-code emission site in
`spec/diagnostic-codes.md` and `docs/task-122-diagnostic-codes.json`. Preserve
the existing assignments: lexical `ARC100–ARC110`, syntax `ARC200–ARC262` and
`ARC264`. Keep `ARC224` shared only for its same missing-if-after-else
condition. Leave `ARC263` unassigned. Never reuse a code for a different
condition; wording may be clarified without changing the code's semantic
meaning.

Add source-inspection tests that compare the full code inventory to literal
lexer/parser call sites, validate phase/category/range/uniqueness, and exercise
existing codes missing direct runtime regression cases.

## Known limitation

`ARC213` is present at an `expect_identifier` site, but the existing lookahead
already requires an identifier before that site is reached. Keep this source
assignment documented as currently unreachable; do not change parser
dispatch or claim emitted behavior as part of the diagnostic catalog task.
Any change to that syntax decision must be separately reviewed against
contextual type-name identifiers and the authoritative Arc syntax.

## Boundaries

- Python stays temporary Stage 0 bootstrap tooling, not Arc's permanent
  compiler.
- The reference evaluator remains separate from compiler/native compilation.
- This task does not claim native output or self-hosting.
- The Arc grammar and type-system specifications remain unchanged.
- The long-term requirement to write the compiler in Arc and achieve genuine
  self-hosting remains in force.

## Evidence

See `spec/diagnostic-codes.md`, `docs/task-122-diagnostic-codes.md`,
`docs/task-122-diagnostic-codes.json`, and
`tests/test_task_122_diagnostic_codes.py`.
