# Decision 0050: Task 108 call-expression boundary

Date: 2026-12-03

## Context

Global Task 108 is defined in `Arc.md` as “Implement function calls and
argument lists.” The frozen Arc 0.1 grammar in `spec/Arc.ebnf` makes calls a
postfix operation with an optional comma-separated list of full expressions.
Task 55 already freezes positional named-function semantics separately.

## Decision

- Preserve the normative call and argument-list grammar without modification.
- Keep zero-argument calls valid; require non-empty lists to have expressions
  on both sides of every comma, with no trailing comma.
- Parse arguments as full expressions and preserve their source order in the
  existing `Call` AST node.
- Keep postfix chaining in the parser as specified by the grammar. Keep the
  Task 55 named-function, arity, and argument-type checks in semantic analysis.
- Do not claim this parser/AST task is native compilation or evaluator/compiler
  equivalence.

## Evidence

`tests/test_task_108_function_calls.py` exercises empty, ordered, nested, and
full-expression argument lists; postfix composition; spans and AST
serialization; and malformed separators/delimiters. The existing
`Parser.parse_postfix` and `Call` AST implementation satisfy these cases, so
this task requires no compiler source edit.

Python remains temporary Stage 0 only. The reference evaluator remains
separate from native compilation, and Arc self-hosting remains the long-term
objective.
