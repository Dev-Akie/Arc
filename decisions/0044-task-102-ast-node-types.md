# ADR 0044: Task 102 AST node taxonomy

Status: verified

## Context

Global Task 102 requires explicit AST node types for compilation units,
declarations, functions, types, blocks, statements, and expressions. The
existing Stage 0 parser already constructs dataclass nodes in
`compiler/stage0/arc0/ast.py`, but the repository did not yet have a focused
contract that enumerated the taxonomy or proved that a representative parser
program reaches each required family.

## Decision

Treat the dataclass node inventory in
`docs/task-102-ast-node-types.json` as the Task 102 evidence manifest. Keep the
AST taxonomy explicit in `ast.py`, keep parsing in `parser.py`, and validate the
public lexer/parser boundary with
`tests/test_task_102_ast_node_types.py`.

The taxonomy includes `Program`, `VarDecl`, `FunctionDecl`, `Parameter`,
`TypeRef`, `Block`, the current statement nodes, the current expression nodes,
and `SwitchOption` as a supporting switch-clause node. It does not introduce a
new parent-pointer mechanism or redefine source-span ownership; those are Task
103 requirements.

## Consequences

- The current Arc 0.1 AST has a reviewable, machine-readable node inventory.
- Tests verify both the source definitions and parser construction paths.
- Adding a future AST node requires an explicit taxonomy and corresponding
  parser/evidence update rather than an anonymous structure.
- The contract describes the current Stage 0 subset; it does not claim complete
  future grammar coverage, native output, permanent Python, evaluator/compiler
  equivalence, or self-hosting.

## Verification

Focused test: `tests/test_task_102_ast_node_types.py`.

The test-first focused contract passed 4/4 after the expected red run caused
by the absent record. The complete local suite passed 491 tests in 59.617
seconds with two expected skips; the generated audit emitted 770 records;
documentation links passed `checked=209 local_links=53 errors=0`; Stage 0
reported `native_output=false`; toolchain validation was valid with native
status `blocked`; compileall passed; and `git diff --check` passed. The task is
verified based on those local gates, the pushed evidence commit
`8a136c2cd8ae8eed952706424d4f789f501fd7c6` and verified-state commit
`c05c887bf79133c8922b625fd7274e7d000fd69c`, plus the latter's independent
public clean-clone result: all 142 checks passed, the clone and post-check
tree were clean, no hidden files were present, the remote suite passed 491
tests in 60.884 seconds with two expected skips, and the focused Task 102
contract passed 4/4. Task 103 remains separate and not started.
