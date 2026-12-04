# Decision 0057 — Task 115 control-transfer parsing evidence

**Task:** 115 — “Implement `break`, `continue`, and `return` parsing.”

**Status:** `verified`

## Decision

Use the exact productions in `spec/Arc.ebnf` and the existing Task 54/55 policies as the parser contract. Verify `Parser.parse_statement` and the `BreakStmt`, `ContinueStmt`, and `ReturnStmt` nodes directly from lexer tokens. Preserve Task 54 loop-control semantics and Task 55 return semantics without duplicating or revising them.

The existing parser branches appear to implement the three forms, including optional return expressions and required semicolons. Keep parser source unchanged unless the new focused tests demonstrate a concrete gap. Add Task 115-specific evidence and make its test mandatory in CI, audit generation, and clean-clone contributor reproduction.

## Evidence required for verification

- Exact `Arc.md:8088` definition and unchanged EBNF/Task 54/Task 55 policy.
- Positive and negative parser/AST coverage for bare and value returns, complete expressions, `break`, `continue`, nesting, spans, and required semicolons.
- Generated audit/board agreement, full suite, repository checks, and independent public clone of the implementation commit.
- Synchronized verified-state records, commit, and public `main` parity.

## Results so far

- First focused run intentionally preceded task evidence and gate registration; it confirmed missing records/registrations and exposed a mistaken test accessor (`Call.callee.name`). The test now uses the actual `Name.value` field.
- Existing parser implementation was inspected at `compiler/stage0/arc0/parser.py::Parser.parse_statement`; no production gap has been demonstrated yet.
- Focused parser contract: 10/10. Related Task54/55/102/103/111/114/115/compiler/CLI regression slice: 71/71.
- Complete suite: 610 tests in 618.577 seconds, `OK` (zero skips).
- Final complete suite after the manifest, audit, and board all showed `verified`: 610 tests in 595.055 seconds, `OK` (zero skips).
- Audit generation passed with 770 task records; project board generation passed with 64 phases / 860 tasks. Task 115 remains `implemented_not_verified` pending the public clone.
- Public clone of implementation commit `2d1c1d56e9fd3a0174802b149676983338622f6a` passed 156/156 checks, clean clone/post-check tree, zero hidden files, Task 115 focused 10/10, and remote suite 610 tests in 71.741 seconds (`OK`, two expected nested-gate skips). Report: `docs/task-115-public-clone-report.json`.
- Documentation links 235/53/0; Stage0 manifest `native_output=false`; toolchain lock valid with zero errors (native Linux/ELF unavailable on Windows); compileall and `git diff --check` pass.
- Task 54 and Task 55 remain the authorities for loop control legality and return semantics. Task 115 verifies syntax/AST only.

The parser/AST requirements are verified. Verified-state commit `e5c8ad08ef0c894ded666b48209a10c3a7dcd5cb` and evidence-sync commit `82d8edac33eeb87bd04d5b047299b785d0e6ea3e` are pushed; public `main` independently matches the evidence-sync commit and the working tree is clean.

Python is temporary Stage 0; the reference evaluator is separate from native compilation; Arc self-hosting remains mandatory.
