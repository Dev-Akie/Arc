<!-- SPDX-License-Identifier: Apache-2.0 -->

# ADR 0043 — deterministic tokenization of the complete fixture corpus

Status: verified

## Context

Global Task 101 is authoritative in `Arc.md:8065`:

> Verify that tokenizing the entire valid and invalid fixture corpus is deterministic.

Tasks 67 and 68 establish the repository's valid and invalid fixture roots,
but the invalid root also retains five earlier fixtures. A valid verification
must include all 100 files under `fixtures/valid/` and all 105 files under
`fixtures/invalid/`, not just the 100 files listed in the Task 68 manifest.

## Decision

Use the existing public Stage 0 lexer boundary:

`canonical source loader -> SourceFile -> DiagnosticBag -> Lexer`

For every fixture, run the lexer twice with fresh objects. Compare the
canonical `arc-token-stream-v1` token serialization and the stable
`DiagnosticBag.as_json()` diagnostic serialization byte-for-byte. Discover
paths in relative POSIX order and record SHA-256 digests over the ordered
outputs. Require exactly one final EOF token and verify token and diagnostic
spans remain within character and UTF-8 byte bounds.

The implementation is `scripts/check_fixture_tokenization_determinism.py`,
with its manifest and acceptance tests in
`docs/task-101-tokenization-determinism.json` and
`tests/test_task_101_tokenization_determinism.py`.

## Evidence boundary

The focused contract currently passes 4/4. The current runner observes 205
fixtures, 4,575 tokens, and 30 diagnostics with zero source-load failures,
stream mismatches, or invariant failures. The committed manifest freezes the
current combined/token/diagnostic SHA-256 digests. The complete local suite
passes 487 tests in 517.475 seconds; documentation, Stage 0 manifest,
toolchain, compileall, and diff gates also pass. The generated 770-record audit
classified Task 101 as `implemented_not_verified` before public parity. The
independent public clone of implementation commit
`ca68449d7918f2198437722988cf5e5bf8f84396` then passed all 141 checks with a
clean clone/tree, 487 remote tests in 60.989 seconds with two expected skips,
Task 101 focused 4/4, generated audit output, and documentation
`checked=207 local_links=53 errors=0`.

This decision proves lexer tokenization and diagnostic determinism only. It
does not claim parser or compiler determinism, native output, permanent
Python, evaluator/compiler equivalence, or Arc self-hosting. Python remains
the temporary Stage 0 bootstrap and the reference evaluator remains separate
from compiler/native compilation.

## Promotion result

The complete test suite, contributor reproduction gate, generated 770-record
audit, documentation and toolchain checks, `git diff --check`, clean working
tree, pushed commit, and independent public remote-clone reproduction all
passed. This ADR and Task 101 are therefore `verified`. Task 102 is the next
global task and is not included here. The verified-state commit is
`3eca909606a4cacae0a66ffe1dc3077e72ed68d5`; the final independent public gate
at that revision passed all 141 checks.
