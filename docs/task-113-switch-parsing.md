# Global Task 113 — switch statement parsing

**Authoritative definition:** “Implement `switch`, `option`, and `default` parsing.” (`Arc.md:8086`)

**Current status:** `verified`

## Scope and frozen syntax

Task 113 verifies Stage 0 parser and AST construction for the existing switch grammar. It does not redefine syntax or semantics from verified Global Task 53. The normative production remains in `spec/Arc.ebnf`; `spec/control-flow-policy.md` keeps option-before-default ordering, one optional default, matching policy, diagnostics, and the required semicolon authoritative.

The production is:

```ebnf
SwitchStatement = "switch" "(" Expression ")" "{"
                  { OptionClause } [ DefaultClause ] "}" ";" ;
OptionClause = "option" Expression { "," Expression }
               [ "if" Expression ] Block ;
DefaultClause = "default" Block ;
```

The existing `Parser.parse_switch` constructs a `SwitchStmt` containing the switch expression, source-ordered `SwitchOption` nodes, and an optional default `Block`. Each option keeps one or more expression patterns, an optional guard, its block, and a source span. It accepts the grammar's zero-or-more options and optional default, rejects option-after-default (`ARC262`) and duplicate default (`ARC230`), rejects unknown clause forms (`ARC231`), and requires the complete switch semicolon (`ARC233`). Nested switches parse recursively as block statements.

No parser implementation change was needed: direct token-to-parser tests confirm the existing method follows the frozen productions and spans. This task adds the missing task-specific contract, generated-record enforcement, CI registration, and clean-clone contributor-gate coverage. The Task 53 grammar and policy files are unchanged.

## Evidence and test coverage

`tests/test_task_113_switch_parsing.py` tests the public parser boundary (lexer tokens to AST), not type checking or evaluation. Its 10 cases cover:

1. Exact roadmap definition, EBNF productions, and frozen Task 53 policy.
2. Task record, decision, CI and contributor-gate registration.
3. A switch with no options/default and a switch without default.
4. Ordered option clauses, comma-separated patterns, optional guards, and bodies.
5. Optional default AST and deterministic AST serialization shape.
6. Nested switches inside option and default blocks.
7. Switch source span including the required trailing semicolon.
8. Missing required delimiters and option/default blocks.
9. Rejected option-after-default, duplicate default, malformed clause, and missing terminator.
10. Generated audit/project-board definition and status agreement.

The policy's semantic rules (pattern typing, duplicate pattern values, guards, matching, and no fall-through) remain covered by Global Task 53. Task 113 only verifies syntactic construction; it is not evidence of native compilation or of the reference evaluator acting as a compiler.

## Verification record

- Initial test-first run exposed absent Task 113 record and gate registration; syntax/AST examples reached the parser successfully. One truncated-switch negative case was adjusted to require a parse failure without asserting an error code not fixed by the authoritative policy.
- Focused suite: 10 tests passed.
- Related Task 53 switch policy, Task 102/103 AST, Task 111/112 parser, compiler, and CLI regression slice: 64 tests passed.
- Audit/board and clean-copy roadmap gate: 19 tests passed in 264.846 seconds; audit generator emitted 770 records; project board emitted 64 phases/860 tasks. After the public clone passed, both generated records now show Task 113 `verified` and Task 114 `implemented_not_verified`.
- Final complete suite after audit and board show Task 113 `verified`: `python -m unittest discover -s tests -q` passed 590 tests in 674.415 seconds (`OK`, no skips). This supersedes the earlier 643.400-second pre-promotion run.
- Documentation links: 231 checked, 53 local links, zero errors. Stage 0 check passed with `native_output=false`; toolchain lock is valid with zero errors, while native x86-64 Linux/ELF remains unavailable on Windows. Compileall passed for compiler/scripts/tests.
- `git diff --check` passed after the final record and generated audit/board updates.
- Independent public clean-clone gate passed for commit `45d54dfb8f9384b044616bce49c23aeed7c29907`: 154/154 checks; clean Git clone and post-check tree; no hidden local files; Task113 focused contract 10/10; complete clone suite 590 tests in 79.573 seconds (`OK`, two expected nested-gate skips). Report: `docs/task-113-public-clone-report.json`.
- Implementation/evidence commit: `45d54dfb8f9384b044616bce49c23aeed7c29907`, pushed to public `main`.
- Verified-state commit: `946300c64bfefcff8c0b9e2e65596245855e37d6`. Final evidence-sync commit `72dae57218b1414fc17bcf0f490d9e038d978a65` is pushed; public `main` matches it and the working tree is clean. The synchronized-state complete suite passed 590 tests in 674.415 seconds.

Python remains only the temporary Stage 0 bootstrap. The reference evaluator remains separate from compiler/native compilation, and Arc self-hosting remains mandatory long-term work.
