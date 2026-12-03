# ADR 0046: Task 104 primary expressions

Status: verified

## Context

Global Task 104 requires primary expressions for literals, names, and
parenthesized expressions. `spec/Arc.ebnf` additionally includes array
literals in its `PrimaryExpression` production. The Stage 0 parser already
constructed these node forms, but had no Task 104-specific contract, and
parenthesized groups returned the inner node's narrower span without their
delimiters.

## Decision

Keep the existing AST forms: scalar literals use `Literal`, identifiers use
`Name`, and arrays use `ArrayLiteral`. Parse a parenthesized full expression
recursively, require its closing delimiter, and return the existing expression
node with its span extended from the opening through closing parenthesis. Do
not introduce an extra Group node; grouping is represented by the expression
tree shape and its source span.

Retain `ARC260` for an empty parenthesized expression and `ARC258` for a
missing close delimiter. Verify the complete primary form boundary in
`tests/test_task_104_primary_expressions.py` while keeping operator behavior,
postfix productions, declaration grammar, and full malformed-input coverage
within their own tasks.

## Consequences

- Parenthesized expression diagnostics and source tooling can highlight the
  complete grouped primary expression.
- AST ownership remains an ordinary rooted tree and continues to satisfy the
  Task 103 same-source and containment rules.
- Stable AST debug output does not gain a synthetic grouping node.
- This records a Stage 0 parser implementation; it does not claim native
  compilation, permanent Python, evaluator/compiler equivalence, or
  self-hosting.

## Verification

The test-first red run ran six focused tests and failed three because the task
record was absent and grouped spans omitted parentheses. The focused contract
and Task 103 regression both pass 7/7; the complete local suite passes 505
tests in 1071.032 seconds with `OK`. Implementation commit
`b75e3baf505cbf46e70472a4c9780fbb27607ad6` is pushed. The independent public
clone gate at that exact revision reports all 144 checks passed, a clean clone
and post-check tree, no hidden local files, 505 remote tests in 71.411 seconds
with two skips, Task 104 focused 7/7, Task 103 regression 7/7, generated audit
770 records, and documentation `checked=213 local_links=53 errors=0`. Stage 0
remains the Python bootstrap with `native_output=false`; native output remains
blocked. Task 104 is verified; Task 105 is next.
