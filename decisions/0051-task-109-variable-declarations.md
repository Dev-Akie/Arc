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

## Verification evidence

The Task 109 focused contract passes 7/7; Task 41/108 regression tests pass
19/19; roadmap-audit tests pass 4/4; the guarded complete suite passes 548
tests with two nested clean-clone checks skipped. Two independent public
clones, at implementation/evidence commit
`f671311997c774d7576eae3edd183a135ccbba50` and synchronized-record commit
`1aaf93b35ee76c03f273625f6c9dce18ed32d8cc`, each pass 150/150 checks with
clean clone/tree, zero hidden files, 548 full-suite tests with two expected
skips, focused Task 109 7/7, audit 770, and docs `223/53/0`.

Task 109 is verified only for parsing and constructing the existing `VarDecl`
AST. The public remote-clone gate for status-promotion commit
`d20b723b15e159e357a3634be1bfe9e07ef50c5e` passed with a clean clone, all
configured checks passing, a clean post-check tree, and no hidden local files.
GitHub reported the direct push bypassed PR-only and required `stage0` rules;
this is not treated as hosted CI success.
