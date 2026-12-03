# Global Task 105 — Unary expressions

Status: verified

## Exact authoritative definition

Task 105 is defined in `Arc.md:8078`:

> Implement unary expressions.

The normative Arc 0.1 grammar is `spec/Arc.ebnf:96-98`:

```ebnf
UnaryExpression = UnaryOperator UnaryExpression | PostfixExpression ;
UnaryOperator   = "!" | "~" | "+" | "-" ;
```

The selected prefix inventory is `ARC_01_UNARY_OPERATORS` in
`compiler/stage0/arc0/operator_policy.py`. This task covers parsing and AST
construction in the roadmap's parser/AST phase.

The four forms are logical not `!`, bitwise complement `~`, unary plus `+`,
and unary minus `-`.

## Implementation

`Parser.parse_unary` in `compiler/stage0/arc0/parser.py` recognizes all four
Arc 0.1 prefix operators and recursively parses another unary expression as
the operand. This makes chains right-nesting, so `~-+value` is represented as
`Unary("~", Unary("-", Unary("+", Name("value"))))`.

The parser computes each `Unary` span from its prefix token through its full
operand. Parenthesized operands retain the Task 104 delimiter-inclusive span;
postfix call and indexing operations remain inside the unary operand. Unary
operators bind more tightly than binary operators as required by the frozen
Task 44 precedence table.

## Stage 0 boundary

Task 105 is parse only for bitwise complement `~`; it does not claim its type
checking, execution, IR lowering, or native implementation.
The current Stage 0 compiler rejects a program containing `~` with
`ARC336` (unsupported expression). The separate reference evaluator remains
separate and is not described as native compilation.

The Arc 0.1 operator policy excludes reference and pointer prefix forms `&`
and `*`; those broader design forms are not pulled into this task. Missing
operands remain syntax errors (`ARC260`).

## Verification contract

`tests/test_task_105_unary_expressions.py` covers:

1. The exact global definition, EBNF inventory, task record, manifest, and ADR.
2. AST node creation for logical not `!`, bitwise complement `~`, unary plus
   `+`, and unary minus `-`.
3. Right-to-left nesting for chained prefixes and full source spans.
4. Unary precedence over binary operators.
5. Postfix call/index operations and parenthesized expressions as operands.
6. Missing operand diagnostics and rejection of out-of-scope reference/pointer
   prefixes.
7. Parse-only treatment of `~`, including the Stage 0 `ARC336` execution
   boundary.

The initial test-first run executed nine tests and failed five checks: the Task
105 record was absent, and four assertions exposed that the parser rejected
`~` as `ARC260`. After adding the complete Arc 0.1 parser inventory, evidence
record, and manifest, the focused contract passes 9/9. The Task 43 and Task 44
policy regressions, Task 69 precedence/associativity matrix, Task 104 primary
regression, and compiler/IR regression slice also pass.

The complete local discovery suite passes 514 tests in 71.943 seconds with
`OK` and two expected skips under the contributor-gate environment. The Task
73 freeze checker passes for all 16 hashed authority files; its focused
contract passes 5/5, with no unreviewed syntax additions and conformance still
`not_yet_passed`. Before promotion, generated audit emitted 770 records with
Task 105 `implemented_not_verified`; board generation reports 64 phases/860 tasks;
documentation links pass `checked=215 local_links=53 errors=0`; Stage 0 reports
Python 3.13.17 `bootstrap_compiler`/`native_output=false`; toolchain validation
is `lock_valid=true` with native status `blocked`; compileall and
`git diff --check` pass. Implementation/evidence commit
`dfacee148815dc6c19d034a48165862745253257` is pushed to `origin/main`, and its
independent public-clone gate passed.

The independent clone report states `all_checks_passed=true`,
`clone_mode=remote_git_clone`, `clean_git_clone=true`,
`clean_tree_after_checks=true`, and `hidden_local_files=[]`. Its complete suite
passed 514 tests in 65.252 seconds with two expected skips; the Task 105
focused contract passed 9/9; documentation links passed
`checked=215 local_links=53 errors=0`; and audit generation emitted 770 task
records. The synchronized task record and audit now reflect the verified
implementation and its independent clone evidence.

## Boundaries

- Python remains only the temporary Stage 0 bootstrap.
- The reference evaluator remains separate from the compiler and native
  compilation.
- This parser/AST task does not claim bitwise-complement execution, complete
  expression grammar, native output, permanent Python, or self-hosting.

## Current status

The unary AST syntax is implemented and Task 105 passes the independent
public-clone verification recorded above.
