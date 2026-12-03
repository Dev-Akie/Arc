# Decision 0052: Task 110 function-declaration parser contract

Date: 2026-12-03

## Context

Global Task 110 is defined at `Arc.md:8083`. Its exact definition is:
"Implement function declarations, parameters, and return annotations." The
frozen syntax is in `spec/Arc.ebnf` lines 20-24; explicit annotation policy is Global Task 42, and
function semantics and visibility details are frozen separately by Global
Task 55.

## Decision

- Preserve the normative type-first declaration syntax, optional visibility,
  ordered `Type Identifier` parameters, block body, and required trailing
  semicolon exactly as specified.
- Keep parsing syntax separate from Task 42/55 semantic checking and from the
  reference evaluator/native compilation boundary.
- A `FunctionDecl` source span begins at the first declaration token,
  including visibility, and ends after the required semicolon.
- An array `TypeRef` span covers the complete `Type[]` annotation, including
  both brackets; this keeps parameter and function AST source ranges complete.
- Do not reintroduce the obsolete `function` keyword, arrow return syntax,
  inference of function signatures, or syntax from later Arc editions.

## Evidence

The test-first contract in `tests/test_task_110_function_declarations.py`
checks every builtin type in return and parameter positions, visibility and
parameter-list forms, source spans, serialization, and malformed declarations.
Its initial red runs exposed the two source-span omissions and passed after the
minimal fixes in `compiler/stage0/arc0/parser.py`.

The focused contract passes 7/7; related Tasks 42/55/102/103/108/109/110
regressions pass 45/45; the guarded complete suite passes 555 tests with two
expected nested-gate skips; audit generation emits 770 records and board
generation emits 64 phases/860 tasks. Documentation, Stage 0, toolchain lock,
compileall, and diff checks pass. Task 110 remains
`implemented_not_verified` until independent public clean-clone gates and
synchronized evidence updates pass.

Implementation/evidence commit `56b525d14f939fdd605126e1f5ccc5768e63929e` is
on public `main`. Its first independent public-clone gate passed with
`clean_git_clone=true`, `all_checks_passed=true`,
`clean_tree_after_checks=true`, and the complete 555-test suite passing with
two expected skips.

The evidence-sync commit `69f81a640f6c2ab798c38f93e55b1c595124401c` also
passed its public clone: 151 checks, zero failures, clean clone and
post-check tree, and 555 tests with two expected skips. Both required public
clone gates are now recorded. The direct complete suite passed 555 tests in
541.648 seconds with no skips. Audit generation and the Task 30 clean-copy
contributor gate pass; the generated audit and board both classify Task 110
verified. A first promotion audit failed because the generated verified-row
description omitted the Task 110 record paths required by the roadmap audit;
the generator was corrected and rerun successfully. Task 110 is now verified
for parser/AST syntax and evidence. The verified-state commit
`8677b932b7f975e1d1900d035f94c87b72894b17` also passed a public remote clone
with 151 checks, zero failures, a clean clone and post-check tree, 555 tests
in 86.367 seconds (`OK`, two expected skips), Task 110 focused 7/7, and
`git diff --check` passing. This confirms the committed verified audit and
board state.

Python remains temporary Stage 0. The reference evaluator is not the compiler;
native code generation and Arc self-hosting remain future objectives.
