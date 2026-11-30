# Global Task 51 — block syntax

Status: `verified` after the focused, regression, complete-suite, audit,
project-board, toolchain, documentation-link, and clean-tree gates recorded
below.

## Exact authoritative definition

Arc.md defines Task 51 as:

> Freeze block syntax using `{` and `}`, including nested blocks.

This record preserves the exact definition. The implementation covers the
Stage 0 subset and does not redefine the authoritative Arc syntax. The
reference evaluator remains separate from compiler/native compilation; this
record is not native compilation and does not describe interpretation as
native compilation.

## Frozen block contract

- A block is delimited by a required opening `{` and matching closing `}`.
- Function bodies and structured control-flow bodies use the same `Block`
  production.
- A standalone nested block is a statement and is written `{ ... };`, using
  the completed-block semicolon frozen by Task 34.
- Blocks may contain nested blocks recursively.
- Nested blocks create lexical child scopes. Inner bindings do not leak after
  the block; assignments can still update an enclosing mutable binding.
- `ARC221` diagnoses a missing opening brace, `ARC222` diagnoses a missing
  closing brace, and `ARC261` diagnoses a missing semicolon after a standalone
  nested block.

The normative grammar is recorded in `spec/block-policy.md` and synchronized
with `spec/Arc.ebnf`.

## Evidence matrix

| Requirement | Evidence | Verification |
| --- | --- | --- |
| `{` starts and `}` closes blocks | `parser.py`, `Block` AST, `spec/Arc.ebnf` | `test_unbalanced_braces_report_stable_block_diagnostics` |
| Nested blocks are accepted recursively | `parser.py`, `semantics.py`, `evaluator.py` | `test_nested_blocks_execute_and_inner_bindings_do_not_leak` |
| Nested scope does not leak | child `Scope` and `Environment` handling | same focused test's `ARC324` negative case |
| Formatting preserves nested braces | `formatter.py` | `test_nested_blocks_round_trip_through_formatter_and_verified_ir` |
| Compiler-side lowering remains valid | existing `Block` lowering and typed IR verifier | same focused test plus `tests/test_ir.py` |
| Semicolon and stable parser diagnostics | `ARC261`, `ARC221`, `ARC222` | the two parser-negative focused tests |
| Stage boundary | Python Stage 0/reference evaluator only; no native claim | record/spec wording and Stage 0/toolchain gates |

## Implementation and verification boundary

The parser, semantic checker, reference evaluator, formatter, and typed IR
lowerer now agree on the standalone nested-block AST shape. The Python
implementation remains a temporary Stage 0 bootstrap. The evaluator is a
reference evaluator and is not described as native compilation; native code
generation and eventual Arc self-hosting remain later roadmap work.

## Verification record

- Focused Task 51 suite: 5 tests, all passed.
- Task 51 plus compiler/IR regression slice: 27 tests, all passed.
- Complete repository suite: 253 tests passed, 2 expected skips, in 150.080
  seconds.
- `tests.test_roadmap_audit`: 4 tests passed in 75.294 seconds.
- Unmodified `python scripts/generate_task_audit.py`: passed its clean-clone
  contributor gate and emitted all 770 individual records with Task 51
  `verified` and Task 52 `implemented_not_verified`.
- `python scripts/generate_project_board.py`: emitted 64 phases and 860 task
  cards.
- Documentation links: `checked=125 local_links=53 errors=0`.
- `python scripts/build_stage0.py --check`: `native_output=false`.
- `python scripts/validate_toolchain_lock.py`: `lock_valid=true`, native
  status `blocked` because the verified x86-64 Linux/ELF assembler-linker path
  is unavailable on this Windows host.
- `git diff --check`: passed; the committed tree was clean after generation.

Implementation commit: `80cd2445156ca68cd60ad29072d70303931eeb80`
(`feat: verify task 51 block syntax`). Synchronized evidence commit:
`4ba4ffa8a37494389342af7ab85cd8539faafe9f`
(`docs: record task 51 verification evidence`).
