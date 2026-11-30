# Global Task 52 — conditional control flow

Status: `verification_in_progress` until the focused, regression, complete-suite, audit,
project-board, toolchain, documentation-link, and clean-tree gates recorded
below.

## Exact authoritative definition

Arc.md defines Task 52 as:

> Freeze `if`, `else if`, `else`, nested conditionals, and the required semicolon after the complete conditional.

This record preserves the exact definition. The implementation covers the
Arc 0.1 Stage 0 subset and does not redefine the authoritative Arc syntax.
The reference evaluator remains separate from compiler/native compilation;
this record is not native compilation and does not describe interpretation as
native compilation.

## Frozen conditional contract

- `if` requires a parenthesized boolean condition and a Task 51 block.
- Zero or more `else if` branches follow in source order; each has its own
  parenthesized boolean condition and block.
- An optional final `else` has a block and no condition. It appears at most
  once and cannot be followed by another branch.
- Branches are tested left to right. Only the first matching branch executes;
  there is no implicit fall-through.
- Nested conditionals are statements in branch blocks. An inner conditional's
  required semicolon is consumed before the enclosing block resumes.
- The complete conditional, including its final `}`, requires exactly the
  terminating `;` (`ARC223` when it is missing).
- `ARC348` rejects non-boolean conditions; `ARC224`–`ARC226` preserve the
  malformed-branch and parenthesis diagnostics.

## Evidence matrix

| Requirement | Evidence | Verification |
| --- | --- | --- |
| `if`/`else if`/`else` branch order | `parser.py`, `evaluator.py`, `spec/control-flow-policy.md` | `test_if_else_if_else_and_nested_conditionals_choose_the_first_match` |
| Nested conditionals | recursive `IfStmt` blocks and lexical child scopes | `test_nested_conditional_bindings_follow_block_scope_rules` |
| Required complete-conditional semicolon | `parser.py` `ARC223`, `spec/Arc.ebnf` | `test_complete_conditional_requires_a_single_trailing_semicolon` |
| Boolean condition typing | `semantics.py` `require_bool`/`ARC348` | same focused test's non-boolean negative case |
| No dangling `else` after a completed statement | parser's complete-statement boundary | `test_else_cannot_follow_a_completed_conditional_as_a_new_statement` |
| Formatter and compiler-side branch shape | `formatter.py`, `lowering.py`, typed IR verifier | `test_conditional_formatting_and_lowering_preserve_verified_branch_shape` |
| Stage boundary | Python Stage 0/reference evaluator only; no native claim | record/spec wording and Stage 0/toolchain gates |

## Implementation and verification boundary

The existing parser, semantic checker, reference evaluator, formatter, and
typed-IR lowering path already implement the frozen conditional subset. This
task adds the normative policy record and dedicated executable evidence rather
than changing working conditional semantics. Python remains a temporary Stage
0 bootstrap; the evaluator remains separate from compiler/native compilation;
and native code generation and Arc self-hosting remain later roadmap work.

Verification is pending until the actual focused test output, complete suite,
generated audits, toolchain checks, documentation-link check, `git diff
--check`, and recorded Git commit are complete.
