<!-- SPDX-License-Identifier: Apache-2.0 -->

# Decision 0062 — bounded Stage 0 parser nesting

- **Status:** accepted for the Task 120 Stage 0 implementation
- **Task:** 120
- **Date:** 2026-12-04

## Context

The Stage 0 parser recursively descends through grouped expressions, unary
operators, assignments, nested blocks, call arguments, array expressions, and
binary operators. Before this decision, deeply nested parentheses could raise
an uncaught Python `RecursionError`. Task 57's recursion policy only guards the
separate reference evaluator and does not protect the parser.

## Decision

The Stage 0 parser enforces a maximum of 64 active guarded recursive-descent
entries. Exceeding it emits compile-time parser diagnostic `ARC264` at the
current source token, with a stable limit-bearing message and an actionable
hint to reduce nested expressions or blocks. The existing synchronization
logic remains responsible for recovery after the error.

Bounded parser fuzz uses fixed byte and Unicode seeds, 128 cases from each
input class with a maximum length of 512 characters, and four explicit
80-level adversarial shapes. Every case runs through `SourceFile -> Lexer ->
Parser`; host exceptions and invalid token/program/diagnostic spans count as
failures. This campaign demonstrates reproducible coverage, not exhaustive
fuzzing.

The limit and diagnostic apply only to the temporary Python Stage 0 parser.
The normative Arc grammar and type system are unchanged. A future Arc-written
compiler must provide an equivalent controlled depth failure, but may use a
different implementation mechanism so long as the language contract is
preserved. This decision makes no native machine-stack claim.

## Consequences

- Host recursion exhaustion becomes a deterministic compiler diagnostic for
  the guarded Stage 0 parser constructs.
- Programs with up to 24 tested levels remain accepted; deeper programs are
  rejected when the guarded-entry limit is crossed.
- The bounded fuzzer remains standard-library-only and separate from the
  evaluator, native backend, and self-hosting work.
- The exact fuzz and safety evidence remains recorded under Task 120.
