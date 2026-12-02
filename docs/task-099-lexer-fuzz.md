<!-- SPDX-License-Identifier: Apache-2.0 -->

# Global Task 99 — bounded lexer fuzz tests

Status: verified

## Exact authoritative definition

Arc.md:8063 defines Global Task 99 as:

> Add fuzz tests for arbitrary byte and Unicode input; lexer must never panic or read outside bounds.

## Test seam and scope

The public seam under test is `SourceFile` → `Lexer` → `DiagnosticBag`. The
campaign does not reach into lexer private methods. Arbitrary bytes are decoded
with UTF-8 replacement at the text boundary so every byte sequence becomes a
valid Python string before the lexer is called; Unicode cases are generated
from Unicode scalar values and therefore never manufacture invalid surrogates.
The source loader's strict UTF-8 file policy remains separately covered by its
own tests.

`tests/fuzz/lexer_fuzz.py` runs a bounded deterministic campaign described by
`docs/task-099-lexer-fuzz.json`: 128 byte cases and 128 Unicode cases, each no
longer than 256 source characters. The campaign includes explicit empty,
control-byte, invalid-UTF-8, comment, literal, delimiter, newline, and
multibyte anchors before seeded pseudo-random cases.

## Required safety invariants

Every case must complete without a host exception. The runner requires exactly
one EOF token, a final EOF token, monotonically advancing token spans, and
character/UTF-8 byte bounds for every token and diagnostic span. It also checks
that every span's source identity and lexeme round-trip through `SourceFile`.
Any exception or invariant violation is recorded as a failure and makes the
campaign fail; no crash is swallowed as a pass.

## Test-first evidence

The initial focused run intentionally ran 4 tests and failed because the Task
99 record, manifest, and runner were absent. The implementation is now present.
The focused green contract passes 4/4; the complete local discovery suite
passes 483 tests in 512.215s with zero failures;
documentation links pass `checked=205 local_links=53 errors=0`; the toolchain
lock is valid with native status honestly blocked; and compileall plus
`git diff --check` pass.

## Verification status

Task 99 is verified. The bounded campaign covers 256 cases (128 arbitrary-byte
and 128 Unicode scalar), observes zero exceptions or invariant failures, and
requires exactly one EOF token plus character/UTF-8 bounds for every token and
diagnostic span. Implementation commit `91af14637c9622e114bcdac05c78c4f7d7b93a0d`
and local-evidence commit `087cb1224dd0fefb254b6d938015cb7a59648893` are
pushed. Verified-state commit
`b41347870b4bb096dc2cd52c0f490436b80f6d85` is also pushed; its independent
public remote-clone gate reports `all_checks_passed=true`, a clean clone/tree,
140 checks, the complete remote suite `483 tests in 59.151s` with two expected
skips, Task 99 focused `4/4`, a passing generated 770-record audit, and
documentation `checked=205 local_links=53 errors=0`. Task 99 is closed; Task
100 is previously verified and Task 101 is the next globally incomplete task.

## Boundary

This is bounded fuzz testing of the temporary Python Stage 0 lexer only. It is
not native compilation, does not make Python permanent, and does not describe
interpretation as native compilation. The reference evaluator remains separate
from compiler/native compilation. Task 100 token inspection and Task 101 full
fixture-corpus determinism remain separate roadmap tasks.
