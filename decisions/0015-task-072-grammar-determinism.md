<!-- SPDX-License-Identifier: Apache-2.0 -->

# ADR 0015: Task 72 grammar determinism review

Status: Accepted and verified for Global Task 72

Authority: Global Task 72 at `Arc.md:8018`:

> Review the grammar for ambiguity and verify that the parser can implement it deterministically.

## Decision

Keep `spec/Arc.ebnf` as the sole normative grammar and implement its current
Stage 0 subset with the existing recursive-descent parser. Resolve the two
intentional grammar-prefix overlaps with bounded lookahead: a type plus name is
followed by `(` for a function or `=` for a variable, and `repeat` is followed
by `each` for repeat-each or an identifier for repeat-range. Reject any new
unreviewed alternative conflict until it receives an explicit grammar and
parser decision record.

## Evidence

- `scripts/check_grammar_determinism.py` analyzes the actual EBNF and emits
  `docs/task-072-grammar-determinism.json`.
- The report contains 88 productions, 53 syntactic productions, no undefined,
  unreachable, or left-recursive syntactic productions, no unresolved
  FIRST-set conflicts, seven parser decision rows, and four lexical boundary
  rows.
- `tests/test_task_72_grammar_determinism.py` verifies the exact definition,
  report hash and findings, decision coverage, and 14 repeated parser runs.
- `docs/task-072-grammar-determinism.md` explains the review, accepted
  lookahead, examples, and verification boundary.

## Boundaries

Python remains only the temporary Stage 0 bootstrap. The reference evaluator
remains separate from compiler/native compilation. This ADR verifies grammar
structure and deterministic parsing in the current bootstrap boundary; it does
not claim native output, permanent Python, evaluator/native equivalence, or
Arc self-hosting. Task 73's edition freeze is separate.

No later task is used to satisfy Task 72.

## Reviewed grammar artifact refresh — 2026-12-04

Decision 0061 corrected the Task 61 EBNF to match the syntax already frozen
by Task 54. The grammar was reanalyzed without changing parser behavior; the
determinism report remains verified at 88 productions and 14 cases. The
refreshed canonical grammar hash is
`818afd9747581a6f8a12aff1d782f3698080b848f9d8f1c34e67f4dfccf48122`.
The focused Task 72 tests and complete repository suite pass.
