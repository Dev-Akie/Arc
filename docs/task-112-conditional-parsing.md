# Global Task 112 — conditional statement parsing

**Status:** `verified`

**Authoritative definition:** “Implement `if`, `else if`, and `else` parsing, including nested conditionals.” (`Arc.md:8085`)

## Scope and authority

Task 112 verifies parser construction for the frozen Arc 0.1 conditional grammar. The authoritative production is in `spec/Arc.ebnf`; `spec/control-flow-policy.md` (Task 52) freezes the branch order, optional final `else`, nested-statement behavior, and required semicolon. The parser must build a conditional with one required `if` branch, zero or more `else if` branches, an optional final `else`, and nested conditionals in any branch body.

The complete conditional ends with one semicolon. Each branch body uses the existing Task 51 block grammar. A second final `else`, an `else if` after a final `else`, a detached `else`, missing condition delimiters, and a missing complete-conditional terminator must be rejected. Task 52 owns branch execution, boolean-condition semantics, and scope behavior; this task does not claim those as new parser functionality.

## Existing implementation reviewed

`compiler/stage0/arc0/parser.py::Parser.parse_if` already parses the frozen production into `IfStmt`, retaining source-order condition/body pairs and the optional `else_block`. `parse_condition_block` enforces the parentheses and block forms; `parse_if` consumes the required trailing semicolon and spans the complete construct. Test-first verification found one missing frozen diagnostic: `else (` entered the final-else block parser and reported `ARC221` instead of the Task 52 `ARC224` for a malformed `else if`. `Parser.parse_if` now reports `ARC224` for this unambiguous missing-`if` form; the EBNF and accepted syntax remain unchanged. Python remains the temporary Stage 0 parser; the reference evaluator remains separate from compiler/native compilation, and Arc self-hosting remains the long-term objective.

## Verification coverage

`tests/test_task_112_conditionals.py` exercises the parser boundary by tokenizing source and parsing it into the public AST. It verifies:

- the exact `Arc.md` definition and unchanged EBNF / Task 52 policy;
- a simple `if` with no fallback;
- multiple ordered `else if` branches and an optional final `else`;
- nested conditionals in `if`, `else if`, and `else` bodies;
- AST serialization and the complete conditional source span, including `;`;
- rejection of missing parentheses, missing whole-conditional `;`, a malformed `else if` body, repeated/follow-on `else` forms, and a detached `else`;
- synchronization between the task manifest, generated global audit, and project board;
- registration in CI and the contributor-reproduction gate.

Initial test-first run: parser behavior tests passed while the new evidence-record test correctly failed because the Task 112 record and decision were not yet present. The policy assertion was adjusted to normalize a wrapped authoritative sentence. A later negative test then failed on the real `ARC224` gap (`ARC252`/`ARC221` were emitted); the parser was minimally corrected and the full focused contract now passes. No grammar change was made.

## Verification results

- Focused Task 112 parser contract: 13/13.
- Related Task 52, Task 102/103 AST, compiler, and CLI regressions: 44/44.
- Final complete suite after manifest/audit/board synchronization: 580 tests in 626.520 seconds, `OK`, no skips.
- Roadmap-audit suite: 4/4; generated audit has 770 records and marks Task 112 `verified`; generated board has 64 phases/860 tasks and agrees.
- Documentation links: 229 checked, 53 local, zero errors.
- Stage 0 manifest: passed with `native_output=false`. Toolchain lock: valid with zero errors; native Linux/ELF remains unavailable on Windows. `compileall` and `git diff --check` passed.
- Independent public remote-clone gate: revision `606ed66516f1ee9ea5432f633925bda5fa0b0989`; 153/153 checks passed, clean clone/tree, zero hidden files. Task 112 focused test 13/13; remote complete suite 580 tests in 76.825 seconds (`OK`, two expected nested-gate skips). Full report: `docs/task-112-public-clone-report.json`.
- Implementation/evidence commit: `606ed66516f1ee9ea5432f633925bda5fa0b0989`. Verified-state commit: `451d35e0d4c5dbfc15b5374f72d9a17aa6d2db8c`, pushed to public `main`; final evidence-sync commit is being prepared.

The manifest, generated audit, and project board all classify Task 112 `verified`. The synchronized verified-state commit `451d35e0d4c5dbfc15b5374f72d9a17aa6d2db8c` is pushed and currently matches public `main`. The final evidence-sync commit and public-head confirmation must pass before Task 113 begins.
