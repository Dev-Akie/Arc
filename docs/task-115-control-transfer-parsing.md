# Global Task 115 — control-transfer statement parsing

**Authoritative definition:** “Implement `break`, `continue`, and `return` parsing.” (`Arc.md:8088`)

**Current status:** `verified`

## Scope and frozen syntax

Task 115 verifies lexer-to-AST parsing for the three control-transfer statements already specified in `spec/Arc.ebnf`:

```ebnf
ReturnStatement   = "return" [ Expression ] ";" ;
BreakStatement    = "break" ";" ;
ContinueStatement = "continue" ";" ;
```

The existing `Parser.parse_statement` recognizes all three forms and constructs `ReturnStmt`, `BreakStmt`, and `ContinueStmt`. The return expression is optional and otherwise consumes a full expression. All three statement spans include their required semicolon.

Task 54 remains authoritative for loop-only `break`/`continue` validity, nearest-loop behavior, and loop transfer semantics. Task 55 remains authoritative for return-value typing, return-path analysis, and function exit behavior. This parser task does not change either policy, the EBNF, or runtime/compiler behavior.

## Evidence and test coverage

`tests/test_task_115_control_transfer_parsing.py` contains 10 direct lexer/parser contract tests:

1. Exact roadmap definition plus frozen EBNF, Task 54, and Task 55 requirements.
2. Task record, decision, CI, contributor-reproduction, and test registration.
3. Bare and value returns, including a call with complete argument expressions.
4. Return expression operator precedence.
5. Distinct break/continue AST node types and serialization.
6. Transfers nested in blocks, conditionals, and loops.
7. Source spans that include keyword, optional expression, and semicolon.
8. Frozen missing-terminator diagnostics (`ARC216`, `ARC217`, `ARC218`).
9. Rejection of a malformed return expression.
10. Generated global-audit/project-board agreement with this task manifest.

These parser checks do not duplicate Task 54/55 semantic or reference-evaluator requirements and do not describe interpretation as native compilation.

## Verification record

- Test-first coverage found the existing parser branches for all three statements; no production parser change is justified unless a focused case exposes a gap.
- The initial focused run exposed missing Task 115 records/gate registration and an incorrect test accessor for the callee name. The test now reads `Name.value`; task records and gates are being registered.
- Focused parser contract: 10/10.
- Related Task 54 loops, Task 55 functions/returns, Task 102/103 AST, Task 111 statements, Task 114/115 parser, compiler, and CLI slice: 71/71.
- Complete suite: an initial local run passed 610 tests in 618.577 seconds; the final run against synchronized verified-state records passed 610 tests in 595.055 seconds (`OK`, zero skips).
- Audit generation emitted 770 individual records and regenerated the 64-phase/860-task board. Before public clone evidence passed, Task 115 remained `implemented_not_verified`; it has now been promoted to `verified`, while Task 116 is unchanged.
- Documentation links 235 checked / 53 local / 0 errors; Stage 0 manifest valid with `native_output=false`; toolchain lock valid with zero errors (native Linux/ELF unavailable on Windows); compileall and `git diff --check` pass.
- Independent public clone of implementation commit `2d1c1d56e9fd3a0174802b149676983338622f6a`: 156/156 checks passed, clean clone and post-check tree, no hidden local files. Task 115 focused contract passed 10/10; remote full suite passed 610 tests in 71.741 seconds (`OK`, 2 expected nested-gate skips). Report: `docs/task-115-public-clone-report.json`.
- Public `main` was independently confirmed at the tested implementation commit. Verified-state commit `e5c8ad08ef0c894ded666b48209a10c3a7dcd5cb` records the synchronized verified status; the final evidence-sync commit and public-head confirmation are pending.

Current repository checks: docs 235 checked / 53 local / 0 errors; Stage 0 manifest valid with `native_output=false`; toolchain lock valid with zero errors (native Linux/ELF unavailable on this Windows host); compileall and `git diff --check` pass.

Python remains temporary Stage 0, the reference evaluator remains separate from native compilation, and Arc self-hosting remains mandatory.
