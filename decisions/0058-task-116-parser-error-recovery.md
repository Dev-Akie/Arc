# Decision 0058 — Task 116 parser recovery

**Task:** 116 — “Implement syntax error recovery at semicolons and block boundaries without infinite loops.”

**Status:** `implemented_not_verified`

## Decision

Keep the frozen Arc grammar and diagnostic policy unchanged. Preserve semicolons as recovery synchronization points and leave a closing brace for the block that owns it. Add a local progress guard to block recovery: after a parse error, if synchronization has not advanced the cursor, advance once unless at EOF or the owning `}`. This mirrors the existing top-level progress protection and prevents a recovery loop from spinning forever.

## Evidence required

- Exact roadmap definition and parser-recovery source inspection.
- Positive tests proving valid later statements/declarations are parsed after malformed input.
- Tests proving nested and unmatched closing-brace behavior.
- An isolated timeout test for malformed input and a regression test that injects a no-op synchronizer.
- CI, contributor-reproduction, audit-generator, manifest, generated audit, and board integration.
- Full suite, documentation and toolchain gates, public clone, verified-state commit, and independent public-head confirmation.

## Current evidence

- Before the implementation change, the ordinary malformed-input tests passed, but the no-op-synchronizer subprocess timed out after five seconds, exposing a block recovery non-progress loop.
- `Parser.parse_block` now advances on an unchanged cursor for non-EOF, non-`}` tokens after synchronization. It still leaves `}` for its block caller.
- The complete focused contract passes 10/10, and the Task 54/55 plus Task 111–116/compiler/CLI slice passes 93/93. The full suite passes 620 tests in 622.891 seconds (OK, zero skips); docs, Stage0, toolchain lock, compileall, and diff checks pass. Audit generation passed with 770 tasks and the board regenerated 64 phases/860 tasks; Task 116 remains implemented_not_verified. Public clone and synchronized commits remain pending.

Python stays temporary Stage 0; the reference evaluator is separate from native compilation; Arc self-hosting remains mandatory.
