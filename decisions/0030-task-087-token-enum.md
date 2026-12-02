<!-- SPDX-License-Identifier: Apache-2.0 -->

# ADR 0030: Global Task 87 complete token enum

Status: Proposed; Global Task 87 implemented_not_verified

Authority: Global Task 87 at `Arc.md:8051`:

> Define the complete token enum from `Arc.ebnf`.

## Decision

Define `TokenKind` in `compiler/stage0/arc0/tokens.py` as the canonical
string-compatible token vocabulary for Arc 0.1. Keep the existing emitted
category values so the parser, formatter, evaluator, and CLI remain
behavior-compatible, while naming every exact token-producing spelling from
`spec/Arc.ebnf`. Provide explicit inventories and a spelling lookup for
keywords, type names, operators, and punctuation.

The enum is a vocabulary contract, not a claim that the current lexer already
implements every later lexical feature. String and character delimiters remain
literal payload, not separate stream tokens. Python remains the temporary
Stage 0 bootstrap; the reference evaluator remains a separate semantic oracle;
native compilation and Arc self-hosting are not claimed.

## Evidence

- `compiler/stage0/arc0/tokens.py`
- `tests/test_task_87_token_enum.py`
- `spec/Arc.ebnf`
- `spec/lexical-rules.md`
- `docs/task-087-token-enum.md`

The initial test-first run was red because the enum and authority artifacts
were absent. The focused enum contract passes 5/5; the existing lexer/parser/
CLI compatibility slice passes 63/63; and the complete local suite passes 421
tests in 464.630 seconds. The generated audit emits 770 records,
documentation links pass `checked=181 local_links=53 errors=0`, the Stage 0
manifest remains `native_output=false`, toolchain validation remains valid
with native status `blocked`, and compileall plus `git diff --check` pass.
Complete-suite, synchronized-commit, push, and public remote-parity evidence
are not yet complete, so the decision remains implemented_not_verified.
