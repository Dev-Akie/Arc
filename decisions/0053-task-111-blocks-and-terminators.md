# Decision 0053 — Task 111 block and statement source spans

**Date:** 2026-12-04  
**Global task:** 111 — “Implement blocks and expression/statement termination rules.”  
**Status:** Accepted implementation detail; Task 111 verification remains pending.

## Context

The authoritative EBNF defines expression statements and the return, break,
and continue statements with a trailing semicolon. It defines a standalone
nested block statement as `Block ";"`. Global Task 51 freezes the same block
syntax and the missing-semicolon diagnostic. The existing parser consumed
the nested block's semicolon but left it outside the returned AST node's
source span.

## Decision

Include the completed-block semicolon in the `Block.span` of a standalone
nested block statement. Continue to require the existing `};` form and keep
all normative grammar, diagnostic codes, and statement behavior unchanged.

## Consequences

- Source tools see the complete statement range, including its terminator.
- Existing block syntax and the Task 51 scope/evaluation/formatting policies
  remain authoritative.
- This is a source-span correction in the temporary Python Stage 0 parser; it
  does not claim native compilation or self-hosting.

Python is strictly the temporary Stage 0 bootstrap. The reference evaluator
remains separate from compiler/native compilation. Arc self-hosting remains
the long-term objective.
