# Decision 0055 — Task 113 switch parsing evidence

**Task:** 113 — “Implement `switch`, `option`, and `default` parsing.”

**Status:** `verified`

## Decision

Keep the frozen switch syntax in `spec/Arc.ebnf` and its established control-flow policy in Global Task 53 authoritative. Verify the current `Parser.parse_switch` and `SwitchStmt`/`SwitchOption` construction with dedicated direct parser tests. Do not duplicate or modify semantic requirements from Task 53, or describe Stage 0 parsing as native compilation.

The existing parser already implements the required switch, option, and default productions. No parser-source edit is justified for Task 113. The change adds task-specific tests and makes their execution mandatory in CI, audit generation, and clean-clone contributor reproduction.

## Evidence required for verification

- Exact `Arc.md:8086` definition and unchanged EBNF/Task 53 boundaries.
- Focused positive and negative parser/AST coverage for options, patterns, guards, default, ordering, nested blocks, delimiters, terminator, and spans.
- Generated audit and board agreement, complete suite, repository checks, and independent public clone of the implementation commit.
- Synchronized verified-state commit and public `main` parity.

## Local results so far

- Focused parser contract: 10/10.
- Task 53/102/103/111/112/compiler/CLI regression slice: 64/64.
- Roadmap, generated-board, audit, and clean-copy gate: 19 tests passed in 264.846 seconds.
- Complete direct suite before promotion: 590 tests passed in 643.400 seconds (`OK`, no skips). Final complete suite after audit/board promotion: 590 tests passed in 674.415 seconds (`OK`, no skips).
- Documentation links 231/53/0; Stage 0 passed with `native_output=false`; toolchain lock valid with zero errors and native x86-64 Linux/ELF unavailable; compileall passed.
- Generated audit has 770 records and board 64 phases/860 tasks; both show Task 113 `verified` and Task 114 `implemented_not_verified`.

The independent public clone of implementation/evidence commit `45d54dfb8f9384b044616bce49c23aeed7c29907` passed 154/154 checks with a clean clone and post-check tree, no hidden local files, Task113 focused tests 10/10, and complete suite 590 tests in 79.573 seconds (`OK`, two expected nested-gate skips). Report: `docs/task-113-public-clone-report.json`. The implementation/evidence commit is pushed to public `main`; generated audit and board classify Task113 `verified` and Task114 `implemented_not_verified`. The final local complete suite passed 590 tests in 674.415 seconds (`OK`, no skips). Verified-state commit `946300c64bfefcff8c0b9e2e65596245855e37d6` and evidence-sync commit `72dae57218b1414fc17bcf0f490d9e038d978a65` are pushed; public `main` matches and the working tree is clean.

Task 113 remains unverified until all evidence is present and the gates pass. Python is the temporary Stage 0 bootstrap; the reference evaluator stays separate from native compilation; Arc self-hosting remains mandatory.
