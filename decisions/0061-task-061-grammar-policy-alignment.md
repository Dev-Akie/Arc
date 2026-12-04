<!-- SPDX-License-Identifier: Apache-2.0 -->

# Decision 0061 — Align Task 61 EBNF with frozen Task 54 loop syntax

**Status:** Accepted as a grammar-artifact correction; no Arc syntax change.

## Authority and evidence

- Global Task 54 (`Arc.md:7997`) is verified and freezes both `repeat each item
  in collection` and `repeat each (index, item) in collection`.
- `docs/task-061-grammar.md` says the Task 61 EBNF covers every syntax surface
  selected by preceding Arc 0.1 policy tasks. Task 61 therefore had to encode
  Task 54's already-frozen spelling.
- Arc.md Part XXVIII, §183 expresses the binding as
  `Identifier | (Identifier, Identifier)`, followed by `in`.
- Task 61 introduced the EBNF after Task 54, but its original
  `RepeatEachStatement` added an extra required identifier after the optional
  pair. The parser accepts the frozen Task 54 forms and rejects that extra-name
  spelling with `ARC239`.
- Global Task 73 froze the Arc 0.1 grammar and requires a reviewed decision,
  manifest update, positive/negative/diagnostic/conformance coverage, and the
  complete repository gate for grammar corrections. Its previous manifest
  omitted `spec/control-flow-policy.md`, the source containing Task 54's exact
  syntax.

## Decision

The Task 61 grammar must represent the prior Task 54 policy. Define
`RepeatEachStatement` with one `Identifier` or the two-identifier indexed pair,
then `in`; do not require a third identifier. This aligns the EBNF with the
already-implemented parser, Task 54, and the Arc 0.1 grammar in Arc.md. It does
not change accepted parser behavior or add a language feature.

Add `spec/control-flow-policy.md` and this decision to the reviewed Task 73
manifest so the two-source alignment remains protected. Keep
`unreviewed_additions` empty and the first conformance suite marked
`not_yet_passed`.

## Verification plan

- Positive fixture: both item-only and indexed forms compile through Stage 0.
- Negative fixture: the obsolete extra-identifier form reports `ARC239`.
- Task 61 tests assert the grammar form and exercise both fixtures.
- Task 73 tests verify that the grammar, Task 54 policy, and this decision are
  included in the frozen manifest.
- Run the complete repository suite, audit generation, edition-freeze checker,
  and `git diff --check` before promoting Task 61.

Python remains temporary Stage 0. The reference evaluator remains separate
from compiler/native compilation. Native code generation and Arc self-hosting
remain future requirements.
