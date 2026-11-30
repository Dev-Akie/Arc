# Global Task 51 — block syntax

Status: `verification_in_progress` until the focused, regression, complete
suite, audit, project-board, toolchain, documentation-link, and clean-tree
gates are recorded.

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

Verification is pending until the actual focused test output, complete suite,
generated audits, toolchain checks, documentation-link check, `git diff
--check`, and recorded Git commit are complete.
