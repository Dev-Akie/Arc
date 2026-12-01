<!-- SPDX-License-Identifier: Apache-2.0 -->

# ADR 0022: Global Task 79 source-file loading

Status: Accepted; Global Task 79 verified

Authority: Global Task 79 at `Arc.md:8034`:

> Implement source-file loading with UTF-8 validation and clear file-read
> errors.

## Decision

Use one canonical byte-oriented loader, `load_source_file`, for all Stage 0
front-end entry points. Decode source bytes as strict UTF-8 and return a
`SourceFile` retaining the requested path. Convert missing files, invalid
encoding, and other operating-system read failures into stable
`SourceLoadError` codes `ARC002`, `ARC003`, and `ARC004`, respectively. Keep
the requested path in each user-facing message and do not expose a traceback
for an ordinary source-file error.

Preserve the existing Task 32 UTF-8/newline policy and the historical Task 791
source-loader slice. This decision verifies the official global Task 79
requirement without treating the earlier implementation as sequential proof
or changing the separate reference-evaluator/native-compilation boundary.

## Evidence

The implementation is in `compiler/stage0/arc0/source.py` and its CLI caller
is `compiler/stage0/arc0/cli.py`. Existing policy coverage remains in
`tests/test_source_loader.py` and `tests/test_task_32_source_policy.py`.
The dedicated Task 79 acceptance coverage is
`tests/test_task_79_source_file_loading.py`.

## Verification

Implementation commit `2d052d6ee4005a73129ec57044c95ff94485f426` added the
dedicated record, ADR, acceptance gate, audit gate, CI gate, and the ARC004
clear-path fix. The Task 79 focused gate passed 5/5; the combined loader,
source-policy, and error-reporting suite passed 20/20; the complete suite
passed 385 tests; normal audit generation emitted 770 records; the roadmap
audit passed 4/4; documentation links passed `165/53/0`; board tests passed
5/5; toolchain validation passed with native status `blocked`; and
`git diff --check` passed. Final verification commit
`65750e007d9e72c2e98371b8c8e4fd5583925398` was independently reproduced from
the public remote with `126/126` checks passed, a clean clone/tree, 385 tests
with two expected skips, a passing 770-record audit, reproducibility, fixture
checks, and documentation links `165/53/0`.
