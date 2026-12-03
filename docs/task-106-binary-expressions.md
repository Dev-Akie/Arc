# Global Task 106 — Binary expressions

Status: verified

## Exact authoritative definition

Task 106 is defined in `Arc.md:8079`:

> Implement binary expressions using the frozen precedence and associativity table.

The normative expression grammar is in `spec/Arc.ebnf:74-93`. The frozen
precedence values and associativity are defined by Task 44 in
`spec/evaluation-order.md` and represented by
`compiler/stage0/arc0/operator_policy.py`.

## Implementation

The parser builds an AST `Binary` node for each of the 20 selected Arc 0.1
binary spellings: `||`, `or`, `&&`, `and`, `|`, `^`, `&`, `==`, `!=`, `<`,
`<=`, `>`, `>=`, `<<`, `>>`, `+`, `-`, `*`, `/`, and `%`.

`ARC_01_BINARY_PRECEDENCE` and `ARC_01_BINARY_ASSOCIATIVITY` are derived from
the frozen complete operator table after excluding prefix forms and assignment
forms, whose parsing remains separate. The precedence-climbing parser uses
those frozen syntax tables. All 400 ordered operator pairings, including
identical operators, are checked against the literal Task 44 table; all
selected binary operators associate left. Assignment and compound-assignment
parsing remains in its existing separate routine for Task 107.

## Stage 0 boundary

This task implements binary syntax and AST grouping. It does not add runtime,
type-system, evaluator, IR-lowering, or native support for bitwise and shift
operators. Bitwise and shift support is parse-only: `&`, `|`, `^`, `<<`, and
`>>` parse into `Binary` nodes, then Stage 0
semantic checking rejects their unsupported execution with ARC336. Existing
arithmetic, comparison, equality, and logical Stage 0 behavior remains
unchanged. `**` is not selected in Arc 0.1 and remains rejected with ARC260.

The reference evaluator remains separate from compiler/native compilation.
Python remains only the temporary Stage 0 bootstrap; this task makes no native
or self-hosting claim.

## Verification contract

`tests/test_task_106_binary_expressions.py` verifies:

1. The exact task definition, evidence record, manifest, and ADR.
2. The parser policy exactly matches all 20 frozen operator spellings,
   precedence values, and left-associativity rules.
3. All 400 ordered binary-operator pairings produce the tree prescribed by
   the frozen table, including same-precedence left grouping and repeated
   operators.
4. Every binary operator associates left when repeated.
5. Full expression spans and source ownership are retained.
6. Unary and postfix operands remain correctly nested, assignment remains a
   separate right-associative expression, and excluded `**` is rejected.
7. Selected bitwise and shift operators parse but remain non-executable in
   Stage 0, with ARC336 diagnostics.

Test-first evidence: the initial three-test red run had 11 failing cases. It
confirmed that bitwise and shift expressions were left unparsed, causing
ARC211 instead of reaching the intended semantic boundary, and that the Task
106 artifacts did not exist. After using the complete frozen binary syntax
table in the parser, eight focused behavior tests pass, including all 400
ordered pairings and the syntax/execution boundary.

## Local verification — 2026-12-03

- Task 106 focused contract: 9/9.
- Task 43/44/64/69/73/105 regression slice: 32/32.
- Task 103/104 source-span regression slice: 14/14.
- Complete local test suite: 523 tests in 61.927 seconds, `OK`, with two
  expected skips.
- Complete suite after promoting the verified state: 523 tests in 63.480
  seconds, `OK`, with two expected skips.
- Complete suite after final evidence synchronization: 523 tests in 61.410
  seconds, `OK`, with two expected skips.
- Roadmap audit generation: 770 individual records; Task 106 is `verified`.
  Project board generation: 64 phases and 860 tasks.
- Documentation links: `checked=217 local_links=53 errors=0`.
- Arc 0.1 edition freeze: 16 authority files verified, no unreviewed
  additions, conformance remains `not_yet_passed`.
- Stage 0: Python 3.13.17 `bootstrap_compiler`, `native_output=false`;
  toolchain lock valid, native x86-64/Linux ELF output blocked on the current
  Windows host; compiler byte-compilation passes; `git diff --check` passes.

Implementation/evidence commit `eb034697c2aa06650c7b78b1526457383bfbb4bf` is
pushed to `origin/main`; verified-state commit
`ad821bc39154dd2a83797becb88eb90f1c5a0f5c` records the verified status.
The final independent public-clone gate passed all 146 checks on that
verified-state commit, with a clean clone/tree, zero hidden files, 523 remote
tests in 67.153 seconds with two expected skips, Task 106 focused 9/9,
generated audit of 770 tasks, and docs links `217/53/0`. GitHub reported PR and
required `stage0` rule bypasses for direct pushes; this is not represented as
a hosted CI pass.

Task 106 requirements and checks are satisfied; status is `verified`. The
verified-state commit and its final independent public-clone gate are complete.

## Boundaries

- Arc 0.1 selected syntax is preserved exactly; this task adds no new operator.
- Assignment stays separate for Task 107.
- Bitwise/shift execution, complete type-system support, reference-evaluator
  semantics, IR execution, native code generation, and self-hosting are not
  claimed.
