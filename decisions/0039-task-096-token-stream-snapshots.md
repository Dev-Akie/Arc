<!-- SPDX-License-Identifier: Apache-2.0 -->

# ADR 0039: Global Task 96 token-stream snapshots

Status: implemented_not_verified

Decision status: Accepted; Global Task 96 is implemented but not yet verified.

Authority: Global Task 96 at `Arc.md:8060`:

> Implement token-stream snapshots for golden tests.

## Decision

Use a repository-owned `arc-token-stream-v1` canonical JSON serializer for
lexer golden tests. The snapshot includes stable source identity, exact token
lexemes and decoded metadata, character and UTF-8 byte spans, and line/column
coordinates. Keys are sorted, indentation and Unicode handling are fixed, and
the output ends with one newline so snapshot diffs are deterministic. Token
spans must belong to the supplied source, and unsupported token values must
fail explicitly instead of being stringified.

Keep the two checked-in `.Arc` fixture/snapshot pairs under
`tests/golden/token_streams/`; the focused test discovers every pair so a new
fixture cannot silently omit its golden file. This is a lexer test artifact,
not a parser/IR snapshot and not native compilation. Python remains temporary
Stage 0, and the reference evaluator remains separate from compiler/native
compilation.

## Evidence

- `compiler/stage0/arc0/snapshots.py`
- `compiler/stage0/arc0/__init__.py`
- `tests/golden/token_streams/basic.Arc`
- `tests/golden/token_streams/basic.json`
- `tests/golden/token_streams/unicode.Arc`
- `tests/golden/token_streams/unicode.json`
- `tests/test_task_96_token_snapshots.py`
- `docs/task-096-token-stream-snapshots.md`

The test-first red run failed because the snapshot module, record, and golden
files were absent. The focused implementation-stage suite now passes 3/3,
the source-mapping/lexical compatibility slice passes 82/82, the snapshot and
board checks pass 8/8, the complete contributor-gated suite passes 465 tests
in 121.662 seconds with one environment-owned skip, the roadmap audit passes
4/4 in 44.102 seconds, and documentation links pass
`checked=199 local_links=53 errors=0`. Commit/push and independent public
remote-clone reproduction remain pending; the decision therefore remains
`implemented_not_verified`.
