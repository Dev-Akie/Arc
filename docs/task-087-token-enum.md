<!-- SPDX-License-Identifier: Apache-2.0 -->

# Global Task 87 — complete token enum

Status: verified

## Exact authoritative definition

`Arc.md:8051` defines Global Task 87 as:

> Define the complete token enum from `Arc.ebnf`.

The exact requirement is to define the complete token enum from the
authoritative Arc 0.1 grammar.

## Public contract

`compiler/stage0/arc0/tokens.py` now defines `TokenKind`, a
string-compatible Python enum with two complementary layers:

1. Stable emitted categories preserved from the existing Stage 0 token model:
   `EOF`, `IDENT`, `KEYWORD`, `INT`, `FLOAT`, `STRING`, `CHAR`,
   `DOC_COMMENT`, and `INVALID_NUMBER`.
2. Named exact spellings for every token-producing terminal in
   `spec/Arc.ebnf`: grammar keywords and type names, assignment/logical/
   comparison/bitwise/shift/unary operators, and punctuation.

`TokenKind.from_spelling()` resolves an exact grammar spelling. The enum also
exposes separate keyword, type-name, operator, and punctuation inventories.
`Token` normalizes known legacy string kinds to `TokenKind` while retaining
string equality and stable CLI serialization. This preserves parser,
formatter, evaluator, and diagnostic behavior while replacing the unconstrained
kind type with a checked vocabulary.

The enum intentionally does not make delimiters inside string or character
literals separate stream tokens. Those characters remain literal payload under
the lexical rules; `{{` and `}}` are interpolation escapes inside strings,
not standalone grammar tokens.

## Test-first evidence

The first Task 87 run was red because `TokenKind` was not defined and the
Task 87 record/ADR did not yet exist. After the enum implementation and the
authority records were added, `tests/test_task_87_token_enum.py` verifies:

- the exact roadmap definition and both authority records;
- every token-producing terminal transcribed from `spec/Arc.ebnf`;
- the complete reserved/contextual keyword inventory and case sensitivity;
- the complete operator/punctuation inventory, including shift spellings
  reserved by the grammar for later lexer work; and
- enum-valued lexer output with compatibility against existing string
  comparisons.

This task defines the token vocabulary only. It does not claim that every
token spelling is already scanned by the temporary Python Stage 0 lexer, that the
separate reference evaluator is a compiler, that this is not native compilation,
that native output exists, that Python is
permanent, or that Arc is self-hosting. Python remains temporary Stage 0 and
the reference evaluator remains separate from compiler/native compilation.

## Verification status

The focused Task 87 test passes 5/5; the existing lexer/parser/CLI
compatibility slice passes 63/63; the complete local suite passes 421 tests in
464.630 seconds with `OK`; the generated audit emits 770 records;
documentation links pass `checked=181 local_links=53 errors=0`; the Stage 0
manifest reports `status=bootstrap_compiler` and `native_output=false`;
toolchain validation reports `lock_valid=true` with native status
`blocked`; compileall and `git diff --check` pass. Implementation commit
`14a9499a339a83ba5c57ae9ba4b72d1a36006f4e`, contributor-gate commit
`e9b7749359ccb7e676fd51b121e352ee30f61353`, gate-marker correction
`5dd27a94f941bd893867fa3dfdec22a422e661b1`, and verified-state commit
`242e426704dcaa842f6eb4986e1912f29b8219ee` were pushed to `main`.
Project-board synchronization commit
`5946cab9653385d9afd30044fb93bcecb169a168` synchronized the project board.
The final public reproduction used evidence-sync revision
`98a3e760f3445adbb9766bac9311362121963fd4`. A fresh public remote clone at
that revision passed
`all_checks_passed=true`, `clone_mode=remote_git_clone`, clean clone/tree, and
128/128 checks including the dedicated Task 87 contract. Its complete suite
passed 421 tests in 57.794 seconds with two expected skips; its generated
audit emitted 770 records; and documentation links passed
`checked=181 local_links=53 errors=0`.
The subsequent documentation-only evidence synchronization was committed as
`469884a63e59c3969a1b726afbff864506aab762`.

Task 87 is verified for the complete Arc 0.1 token-vocabulary boundary only.
It does not claim that every later lexical feature is already scanned, native
output exists, Python is permanent, the reference evaluator is a compiler, or
Arc is self-hosting.
