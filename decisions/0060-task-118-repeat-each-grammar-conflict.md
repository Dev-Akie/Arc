# Decision 0060 — Task 118 repeat-each grammar conflict

**Task:** 118 — “Add positive parser tests for every grammar production.”

**Decision status:** `pending_owner_resolution`

## Evidence

- `Arc.md:8091` is the exact Global Task118 definition.
- `spec/Arc.ebnf` calls itself the normative Arc 0.1 grammar and defines `RepeatEachStatement` as an optional parenthesized pair followed by a required identifier before `in`.
- The verified Global Task54 policy in `spec/control-flow-policy.md` freezes only `repeat each item in collection` and `repeat each (index, item) in collection`.
- A read-only parser probe accepts the Task54 indexed form and rejects the literal EBNF expansion `repeat each (index, item) value in values` with `ARC239`.

## Hold

Do not rewrite either authoritative syntax source, change parser behavior, or mark Task118 verified until the project owner resolves which form is canonical. Once resolved, add the exhaustive positive test matrix for all 88 named EBNF productions. Task119's existing audit status is `partially_implemented` from pre-existing parser tests and compile-fail fixtures; global sequencing keeps it ineligible until Task118 is verified. No new Task119 work was started during this investigation.
