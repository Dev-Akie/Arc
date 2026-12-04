# Decision 0060 — Task 118 repeat-each grammar conflict

**Task:** 118 — “Add positive parser tests for every grammar production.”

**Decision status:** `resolved_by_task_61_decision_0061`

## Evidence

- `Arc.md:8091` is the exact Global Task118 definition.
- `spec/Arc.ebnf` calls itself the normative Arc 0.1 grammar and defines `RepeatEachStatement` as an optional parenthesized pair followed by a required identifier before `in`.
- The verified Global Task54 policy in `spec/control-flow-policy.md` freezes only `repeat each item in collection` and `repeat each (index, item) in collection`.
- A read-only parser probe accepts the Task54 indexed form and rejects the literal EBNF expansion `repeat each (index, item) value in values` with `ARC239`.

## Hold

Do not rewrite either authoritative syntax source, change parser behavior, or mark Task118 verified until the project owner resolves which form is canonical. Once resolved, add the exhaustive positive test matrix for all 88 named EBNF productions. Task119's existing audit status is `partially_implemented` from pre-existing parser tests and compile-fail fixtures; global sequencing keeps it ineligible until Task118 is verified. No new Task119 work was started during this investigation.

## Resolution — 2026-12-04

The hold above is historical and has been superseded by reviewed Decision
0061. Task 54 froze the item-only and indexed two-identifier bindings before
Task 61 introduced the EBNF. Decision 0061 aligned `RepeatEachStatement` to
that existing syntax, and Task 61 passed its complete verification gate. The
parser and language behavior did not change. Task 118 may now test both valid
forms in its positive production matrix; Task 119 remains ineligible until
Task 118 is verified.
