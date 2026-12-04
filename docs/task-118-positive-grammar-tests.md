# Global Task 118 — positive parser tests for every grammar production

**Authoritative definition:** “Add positive parser tests for every grammar production.” (`Arc.md:8091`)

**Current status:** `partially_implemented`; completion is blocked by a syntax specification conflict requiring project-owner resolution.

## Audit

The normative grammar at `spec/Arc.ebnf` has 88 named production definitions. Existing tests for Tasks 102–117 exercise substantial positive parser coverage, but no dedicated exhaustive matrix currently maps positive parser inputs to all 88 definitions.

## Blocking conflict: `RepeatEachStatement`

`spec/Arc.ebnf` defines `RepeatEachStatement` as `repeat each`, followed by an optional parenthesized pair of identifiers, followed by a required identifier, then `in`. Taken literally, the indexed form is `repeat each (index, item) value in values { ... };`.

The verified Global Task 54 policy in `spec/control-flow-policy.md` instead freezes these forms:

- `repeat each item in collection { ... };`
- `repeat each (index, item) in collection { ... };`

A direct lexer/parser probe confirms that the parser accepts the Task 54 indexed form. The literal EBNF expansion with the extra identifier is rejected with `ARC239`, “expected `in` in a repeat-each loop.”

Both documents carry authoritative syntax: the EBNF identifies itself as normative, while Task 54's verified policy freezes exact boundary syntax. No documented precedence rule resolves the discrepancy. Task118 cannot honestly claim a positive parser test for every production until the owner decides which form is canonical. The roadmap definition and either syntax document have not been edited, and parser source has not been changed.

## Verification state

- Exact Task118 definition read from `Arc.md:8091`.
- Grammar inventory: 88 named productions.
- Confirmed behavior: Task54 form accepted; literal EBNF expansion rejected with `ARC239`.
- No Task118 tests have been added and no complete suite has been attributed to this task.
- Task118 remains `partially_implemented`. Task119's existing generated-audit status is `partially_implemented` based on pre-existing parser tests and compile-fail fixtures. Task119 is not eligible while Task118 remains incomplete; no new Task119 work was started in this review.

## Resolution needed

Choose whether the repeat-each syntax is the verified Task54 form or the literal EBNF expansion. Once resolved, update only the authorized authoritative specification/implementation, then add positive tests for all 88 grammar productions and continue Task118 verification.
