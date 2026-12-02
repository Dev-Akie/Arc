<!-- SPDX-License-Identifier: Apache-2.0 -->

# ADR 0038: Global Task 95 token spans and source mapping

Status: implemented_not_verified

Decision status: Accepted; Global Task 95 is implemented but not yet verified.

Authority: Global Task 95 at `Arc.md:8059`:

> Implement token spans and a lossless or sufficiently precise source mapping for every token.

## Decision

Use the existing immutable `SourceFile` character/UTF-8 mapping and
`SourceSpan` representation for every token emitted by the public
`Lexer.tokenize()` seam. A token span must slice the exact original lexeme,
round-trip to the same UTF-8 byte sequence, retain source identity and
line/column coordinates, and represent EOF as a zero-width boundary.

Correct the generic span constructor so zero-width spans do not invent an
extra end column. Keep exclusive end coordinates for non-empty spans and keep
the reference evaluator separate from compiler/native compilation. Python
remains temporary Stage 0; native compilation and self-hosting are not claimed.

## Evidence

- `compiler/stage0/arc0/source.py`
- `compiler/stage0/arc0/tokens.py`
- `compiler/stage0/arc0/lexer.py`
- `docs/task-080-source-mapping.md`
- `docs/task-095-token-spans.md`
- `tests/test_task_80_source_mapping.py`
- `tests/test_task_95_token_spans.py`

The test-first red run found the absent record and the zero-width EOF mapping
defect. The focused green run follows the minimal source-span fix and verifies
all five public Task 95 cases. The source-mapping compatibility slice passes
48/48 in 1.862 seconds, the contributor-gated repository suite passes 462
tests in 115.995 seconds with one expected skip, the generated audit and
project-board gates pass, documentation links report
`checked=197 local_links=53 errors=0`, toolchain validation is valid with
native status `blocked`, and compileall plus `git diff --check` pass. A first
full-suite run caught only a generated-audit wording assertion; the wording
was corrected and the complete suite was rerun successfully.

Synchronized status, commit/push, and public remote-clone verification remain
pending.
