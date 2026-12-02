<!-- SPDX-License-Identifier: Apache-2.0 -->

# ADR 0039: Global Task 96 token-stream snapshots

Status: verified

Decision status: Accepted and verified; Global Task 96's implementation and
independent public-clone evidence pass.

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
`checked=199 local_links=53 errors=0`. Implementation/evidence commit
`e4eb397f80e85ca432ed44784131a4f7207dcba8` is pushed to `Dev-Akie/Arc`; the
verified-state commit `a0d4a953822d8d5bba24d04222dc806def436441` independently
reproduces with `all_checks_passed=true`, 137/137 checks, a clean clone/tree,
465 remote tests in 63.017 seconds with two expected skips, and Task 96
focused 3/3. The decision is therefore `verified` for the snapshot boundary
only. Final documentation evidence commit
`b1d592a0cce9112989752c70ccfd86e6b293c880` is pushed and independently
reproduced; Task 97 is now the next globally eligible task.
