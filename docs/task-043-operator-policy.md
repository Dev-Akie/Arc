# Global Task 43 — Arc 0.1 operator policy

> **Authoritative definition:** “Freeze arithmetic, comparison, equality,
> logical, bitwise, shift, assignment, and compound-assignment operators
> supported in 0.1.” (`Arc.md:7983`)

Verbatim Task 43 sentence: **Freeze arithmetic, comparison, equality, logical, bitwise, shift, assignment, and compound-assignment operators supported in 0.1.**

## Decision

Task 43 freezes the Arc 0.1 operator vocabulary in
`spec/operator-policy.md` and the source-level inventory in
`compiler/stage0/arc0/operator_policy.py`.

The selected set is:

- arithmetic: `+`, `-`, `*`, `/`, `%`, with unary `+` and `-`;
- comparison: `<`, `<=`, `>`, `>=`;
- equality: `==`, `!=`;
- logical: `&&`, `||`, aliases `and`/`or`, and unary `!`;
- bitwise: `&`, `|`, `^`, `~`;
- shift: `<<`, `>>`;
- assignment: `=`;
- compound assignment: `+=`, `-=`, `*=`, `/=`, `%=`.

`**`, `not`, `??`, `?.`, conditional `? :`, ranges, pipelines, references,
pointers, `++`, `--`, and bitwise compound assignments are not selected for
the Arc 0.1 contract. The five arithmetic compound forms are the only
compound-assignment forms selected.

## Implementation boundary

The existing Stage 0 compiler/evaluator currently implements arithmetic,
comparison/equality, logical, assignment, and the five arithmetic compound
forms. Bitwise and shift operators are selected for Arc 0.1 but are not yet
implemented by Stage 0; negative tests prove that they are rejected rather
than silently claimed as working. This is a policy milestone, not an
implementation claim for the later operator implementation tasks.

Bitwise and shift forms are selected for Arc 0.1; their Stage 0 implementation
is intentionally pending.

`**` is not selected for Arc 0.1.

The parser now imports the Stage 0 assignment and unary inventories from the
policy module. This is a source-level drift guard and does not change existing
parse behavior. The evaluator remains a separate semantic oracle, and the
target-independent IR/lowering path remains compiler-owned and non-native.

## Evidence matrix

| Requirement | Evidence | Boundary |
| --- | --- | --- |
| Arithmetic | `ARC_01_ARITHMETIC_OPERATORS`, checker/evaluator/lowering behavior, and the public reference-path test | Checked signed-64-bit/floating behavior remains governed by later numeric tasks |
| Comparison/equality | Separate source sets plus checker/evaluator tests | No native code generation claim |
| Logical | Canonical/alias sets, `!` unary set, and short-circuit evaluator behavior | Full sequencing remains Task 45/46 scope |
| Bitwise/shift | Frozen selected sets with an explicit Stage 0-not-yet-implemented status | Later implementation must add typing, runtime, lowering, and conformance evidence |
| Assignment/compound assignment | Central policy set, parser import, checker/evaluator behavior, and passing execution test | Lvalue/definite-initialization details remain later policy tasks |
| Exclusions | Explicit `**`, `not`, null/range/pipeline/reference/pointer and increment/decrement decisions | No accidental Arc 1.x syntax expansion |

## Test-first verification

`tests/test_task_43_operator_policy.py` was added before this source policy
module and these records. The initial red run failed during test import because
`operator_policy.py` and the policy records were absent. The green run must
demonstrate all four public-policy, source-inventory, evaluator, and negative
boundary tests before Task 43 can be marked verified.

This record does not claim native compilation, evaluator/native equivalence,
permanent Python, or self-hosting. Python remains the temporary Stage 0
bootstrap, and the reference evaluator remains separate from compiler/native
code generation.

This policy freeze is not native compilation.

