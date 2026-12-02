<!-- SPDX-License-Identifier: Apache-2.0 -->

# ADR 0042: Global Task 99 bounded lexer fuzzing

Status: verified

Decision status: Accepted and verified for the bounded lexer-fuzz contract.

Authority: Global Task 99 at Arc.md:8063:

> Add fuzz tests for arbitrary byte and Unicode input; lexer must never panic or read outside bounds.

## Decision

Use a deterministic, bounded, standard-library-only campaign at the public
`SourceFile` → `Lexer` → `DiagnosticBag` seam. Generate arbitrary byte
sequences and decode invalid UTF-8 with replacement before invoking the lexer;
generate Unicode scalar values separately while excluding surrogate code
points. This keeps the byte and Unicode input classes explicit without
weakening the source loader's separately tested strict UTF-8 policy.

For every case, require exception-free completion, exactly one final EOF token,
monotonic token spans, source-identity/lexeme round-tripping, and character and
UTF-8 byte bounds for every token and diagnostic span. Keep the campaign
bounded at 128 byte cases and 128 Unicode cases with a maximum source length
of 256 characters and fixed seeds 99099 and 99101. A deterministic finite
campaign is evidence of the required safety contract; it is not an unbounded
fuzzing-completeness claim.

## Evidence

- docs/task-099-lexer-fuzz.json
- docs/task-099-lexer-fuzz.md
- tests/fuzz/lexer_fuzz.py
- tests/fuzz/__init__.py
- tests/test_task_99_lexer_fuzz.py

The test-first red run intentionally failed 4/4 because the Task 99 record,
manifest, and runner were absent. The implementation-focused green run then
passed 4/4 and exercised 256 cases, observing zero failures, 3,352 tokens,
21,227 diagnostics, and true character/UTF-8/diagnostic-boundary and EOF
invariants. The complete local discovery suite passes 483 tests in 512.215s
with zero failures; documentation links pass checked=205 local_links=53
errors=0; the toolchain lock is valid with native status blocked; and
compileall plus git diff --check pass. Implementation commit
91af14637c9622e114bcdac05c78c4f7d7b93a0d and local-evidence commit
087cb1224dd0fefb254b6d938015cb7a59648893 are pushed. The independent public
remote-clone gate at 087cb12 reports all_checks_passed=true, a clean
clone/tree, 140 checks, 483 tests in 59.128s with two expected skips, Task 99
focused 4/4, a passing 770-record audit, and documentation
checked=205 local_links=53 errors=0. The final verified-state evidence commit
and its public reproduction are the last closure step; Task 100 token
inspection remains previously verified and Task 101 fixture determinism remains
separate.

## Boundary

This decision covers robustness tests for the temporary Python Stage 0 lexer
only. It is not native compilation, does not make Python permanent, and does
not describe interpretation as native compilation. The reference evaluator
remains separate from compiler/native compilation; Arc native output and
self-hosting are not claimed.
