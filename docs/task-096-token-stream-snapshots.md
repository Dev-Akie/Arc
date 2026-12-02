<!-- SPDX-License-Identifier: Apache-2.0 -->

# Global Task 96 — token-stream snapshots for golden tests

Status: verified

## Exact authoritative definition

`Arc.md:8060` defines Global Task 96 as:

> Implement token-stream snapshots for golden tests.

This record defines the deterministic snapshot artifact used by the temporary
Stage 0 lexer. It does not redefine Arc syntax, token inventory, source
mapping, parser behavior, native compilation, or the long-term self-hosting
objective.

## Decision and implementation

`compiler/stage0/arc0/snapshots.py` provides the public
`token_stream_snapshot(source, tokens)` function and the fixed
`arc-token-stream-v1` schema. A snapshot is canonical UTF-8 JSON with a final
newline, sorted keys, stable indentation, and no runtime timestamps. It
records:

- the source identity;
- each token's kind and exact source lexeme;
- decoded token value, interpolation mode, numeric base, and numeric suffix;
- character-index start/end boundaries;
- UTF-8 start/end byte boundaries; and
- one-based line/column start and exclusive end coordinates.

The function rejects a token whose span belongs to a different `SourceFile`,
and rejects a non-JSON-compatible token value rather than silently converting
it to a lossy string. `compiler/stage0/arc0/__init__.py` exports the snapshot
schema and function without changing the reference evaluator boundary.

## Golden corpus

The repository contains two checked-in fixture/snapshot pairs:

| Fixture | Coverage |
| --- | --- |
| `tests/golden/token_streams/basic.Arc` / `basic.json` | documentation comment, keyword, identifier, decimal/hex/suffixed integer values, strings, raw strings, character, operators, punctuation, and EOF |
| `tests/golden/token_streams/unicode.Arc` / `unicode.json` | Unicode source text, UTF-8 byte offsets, multiline positions, decoded/raw strings, characters, and EOF |

`tests/test_task_96_token_snapshots.py` discovers every `.Arc` fixture,
requires its matching `.json` snapshot, lexes it without diagnostics, compares
the canonical serialization byte-for-byte, reruns lexing to prove
determinism, and checks schema/span/metadata coverage.

## Test-first evidence

The initial focused run was intentionally red: the public snapshot module,
authority record, and golden files did not yet exist. The implementation then
added the canonical serializer, two fixtures, and two snapshots. The focused
snapshot suite now passes 3/3 and the source-mapping/lexical compatibility
slice passes 82/82. The complete contributor-gated repository suite passes
465 tests in 121.662 seconds with one environment-owned skip, and the roadmap
audit passes 4/4 in 44.102 seconds; the synchronized commit/push and
public-clone portion of the Task 96 verification cycle remains pending.

## Verification boundary

Task 96 verifies deterministic lexer token-stream snapshots only. It does not
claim the complete lexical positive/negative corpus in Tasks 97–98, arbitrary
byte/Unicode fuzzing in Task 99, the `tokens` CLI view in Task 100, parser or
IR snapshots, native output, permanent Python, evaluator/compiler equivalence,
or Arc self-hosting. Python remains the temporary Stage 0 bootstrap and the
reference evaluator remains separate from compiler/native compilation.

## Verification status

The complete Task 96 verification cycle has passed. The focused suite is 3/3,
the compatibility slice is 82/82, the complete local contributor-gated suite
is 465 tests in 121.662 seconds with one environment-owned skip, the roadmap
audit is 4/4 in 44.102 seconds, the board/snapshot checks are 8/8,
documentation is `checked=199 local_links=53 errors=0`, and the toolchain is
valid with native status `blocked`. Implementation/evidence commit
`e4eb397f80e85ca432ed44784131a4f7207dcba8` was pushed to `Dev-Akie/Arc` and
the verified-state documentation commit
`a0d4a953822d8d5bba24d04222dc806def436441` was independently reproduced from
the public clone. That final promotion gate reported
`all_checks_passed=true`, a clean clone and tree, 137/137 checks, the remote
suite of 465 tests in 63.017 seconds with two expected skips, Task 96 focused
3/3, documentation `checked=199 local_links=53 errors=0`, native status
`blocked`, and zero failures. Final evidence commit
`b1d592a0cce9112989752c70ccfd86e6b293c880` is pushed and independently
reproduced by that gate. Task 97 is now the next globally eligible task.

## Verified-state evidence

The task is promoted to `Status: verified` because the implementation exists,
the required tests and repository gates pass, the commit is pushed, and the
public remote clone reproduces the same result. This status still applies only
to deterministic lexer token-stream snapshots; it does not claim the complete
lexical corpus, fuzzing, tokens CLI, parser/IR snapshots, native output,
permanent Python, evaluator/compiler equivalence, or Arc self-hosting.
