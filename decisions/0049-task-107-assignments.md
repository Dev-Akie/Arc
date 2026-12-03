# ADR 0049: Verify Task 107 assignment parsing without changing the frozen contract

- Status: accepted for Task 107 implementation evidence
- Date: 2026-12-03
- Scope: global roadmap Task 107 only

## Context

The Arc 0.1 grammar and operator policy already select ordinary assignment plus five arithmetic compound-assignment operators. Assignment is right-associative and has lower precedence than binary operators. The existing Stage 0 parser and `Assign` AST node implement these rules, while Task 49 separately defines lvalues, mutability, and semantic rejection.

## Decision

Preserve the authoritative grammar and semantic boundary. Verify the existing parser-to-AST implementation with a task-specific public-source test contract covering every selected operator and ordered pair, precedence, targets, invalid targets, expression statements, spans, and AST serialization. Do not broaden the operator set or move Task 49 checks into the parser.

The parser may retain syntactic member targets in the AST, while the Task 49 semantic policy rejects member mutation in the Arc 0.1 executable subset with `ARC346`. Assignment AST construction is not native code generation; the reference evaluator remains a separate component.

## Consequences

- Task 107 can be verified independently from later assignment type-checking or native lowering tasks.
- The implementation is attributed to the existing `parser.py`, `ast.py`, and `operator_policy.py`; this task adds tests and evidence instead of replacing working code.
- Python remains a temporary Stage 0 bootstrap. Native output and Arc self-hosting remain incomplete.
