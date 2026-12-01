<!-- SPDX-License-Identifier: Apache-2.0 -->

# ADR 0022: Global Task 79 source-file loading

Status: Accepted; implementation complete, verification pending for Global Task 79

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
