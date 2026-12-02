<!-- SPDX-License-Identifier: Apache-2.0 -->

# ADR 0031: Global Task 88 whitespace and newline scanning

Status: verified

Authority: Global Task 88 at `Arc.md:8052`:

> Implement whitespace and newline scanning while preserving source positions.

## Decision

Make whitespace scanning an explicit lexer boundary in
`compiler/stage0/arc0/lexer.py`. The scanner ignores only space, horizontal
tab, and canonical LF, and routes every consumed character through the cursor
advance operation so subsequent token spans and the zero-width EOF span retain
their one-based line/column positions. A contiguous run is consumed as one
scan operation, but position accounting remains character-accurate.

Keep newline normalization at the canonical source-loader boundary. Legal
CRLF input is normalized to LF and bare CR is rejected by the frozen Task 32
source policy before the lexer sees it. This avoids duplicating or weakening
the authoritative source policy.

## Evidence

- `compiler/stage0/arc0/lexer.py`
- `compiler/stage0/arc0/source.py`
- `tests/test_task_88_whitespace_newlines.py`
- `docs/task-088-whitespace-newlines.md`
- `spec/source-policy.md`
- `spec/comment-policy.md`

The initial test-first run was red because the Task 88 authority records were
absent. The focused public-seam suite passes 4/4; the compatibility slice
passes 30/30; the complete suite passes 425 tests; and the implementation
revision has passed the public clean-clone gate. This decision does not claim
native compilation, permanent Python, reference-evaluator/compiler
equivalence, or Arc self-hosting. The verified-state commit is
`0a14dfe059cab5483b20f29bf19901a0b37bb2b7`; its public clone passed 129/129
checks with a clean clone/tree, 425 tests in 56.613 seconds with two expected
skips, a 770-record audit, and documentation links
`checked=183 local_links=53 errors=0`. Task 89 has not started.
