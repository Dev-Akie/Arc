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
two expected skips. The synchronized-record clone gate remains pending.

Python remains temporary Stage 0. The reference evaluator is not the compiler;
native code generation and Arc self-hosting remain future objectives.
