# Decision 0058 — Task 116 parser recovery

**Task:** 116 — “Implement syntax error recovery at semicolons and block boundaries without infinite loops.”

**Status:** `verified`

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
- The focused contract passes 10/10; the Task 54/55 plus Task 111–116/compiler/CLI slice passes 93/93. The final synchronized-state full suite passes 620 tests in 615.216 seconds (OK, zero skips); docs 237/53/0, Stage0 native_output=false, toolchain lock valid with zero errors, compileall, and diff checks pass. The public clone passed 157/157 checks at 92ba4832e3bfd84c6f1a1e93867d26fd3b59a52c with a clean clone/tree, focused 10/10, and 620 remote suite tests in 72.950 seconds (OK, two expected nested-gate skips). The generated audit and board classify Task116 verified, Task117 implemented_not_verified. Verified-state commit 4103ad5582af4a1992241b5a95ff2ef74cdf9481 is pushed and public main matches it; evidence-sync hash synchronization remains.

Python stays temporary Stage 0; the reference evaluator is separate from native compilation; Arc self-hosting remains mandatory.
