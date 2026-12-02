<!-- SPDX-License-Identifier: Apache-2.0 -->

# ADR 0030: Global Task 87 complete token enum

Status: Accepted; Global Task 87 verified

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
Implementation commit `14a9499a339a83ba5c57ae9ba4b72d1a36006f4e`,
contributor-gate commit `e9b7749359ccb7e676fd51b121e352ee30f61353`,
gate-marker correction `5dd27a94f941bd893867fa3dfdec22a422e661b1`, and
verified-state commit `242e426704dcaa842f6eb4986e1912f29b8219ee` were
pushed to `main`. Project-board synchronization commit
`5946cab9653385d9afd30044fb93bcecb169a168` synchronized the project board.
The final public reproduction used evidence-sync revision
`98a3e760f3445adbb9766bac9311362121963fd4`. The fresh public remote clone at
that revision passed
128/128 checks with a clean clone/tree, 421 tests in 57.794 seconds with two
expected skips, a
770-record audit, and documentation links
`checked=181 local_links=53 errors=0`. Documentation-only evidence
synchronization was then committed as
`469884a63e59c3969a1b726afbff864506aab762`. Task 87 is verified only for the
token-vocabulary boundary; native output, permanent Python, evaluator/native
equivalence, and Arc self-hosting remain unclaimed.
