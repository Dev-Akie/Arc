<!-- SPDX-License-Identifier: Apache-2.0 -->

# Global Task 95 — token spans and source mapping

Status: verified

## Exact authoritative definition

`Arc.md:8059` defines Global Task 95 as:

> Implement token spans and a lossless or sufficiently precise source mapping for every token.

This record verifies the mapping contract of the public Stage 0 lexer. It does
not redefine the source policy or claim parser, evaluator, native, permanent-
Python, or self-hosting completion.

## Implementation

Every emitted `Token` carries a `SourceSpan` from `compiler/stage0/arc0/source.py`.
The span retains:

- stable source identity through the originating `SourceFile`;
- character-index `start` and `end` boundaries for exact source slicing;
- one-based start and exclusive-end line/column coordinates;
- UTF-8 `start_byte` and `end_byte` boundaries;
- a `lexeme` property that slices the original canonical source; and
- exact mappings for documentation comments, identifiers, keywords, numbers,
  strings, characters, operators, punctuation, and zero-width EOF.

`SourceFile` owns the immutable character-to-byte and byte-to-character maps,
line starts, UTF-8 byte line starts, and boundary validation. The Task 95
precision fix makes a zero-width span’s end column equal its source boundary,
while preserving exclusive end columns for non-empty tokens. No parser or
evaluator behavior was changed.

## Test-first evidence

The initial five-test Task 95 run was intentionally red because this authority
record did not yet exist and because EOF spans exposed the one-column
zero-width defect. After the record, valid Unicode fixtures, and the precise
zero-width end-column fix were added, `tests.test_task_95_token_spans` passes
5/5. The contract covers:

1. the exact roadmap definition and task status;
2. every emitted token category round-tripping through character and UTF-8
   byte spans;
3. multiline and multibyte line/column and byte-boundary behavior;
4. zero-width EOF mapping at the exact source boundary; and
5. exact character/byte length agreement for every token lexeme.

## Verification boundary

Task 95 does not claim token-stream golden snapshots, complete malformed-input
corpora, fuzz testing, parser completion, operator semantic support, native code
generation, permanent Python, evaluator/compiler equivalence, or Arc
self-hosting. Python remains the temporary Stage 0 bootstrap and the reference
evaluator remains separate from compiler/native compilation.

## Verification status

The implementation-stage gates now pass: `tests.test_task_95_token_spans`
passes 5/5; the source-mapping compatibility slice passes 48/48 in 1.862
seconds; the contributor-gated complete suite passes 462 tests in 115.995
seconds with one expected environment-owned skip; the generated audit writes
770 records; the project board regenerates 64 phases and 860 task cards and
its focused checks pass 10/10; documentation links pass
`checked=197 local_links=53 errors=0`; toolchain validation reports a valid
Python 3.13.17 bootstrap lock with native status `blocked`; compileall and
`git diff --check` pass. The initial full-suite attempt exposed only an audit
assertion wording mismatch, which was corrected before the passing rerun.

The implementation/evidence revision `0fb50edfea15e5bee8b5df56d0c12a3638ff2a4c`
and verified-state revision `db7fc7d789f6672bc3e87102b9f188ea5f982ab9` were
pushed to the authorized public remote. The independent public clone gate at
the verified-state revision reports `all_checks_passed=true`,
`remote_git_clone`, branch `main`, a clean clone/tree, 136 passing checks, 462
tests in 56.838 seconds with two expected skips, Task 95 focused tests 5/5,
documentation links `checked=197 local_links=53 errors=0`, valid Stage
0/toolchain checks with native status `blocked`, and zero failures. Task 95 is
therefore `verified`.

This verification covers token spans/source mapping only. Task 96 remains the
next global task and must not be started in this Task 95 promotion.
