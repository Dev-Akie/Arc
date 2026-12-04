# Decision 0056 — Task 114 loop parsing evidence

**Task:** 114 — “Implement `repeat` counting, `repeat each`, `while`, and `do while` parsing.”

**Status:** `verified`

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
- Final complete suite after the manifest, audit, and board all showed `verified`: 600 tests in 597.643 seconds, `OK` (zero skips).
- Pre-clone generated audit: 770 records; board: 64 phases / 860 tasks. Both kept Task 114 `implemented_not_verified` pending public-clone evidence; they were regenerated to `verified` after that evidence passed.
- Repository checks pass: docs 233 checked / 53 local / 0 errors; Stage 0 manifest `native_output=false`; toolchain lock valid with zero errors (native Linux/ELF remains unavailable on Windows); compileall; `git diff --check`.
- Public clone of implementation commit `de1fc62ee1f6ee38aff0dca70ea07f2e4ad0c9b0` passed 155/155 checks, with a clean clone and post-check tree, zero hidden files, Task 114 focused 10/10, and 600 full-suite tests in 73.730 seconds (`OK`, two expected nested-gate skips). Report: `docs/task-114-public-clone-report.json`.

The evidence satisfies Task 114's parser/AST requirements. Verified-state commit `e00b4e9f528fa41245a6a12d7c2e86f5f78080c4` and metadata-sync commit `e822ee70b26a5e3fe40c3c270ce97b91c7fc7f26` are pushed; public `main` matches the latter and the working tree is clean. Task 115 is next.

Task 114 verifies parsing/AST only. Python remains temporary Stage 0, the reference evaluator is separate from native compilation, and self-hosting remains mandatory.
