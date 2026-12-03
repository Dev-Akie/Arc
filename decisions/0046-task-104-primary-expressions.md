# ADR 0046: Task 104 primary expressions

Status: implemented_not_verified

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
record was absent and grouped spans omitted parentheses. The focused contract,
focused Task 103 regression both pass 7/7, and the complete local suite passes
505 tests in 1071.032 seconds with `OK`. The generated audit emits 770 task
records with Task 104 `implemented_not_verified`; board generation, docs
links (`checked=213 local_links=53 errors=0`), Stage 0, toolchain, compileall,
and diff checks pass. Pushed commits and the independent public-clone gate
must still pass before this ADR is promoted to `verified`.
