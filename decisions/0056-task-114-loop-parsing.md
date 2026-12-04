# Decision 0056 — Task 114 loop parsing evidence

**Task:** 114 — “Implement `repeat` counting, `repeat each`, `while`, and `do while` parsing.”

**Status:** `implemented_not_verified`

## Decision

Use the frozen `spec/Arc.ebnf` productions and Global Task 54 syntax policy as the contract. Verify `Parser.parse_repeat`, `Parser.parse_while`, `Parser.parse_do_while`, and the four loop AST node types through direct lexer/parser tests. Preserve the separate Task 54 runtime/type/control-flow semantics.

The existing parser methods already implement the required forms; test-first evidence has not shown a production parser gap. No compiler-source or normative specification edit is justified. The focused test contract is present and mandatory in CI, audit generation, and clean-clone contributor reproduction.

## Evidence required for verification

- Exact `Arc.md:8087` definition and unchanged EBNF/Task 54 boundaries.
- Positive and negative parser/AST coverage for all four loop forms, both repeat-each binding shapes, optional step, nesting, spans, blocks, and semicolons.
- Generated audit and board agreement, full suite, repository checks, and independent public clone of the implementation commit.
- Synchronized verified-state records, commit, and public `main` parity.

## Local results so far

- Focused lexer/parser/AST contract: 10/10.
- Task 54 loop semantics, Task 102/103 AST, Task 111-114 parser, compiler, and CLI regression slice: 77/77.
- The parser source and frozen grammar/policy remain unchanged because direct syntax tests found no missing production behavior.
- Complete suite: 600 tests in 719.972 seconds, `OK` (zero skips).
- Generated audit: 770 records; generated board: 64 phases / 860 tasks. Both classify Task 114 `implemented_not_verified` pending the independent public clone.
- Repository checks pass: docs 233 checked / 53 local / 0 errors; Stage 0 manifest `native_output=false`; toolchain lock valid with zero errors (native Linux/ELF remains unavailable on Windows); compileall; `git diff --check`.

The independent public clone and commit promotion checks are still pending; Task 114 remains unverified.

Task 114 verifies parsing/AST only. Python remains temporary Stage 0, the reference evaluator is separate from native compilation, and self-hosting remains mandatory.
