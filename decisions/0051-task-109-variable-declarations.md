# Decision 0051: Task 109 declaration syntax boundary

Date: 2026-12-03

## Context

Global Task 109 is defined in `Arc.md` as “Implement variable and constant
declarations.” The normative `spec/Arc.ebnf` defines initialized keyword-led
`var`/`const` declarations with optional type annotations and initialized
type-first declarations. Global Task 41's `spec/binding-policy.md` freezes the
separate binding semantics.

## Decision

- Preserve the exact EBNF declaration forms and required semicolon.
- Parse each initializer as a full expression and preserve it, the optional
  annotation, mutability kind, identifier, and complete source span in the
  existing `VarDecl` AST.
- Keep inference, mutability, initialization, duplicate-name, and shadowing
  behavior in the Task 41 semantic policy. Do not broaden or reinterpret that
  policy as part of parser implementation.
- Do not claim this Stage 0 parser/AST contract is native compilation or
  evaluator/compiler equivalence.

## Evidence

`tests/test_task_109_variable_declarations.py` verifies each frozen syntax
form, local/global placement, AST metadata, expression initializers, source
ownership, serialization, and malformed declarations. The existing parser
and AST meet this syntax contract, so compiler source remains unchanged.

Python remains temporary Stage 0 only. The reference evaluator remains
separate from native compilation, and Arc self-hosting remains the long-term
objective.
