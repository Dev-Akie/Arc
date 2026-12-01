# Global Task 64 — operator precedence and expression sequencing

Status: `verified`

## Exact authoritative definition

Arc.md defines Task 64 as:

> Write `spec/evaluation-order.md` with operator precedence and expression
> sequencing.

The exact source is `Arc.md:8010`. The normative artifact is
`spec/evaluation-order.md`.

Verbatim Task 64 sentence: **Write `spec/evaluation-order.md` with operator precedence and expression sequencing.**

## Completed contract

The specification now contains one Arc 0.1 contract for both required
dimensions:

- a complete precedence and associativity table for postfix, prefix,
  arithmetic, comparison, equality, bitwise, shift, logical, assignment, and
  compound-assignment forms;
- an explicit exclusion of `**` because its precedence and associativity are
  not defined;
- a distinction between precedence (tree grouping) and sequencing (observable
  evaluation order);
- left-to-right rules for unary operands, non-short-circuit binary operands,
  array elements, calls and arguments, indexing, member access, conversions,
  and declaration initializers;
- short-circuit rules for `&&`/`and` and `||`/`or`, including the fact that a
  skipped operand has no side effect or runtime failure;
- statement-boundary and control-flow sequencing relationships delegated to
  the Task 49 and Task 52–55 contracts;
- worked source, output, and exit-value evidence that exercises precedence,
  operands, arguments, arrays, indexing, and short-circuiting.

## Source and implementation alignment

The normative source policy is `compiler/stage0/arc0/operator_policy.py`.
The Stage 0 parser consumes its implemented binary precedence map, the
separate reference evaluator evaluates the supported subset in source order,
and typed IR lowering emits the corresponding values in that order. The
focused test verifies both observable paths without describing either Python
interpretation or the test-only IR machine as native compilation.

This is not native compilation: Python remains only the temporary Stage 0
bootstrap, and the reference evaluator remains separate from compiler/native
compilation.

## Evidence matrix

| Requirement | Evidence | Boundary |
| --- | --- | --- |
| Exact Task 64 definition | This record and the Task 64 section of `spec/evaluation-order.md` reproduce `Arc.md:8010`. | The definition is unchanged. |
| Operator precedence | Task 44's complete table is part of `spec/evaluation-order.md`; `operator_policy.py` and parser `PRECEDENCE` are checked for alignment. | The table includes selected bitwise/shift policy rows whose Stage 0 execution is later work. |
| Associativity and `**` rule | Left/right associativity, postfix/prefix behavior, and the explicit `**` exclusion are specified and tested. | No power-operator semantics are inferred. |
| Expression sequencing | The normative list covers operands, short-circuiting, arrays, calls/arguments, indexing, members, conversions, declarations, and control-flow boundaries. | Full Arc 0.1 corpus and later native backend remain later tasks. |
| Behavioral evidence | `tests/test_task_64_evaluation_order.py` compares the reference evaluator output/exit status with equivalent typed IR execution. | The IR path is a test-only semantic comparison, not native execution. |
| Architecture boundary | The record states Python is temporary Stage 0, the evaluator is separate, and native/self-hosted compilation is incomplete. | Native code generation and Arc self-hosting remain future work. |

## Test-first verification

`tests/test_task_64_evaluation_order.py` was added before this completed Task
64 record. Its initial red run failed because the dedicated record did not
exist and because the first IR call-order expectation exposed the full array
and index call sequence. The corrected focused suite verifies the exact
definition, source-policy alignment, the negative `**` boundary, observable
reference-evaluator sequencing, and equivalent typed IR output/order.

## Verification record

- Focused Task 64 suite: 4 tests passed.
- Task 64 plus Task 44/45 precedence/evaluation-order/compiler/IR regression
  slice: 34 tests passed in 1.180 seconds.
- Complete repository suite: 319 tests passed with `OK` and 2 expected skips
  in 215.996 seconds.
- Standalone roadmap audit: 4 tests passed with `OK` in 99.408 seconds.
- Audit generation: 770 individual task records emitted; Task 64 is
  `verified` and Tasks 65–66 remain `implemented_not_verified`.
- Documentation links: `checked=141 local_links=53 errors=0`.
- Stage 0 check: `bootstrap_compiler`, `native_output=false`.
- Toolchain validation: `lock_valid=true`; native status `blocked` because the
  current Windows host has no verified x86-64 Linux/ELF assembler-linker path.
- Project board generation: 64 phases and 860 task cards.
- `git diff --check`: passed.

The implementation, generated-audit, and synchronized-record commits are
recorded in the project tracker and Obsidian project note. A final clean-clone
reproduction against the synchronized evidence commit is required before the
handoff is complete and is recorded below.

Independent clean-clone reproduction against synchronized revision
`d591a524dfabbc139dea778bf52780241486c0c5` passed all 26 checks with
`clean_git_clone=true`, `all_checks_passed=true`, and
`clean_tree_after_checks=true`. Its nested complete suite passed 319 tests with
2 expected skips in 24.827 seconds. The clone independently reported
documentation links `checked=141 local_links=53 errors=0`, generated 770 audit
records, `native_output=false`, and native toolchain status `blocked`.

## Honest limits

This specification does not claim that selected bitwise/shift operators,
fixed-width native arithmetic, native code generation, permanent Python
removal, evaluator/native equivalence, an Arc-written compiler, or
self-hosting already exists. Task 64 is verified only for the specified
contract and the supported Stage 0/reference-evaluator/typed-IR subset.
