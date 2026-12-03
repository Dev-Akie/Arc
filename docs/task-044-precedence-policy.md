# Global Task 44 — complete operator precedence and associativity

> **Authoritative definition:** “Publish a complete operator-precedence and
> associativity table. Include `**` only if its exact precedence and
> associativity are defined.” (`Arc.md:7984`)

Verbatim Task 44 sentence: **Publish a complete operator-precedence and associativity table. Include `**` only if its exact precedence and associativity are defined.**

## Decision

Task 44 publishes the complete Arc 0.1 selected-operator table in
`spec/evaluation-order.md`. The source-level precedence and associativity
inventory is centralized in
`compiler/stage0/arc0/operator_policy.py`. Task 106 now derives the complete
Arc 0.1 binary syntax levels from that inventory; executable Stage 0 behavior
remains a smaller subset.

The chosen order, highest to lowest, is:

1. postfix calls, indexing, member access, and explicit conversion;
2. prefix `!`, `~`, unary `+`, and unary `-`;
3. multiplicative `*`, `/`, `%`;
4. additive `+`, `-`;
5. shifts `<<`, `>>`;
6. ordering `<`, `<=`, `>`, `>=`;
7. equality `==`, `!=`;
8. bitwise AND `&`;
9. bitwise XOR `^`;
10. bitwise OR `|`;
11. logical AND `&&`, `and`;
12. logical OR `||`, `or`;
13. assignment and arithmetic compound assignment, right-associative.

For avoidance of ambiguity, the complete selected operator inventory covered by
the table is: `+`, `-`, `*`, `/`, `%`, `<`, `<=`, `>`, `>=`, `==`, `!=`,
`&&`, `||`, `and`, `or`, `!`, `&`, `|`, `^`, `~`, `<<`, `>>`, `=`, `+=`,
`-=`, `*=`, `/=`, and `%=`. The table's prefix rows cover unary `!`, `~`,
unary `+`, and unary `-`; its binary rows cover the corresponding binary
forms.

All binary rows are left-associative except assignment and compound assignment,
which are right-associative. Prefix operators nest right-to-left. ** is excluded
because Task 44 does not define its exact precedence or associativity; no
partial power syntax is claimed.

## Implementation boundary

The parser uses the centralized table for all selected Arc 0.1 binary syntax,
while the checker/evaluator/lowering support only their implemented subset.
This preserves existing relative grouping while preventing the parser's
numeric levels from drifting away from the normative table. The source table
also contains the selected bitwise/shift rows from Task 43 even
though Stage 0 does not yet implement those operators. Assignment remains a
separate parser path so lvalue validation and right associativity are explicit.

The reference evaluator remains separate from compiler/native compilation.
This task is not native compilation and does not claim native output, permanent
Python, evaluator/native equivalence, or self-hosting.

## Evidence matrix

| Requirement | Evidence | Limitation |
| --- | --- | --- |
| Complete selected table | `spec/evaluation-order.md` lists all Task 43 forms, precedence, and associativity | It is the Arc 0.1 table, not the larger Arc 1.x inventory |
| Source alignment | `ARC_01_OPERATOR_PRECEDENCE`, `ARC_01_OPERATOR_ASSOCIATIVITY`, and parser syntax precedence derive from `operator_policy.py` | Bitwise/shift execution remains later work |
| Left grouping | Public reference-path test covers multiplicative/additive/logical grouping | Full precedence-pair corpus remains later Task 69 work |
| Right grouping | Public reference-path test covers chained assignment | Definite-initialization/lvalue completeness remains later Task 49 work |
| `**` condition | `**` is absent from the selected table and negative compile test rejects it | No power semantics are inferred |

## Test-first verification

`tests/test_task_44_precedence_policy.py` was written before the Task 44
records and before the source precedence map existed. The initial red run
reported the missing record and missing `ARC_01_OPERATOR_PRECEDENCE`. The
final focused run passes all 4 policy, source-alignment, public grouping, and
excluded-power tests. The focused Task 44/compiler/IR slice passes 26 tests;
the complete repository suite passes 225 tests with 2 expected skips.

Implementation commit: `5d17630725e72310f30a980aa1266699870074fb`
(`feat: verify task 44 precedence policy`).

