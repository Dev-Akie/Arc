# Global Task 116 — parser error recovery

**Authoritative definition:** “Implement syntax error recovery at semicolons and block boundaries without infinite loops.” (`Arc.md:8089`)

**Current status:** `verified`

## Scope

This task verifies recovery after malformed declarations/statements at semicolon and closing-brace boundaries, preservation of each block's closing brace, continued parsing of later valid statements/declarations, and finite progress when synchronization cannot move the parser cursor. It preserves the Arc EBNF and existing diagnostic categories/codes. It does not expand into Task 117 AST pretty-printing or Task 119's complete negative fixture inventory.

The existing `Parser.parse` recovers at top-level semicolons and braces. `Parser.parse_block` recovers at semicolons and intentionally leaves `}` to its owning block. A test-first isolated no-op-synchronizer case exposed that block recovery itself lacked the explicit unchanged-cursor fallback already present at top level: malformed input repeated forever. `Parser.parse_block` now advances by one token only when recovery made no progress and the parser is neither at EOF nor on the owning closing brace. The normal synchronizer still consumes semicolons; closing braces remain for `expect("}")`.

## Test coverage

`tests/test_task_116_parser_error_recovery.py` contains 10 tests for:

1. The exact Task 116 roadmap definition.
2. Recovering at a statement semicolon and parsing the following return.
3. Preserving a nested block's `}` and resuming both outer and top-level parsing.
4. Recovering from multiple malformed statements in one block.
5. Recovering from a top-level malformed declaration at its semicolon.
6. Making progress past an unmatched top-level `}`.
7. Terminating a repeated malformed-input corpus in a subprocess with a timeout.
8. Terminating and progressing when a deliberately no-op synchronizer is injected.
9. Registration of the task record/test in CI, contributor reproduction, and audit generation.
10. Agreement between the manifest, generated audit, and project board.

The two isolated subprocess checks bound failures; they do not rely on an in-process thread timeout that could leave a hung parser running.

## Evidence and verification

- Test-first red evidence: the no-op synchronizer child process timed out after five seconds against the pre-fix parser, while the ordinary malformed-input behavior tests passed.
- After adding the block-level progress guard, all eight behavior and termination tests passed.
- The complete focused contract now passes 10/10 after registering the artifacts and gates.
- The Task 54/55, Task 111–116, compiler, and CLI regression slice passes 93/93. The full suite first passed 620 tests in 622.891 seconds and then passed 620 tests in 615.216 seconds against synchronized verified records (OK, zero skips). Documentation links passed 237 checked/53 local/0 errors; Stage0 reports native_output=false; the toolchain lock is valid with zero errors, while native Linux/ELF is unavailable; compileall and git diff --check passed. The generated 770-task audit and 64-phase/860-task board classify Task116 verified. The public clone passed 157/157 checks at implementation commit 92ba4832e3bfd84c6f1a1e93867d26fd3b59a52c, with a clean clone/tree, focused 10/10, and remote suite 620 tests in 72.950 seconds (OK, two expected nested-gate skips). Verified-state commit 4103ad5582af4a1992241b5a95ff2ef74cdf9481 is pushed and public main matches it; evidence-sync hash synchronization remains.

Python remains temporary Stage 0, reference evaluation remains separate from native compilation, and Arc self-hosting remains mandatory.
