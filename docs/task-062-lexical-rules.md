# Global Task 62 — Arc 0.1 lexical rules

Status: `verified`

## Exact authoritative definition

Arc.md defines Task 62 at `Arc.md:8008` as:

> Write `spec/lexical-rules.md` with token definitions and examples.

## Decision and scope

`spec/lexical-rules.md` is the normative lexical extract for Arc 0.1. It
defines the one-source-buffer scanning boundary after Task 32 source loading,
including whitespace, comments, documentation comments, identifiers, reserved
and contextual keywords, operators, punctuation, numeric metadata, normal and
raw strings, character scalars, token kinds, source spans, recovery order,
valid examples, invalid examples, and stable lexer diagnostics.

The record deliberately delegates specialized decisions to the existing
authoritative policies: `spec/source-policy.md`, `spec/comment-policy.md`,
`spec/identifier-policy.md`, and `spec/numeric-literal-policy.md`. It does
not redefine the grammar in `spec/Arc.ebnf`, perform semantic typing, or turn
the temporary Python Stage 0 lexer or the separate reference evaluator into
native compilation.

## Evidence matrix

| Requirement | Evidence |
| --- | --- |
| Exact definition | `spec/lexical-rules.md` and the exact-definition assertion in `tests/test_task_62_lexical_rules.py` |
| Token definitions | Token model fields, token-kind table, operator/punctuation inventory, and keyword inventories in `spec/lexical-rules.md` |
| Lexical examples | Valid token streams, numeric/string/character examples, longest-match examples, and invalid-form table in `spec/lexical-rules.md` |
| Existing implementation alignment | `compiler/stage0/arc0/lexer.py`, `tokens.py`, and the Task 33/35/37 policy suites |
| Focused verification | `tests/test_task_62_lexical_rules.py` plus `tests.test_task_33_lexical_policy`, `tests.test_task_35_identifier_policy`, and `tests.test_task_37_numeric_policy` |

## Honest implementation boundary

The artifact is verified against the existing temporary Python Stage 0 lexer
and source-buffer span model. The lexer recognizes policy-selected bitwise
and shift spellings, while their Stage 0 type checking, evaluation, and
lowering remain later implementation work. Native code generation, permanent
Python removal, evaluator/native equivalence, byte-perfect native span
refinement, and Arc compiler self-hosting remain later roadmap work.

## Verification record

The focused Task 62 lexical suite passes 4/4; the Task 62 plus Task 33/35/37
integration slice passes 27/27 in 0.033 seconds; the complete suite passes
311 tests with `OK` in 194.603 seconds; and the standalone roadmap audit
passes 4/4 in 92.310 seconds. Audit generation emits 770 records;
documentation links report `checked=139 local_links=53 errors=0`; Stage 0
reports `native_output=false`; toolchain validation reports `lock_valid=true`
with native status `blocked`; the project board emits 64 phases and 860 tasks;
and `git diff --check` passes. The independent clean-clone gate against
implementation revision `3e12a16` passes all 26 checks with
`clean_git_clone=true`, `all_checks_passed=true`, and
`clean_tree_after_checks=true`; its nested suite passes 311 tests with 2
expected skips in 23.446 seconds and audit generation emits 770 records.
