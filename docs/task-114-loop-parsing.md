# Global Task 114 — loop statement parsing

**Authoritative definition:** “Implement `repeat` counting, `repeat each`, `while`, and `do while` parsing.” (`Arc.md:8087`)

**Current status:** `verified`

## Scope and frozen syntax

Task 114 verifies Stage 0 parser and AST construction for the loop productions already frozen in `spec/Arc.ebnf`. Global Task 54 remains authoritative for loop behavior, binding scope, endpoint policy, condition typing, control transfer, and terminator diagnostics. This task does not revise either specification.

```ebnf
RepeatStatement       = RepeatRangeStatement | RepeatEachStatement ;
RepeatRangeStatement  = "repeat" Identifier "from" Expression "to" Expression
                        [ "step" Expression ] Block ";" ;
RepeatEachStatement   = "repeat" "each"
                        ( Identifier
                        | "(" Identifier "," Identifier ")" )
                        "in" Expression Block ";" ;
WhileStatement        = "while" "(" Expression ")" Block ";" ;
DoWhileStatement      = "do" Block "while" "(" Expression ")" ";" ;
```

This excerpt follows the reviewed Task 61 grammar correction recorded in
Decision 0061. It reflects the Task 54 item-only and `(index, item)` forms;
Task 114's parser behavior and AST are unchanged.

The existing `Parser.parse_repeat`, `parse_while`, and `parse_do_while` construct `RepeatRangeStmt`, `RepeatEachStmt`, `WhileStmt`, and `DoWhileStmt`. They parse complete expressions in range endpoints, optional steps, iterable expressions and conditions; support both repeat-each binding forms; recursively parse nested loop blocks; and consume each form's required trailing semicolon.

No parser-source change is currently justified: test-first syntax cases reach the expected AST with correct semicolon-inclusive spans. Dedicated task records and CI/audit/contributor-gate enforcement are present. Task 54 still owns runtime semantics and exact loop policy.

## Evidence and test coverage

`tests/test_task_114_loop_parsing.py` tests lexer-token-to-AST parsing directly. Its 10 contract tests cover:

1. Exact roadmap definition and unchanged EBNF/Task 54 policy.
2. Task record, decision, CI and clean-clone gate registration.
3. Counting repeat with full endpoint expressions, optional step, and no-step form.
4. `repeat each` item-only and index/item binding forms.
5. While/do-while condition and body fields, including AST serialization.
6. Recursive nesting of the four loop statement forms.
7. Full source spans including each required trailing semicolon.
8. Malformed range, repeat-each, while, and do-while headers/blocks.
9. Frozen form-specific missing-semicolon diagnostics (`ARC240`, `ARC244`, `ARC247`, `ARC251`).
10. Generated global audit and project-board status agreement.

These parser tests do not assert loop execution, type checking, or native compilation. Task 54's separate tests retain the evaluator/type/IR loop semantics and remain the source for those rules.

## Verification record

- Initial test-first run confirmed the positive parser examples and most negative forms; failures were confined to missing Task 114 records/gate registration, a policy sentence assertion boundary, and a malformed test fixture that accidentally included the terminator. The fixture and assertion were corrected; no production parser gap has been found.
- Focused parser contract: 10 tests passed.
- Related Task 54 loops, Task 102/103 AST, Task 111-114 parser, compiler, and CLI regression slice: 77 tests passed.
- Complete suite: an initial local run passed 600 tests in 719.972 seconds; the final run against synchronized verified-state records passed 600 tests in 597.643 seconds (`OK`, zero skips).
- Before the public clone passed, audit/board generation emitted 770 individual task records and a 64-phase / 860-task board with Task 114 `implemented_not_verified`. After public-clone evidence passed, regeneration changed Task 114 to `verified`; Task 115 is unchanged.
- Documentation links: 233 checked, 53 local, 0 errors. Stage 0 build check passed with `native_output=false`; the pinned toolchain lock validated with zero errors. Native Linux/ELF remains unavailable on this Windows host and is outside this parser task. `compileall` and `git diff --check` passed.
- Independent public clone of implementation commit `de1fc62ee1f6ee38aff0dca70ea07f2e4ad0c9b0`: 155/155 checks passed, `clean_git_clone=true`, `all_checks_passed=true`, `clean_tree_after_checks=true`, and no hidden local files. Task 114 focused contract: 10/10; remote full suite: 600 tests in 73.730 seconds (`OK`, 2 expected nested-gate skips). Report: `docs/task-114-public-clone-report.json`.
- Public `main` was confirmed at implementation commit `de1fc62ee1f6ee38aff0dca70ea07f2e4ad0c9b0`, verified-state commit `e00b4e9f528fa41245a6a12d7c2e86f5f78080c4`, and metadata-sync commit `e822ee70b26a5e3fe40c3c270ce97b91c7fc7f26`. The local tree was clean after the sync push. Task 115 is next.

Python remains temporary Stage 0. The reference evaluator remains separate from compiler/native compilation, and Arc self-hosting remains mandatory long-term work.
