<!-- SPDX-License-Identifier: Apache-2.0 -->

# Global Task 85 — front-end unit-test coverage

Status: implemented_not_verified

## Exact authoritative definition

`Arc.md:8040` defines Global Task 85 as:

> Add unit tests for command-line parsing, file loading, source mapping, and
> diagnostic formatting.

The exact requirement is: Add unit tests for command-line parsing, file
loading, source mapping, and diagnostic formatting.

## Coverage added

`tests/test_task_85_frontend_tests.py` is a dedicated cross-seam regression
gate. It tests public behavior rather than private helper layout:

| Required area | Evidence in the dedicated gate |
| --- | --- |
| Command-line parsing | version/configuration placement, `check`, missing arguments, and structured diagnostic mode through the `arc-seed` process boundary |
| File loading | valid UTF-8 identity/text preservation, invalid UTF-8 `ARC003`, and missing-file `ARC002` through `load_source_file` |
| Source mapping | character/byte offsets, line/column mapping, Unicode boundaries, and `SourceSpan` endpoints |
| Diagnostic formatting | stable JSON serialization, code/range fields, editor envelope, status, and repeated-output equality |

The existing focused tests remain separate and continue to cover their own
authoritative tasks: `tests/test_task_78_cli_arguments.py`,
`tests/test_task_79_source_file_loading.py`,
`tests/test_task_80_source_mapping.py`, and
`tests/test_task_81_diagnostics.py`. Task 85 adds the consolidated regression
seam; it does not redefine those earlier contracts.

Python remains only the temporary Stage 0 bootstrap. The reference evaluator
remains separate from compiler/native compilation, native output is not
claimed, and Arc self-hosting remains incomplete.

## Verification plan

The dedicated Task 85 suite must pass before promotion. The prior CLI,
source-loader, source-mapping, and diagnostic suites, the complete suite,
generated audit, project board, documentation links, toolchain validation,
clean public-clone reproduction, and `git diff --check` must also pass.

## Verification evidence

The initial test-first run failed because the dedicated Task 85 record and ADR
did not yet exist. Implementation and final verification evidence will be
recorded after the synchronized local and public-clone cycle. Until then this
task remains `implemented_not_verified`.
