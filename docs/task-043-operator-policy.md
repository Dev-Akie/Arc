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

The existing Stage 0 compiler/evaluator implements arithmetic,
comparison/equality, logical, assignment, and the five arithmetic compound
forms. Task 105 added parser AST support for unary `~`; Task 106 added parser
AST support for binary `&`, `|`, `^`, `<<`, and `>>`. The Stage 0 type checker
rejects these unsupported operations with ARC336, and the evaluator/lowering
do not execute them. Negative tests verify that syntax coverage is not
misreported as executable support. This is a policy milestone and parser
coverage record, not an implementation claim for later operator execution.

Bitwise and shift forms are selected for Arc 0.1; their Stage 0 execution
semantics are intentionally pending.

`**` is not selected for Arc 0.1.

The parser imports the Stage 0 assignment inventory and the complete Arc 0.1
unary and binary syntax inventories. Unary `~` and the selected bitwise/shift
binary forms construct AST nodes for parser coverage; the executable Stage 0
operator subsets intentionally exclude them. The evaluator remains a separate
semantic oracle, and the target-independent IR/lowering path remains
compiler-owned and non-native.

## Evidence matrix

| Requirement | Evidence | Boundary |
| --- | --- | --- |
| Arithmetic | `ARC_01_ARITHMETIC_OPERATORS`, checker/evaluator/lowering behavior, and the public reference-path test | Checked signed-64-bit/floating behavior remains governed by later numeric tasks |
| Comparison/equality | Separate source sets plus checker/evaluator tests | No native code generation claim |
| Logical | Canonical/alias sets, `!` unary set, and short-circuit evaluator behavior | Full sequencing remains Task 45/46 scope |
| Bitwise/shift | Frozen selected sets; unary `~` and binary `&`, `|`, `^`, `<<`, `>>` parse into AST under Tasks 105/106 but fail Stage 0 type checking | Later implementation must add typing, runtime, lowering, and conformance evidence |
| Assignment/compound assignment | Central policy set, parser import, checker/evaluator behavior, and passing execution test | Lvalue/definite-initialization details remain later policy tasks |
| Exclusions | Explicit `**`, `not`, null/range/pipeline/reference/pointer and increment/decrement decisions | No accidental Arc 1.x syntax expansion |

## Test-first verification

`tests/test_task_43_operator_policy.py` was added before this source policy
module and these records. The initial red run failed during test import because
`operator_policy.py` and the policy records were absent. The final green
verification demonstrates all four public-policy, source-inventory, evaluator,
and negative-boundary tests:

- `python -m unittest tests.test_task_43_operator_policy -q`: 4 tests, `OK`.
- `python -m unittest tests.test_task_43_operator_policy tests.test_compiler tests.test_ir -q`: 26 tests, `OK`.
- `python -m unittest discover -s tests -q`: 221 tests, `OK`, with 2 expected skips.
- `python scripts/generate_task_audit.py`: exit 0; 770 individual records
  emitted, with Task 43 `verified` and Task 44 still `partially_implemented`.
- `python -m unittest tests.test_roadmap_audit -q`: 4 tests, `OK`, including
  the clean-clone contributor reproduction gate.
- `python scripts/generate_project_board.py`: 64 phases and 860 task cards.
- `python scripts/check_documentation_links.py`: `checked=117`
  `local_links=53` `errors=0`.
- `python scripts/build_stage0.py --check`: `bootstrap_compiler`,
  `native_output=false`.
- `python scripts/validate_toolchain_lock.py`: lock valid; native assembler /
  linker status remains `blocked` on the Windows host.
- `git diff --check`: passed with no whitespace errors.

The implementation/evidence history is preserved in commits `caa3cca`,
`8c69317`, and `fe87e96`. GitHub Actions run `46389271812` independently
completed with `success` for the exact pushed implementation SHA
`fe87e960903ceac3afee618fe25e4028fec87403`. A subsequent documentation-only
evidence commit records this hosted result without changing compiler behavior.

This record does not claim native compilation, evaluator/native equivalence,
permanent Python, or self-hosting. Python remains the temporary Stage 0
bootstrap, and the reference evaluator remains separate from compiler/native
code generation.

This policy freeze is not native compilation.

