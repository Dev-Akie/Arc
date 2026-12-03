# ADR 0047: Task 105 unary-expression parsing

Status: verified

## Context

Global Task 105 requires unary expressions. The Arc 0.1 grammar in
`spec/Arc.ebnf` defines the recursive unary operator set as `!`, `~`, `+`, and
`-`. The parser already handled `!`, `+`, and `-`, but rejected `~`, despite
the frozen operator policy selecting bitwise complement for Arc 0.1.

The project deliberately separates parser syntax from Stage 0 executable
operator support. The checker, reference evaluator, and lowering do not yet
implement `~`; broad reference and pointer prefixes `&` and `*` are excluded
from the Arc 0.1 subset by the operator policy.

## Decision

Use the complete Arc 0.1 unary syntax inventory in `Parser.parse_unary`.
Recursively parse the operand and produce the existing `Unary` AST node with a
span from the prefix token through the operand. Do not add new node types or
claim a semantic/runtime implementation for `~`.

Keep the executable Stage 0 unary set separate. A source program using `~`
parses into an AST but is rejected by Stage 0 checking with `ARC336` until its
later type, evaluator, and lowering work is completed.

## Consequences

- The parser matches the normative Arc 0.1 EBNF for all four prefix forms.
- Prefix chains associate right-to-left and include nested operand spans.
- The existing precedence, postfix grammar, AST ownership, and node family
  remain intact.
- Policy tests can continue to prove that unsupported bitwise operations are
  not falsely presented as executable Stage 0 features.

## Verification

The test-first red run executed nine focused tests and failed five because the
Task 105 artifacts were absent and the parser rejected `~`. The green focused
contract passes 9/9. Task 43 passes 4/4, Task 44 4/4, Task 69 6/6, Task 73
freeze 5/5, Task 104 7/7, and the compiler/IR slice 22/22. The full local suite
passes 514 tests in 71.943 seconds with `OK` and two expected skips.

Audit generation emits 770 task records; board generation reports 64 phases and 860 tasks;
documentation links pass `checked=215 local_links=53 errors=0`; Stage 0 is
Python 3.13.17 `bootstrap_compiler` with `native_output=false`; toolchain
validation is valid with native status `blocked`; compileall and
`git diff --check` pass. The Task 73 freeze checker accepts the 16-file
reviewed manifest with `unreviewed_additions=[]` and conformance
`not_yet_passed`; no grammar or operator selection changed.

Implementation/evidence commit `dfacee148815dc6c19d034a48165862745253257` is
pushed to `origin/main`. The independent public-clone gate for that commit
reports `all_checks_passed=true`, `clean_git_clone=true`,
`clean_tree_after_checks=true`, and no hidden files. Its complete suite passed
514 tests in 65.252 seconds with two expected skips, Task 105 focused tests
passed 9/9, docs links passed `checked=215 local_links=53 errors=0`, and audit
generation emitted 770 records. The audit and task tracker now reflect the
verified implementation evidence.
