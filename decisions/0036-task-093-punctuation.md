<!-- SPDX-License-Identifier: Apache-2.0 -->

# ADR 0036: Global Task 93 punctuation and grouping

Status: implemented_not_verified

Decision status: Accepted; Global Task 93 is implemented but not yet verified.

Authority: Global Task 93 at `Arc.md:8057`:

> Implement all punctuation and grouping symbols.

## Decision

Use the frozen Arc 0.1 punctuation inventory at the existing public
`Lexer.tokenize()` seam: `(`, `)`, `{`, `}`, `[`, `]`, `;`, `,`, `.`, `:`, and
`?`. Emit each exact spelling as both token kind and lexeme while preserving
the existing source-span metadata. Keep literal/comment scanning ahead of
punctuation, and keep member-access `.` distinct from a numeric `.5` start.

This decision reuses the existing Stage 0 lexer and Task 87 token inventory;
it does not expand the grammar or claim later operator/parser/native work.
Python remains temporary Stage 0, the reference evaluator remains separate
from compiler/native compilation, and native compilation/self-hosting are not
claimed.

## Evidence

- `compiler/stage0/arc0/lexer.py`
- `compiler/stage0/arc0/tokens.py`
- `spec/Arc.ebnf`
- `spec/lexical-rules.md`
- `docs/task-087-token-enum.md`
- `docs/task-093-punctuation.md`
- `tests/test_task_87_token_enum.py`
- `tests/test_task_93_punctuation.py`

The first Task 93-focused run was red because the individual authority record
was absent; after adding the record and correcting the independent raw-string
seam expectation, the focused suite passes 5/5. Full repository, synchronized
status, commit/push, and public remote-parity verification remain pending.

The compatibility slice passes 38/38 in `0.347s`; the complete
contributor-gated suite passes 452 tests in `113.611s` with one
environment-owned skip; generated audit/board, roadmap audit, toolchain lock,
documentation links, compileall, and `git diff --check` also pass.
Documentation links report `checked=193 local_links=53 errors=0`, and the
toolchain remains honestly native-blocked on the current Windows host. The
synchronized status commit, public push, and independent public remote-parity
verification remain pending, so this ADR remains `implemented_not_verified`.
