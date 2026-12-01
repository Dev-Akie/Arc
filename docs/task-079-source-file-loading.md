<!-- SPDX-License-Identifier: Apache-2.0 -->

# Global Task 79 — source-file loading

Status: implemented_not_verified

## Exact authoritative definition

`Arc.md:8034` defines Global Task 79 as:

> Implement source-file loading with UTF-8 validation and clear file-read
> errors.

The exact requirement is: Implement source-file loading with UTF-8 validation and clear file-read errors.

## Implementation

The canonical Stage 0 loader is `compiler/stage0/arc0/source.py`.
`load_source_file` reads bytes rather than using a platform-default text
encoding, decodes strict UTF-8, returns a `SourceFile` with the requested path
identity, and raises stable `SourceLoadError` codes for ordinary source-file
failures:

| Condition | Code | User-facing behavior |
| --- | --- | --- |
| Missing path | `ARC002` | Reports `source file not found` and the requested path. |
| Invalid UTF-8 bytes | `ARC003` | Reports `source file is not valid UTF-8` and the requested path. |
| Other read failure | `ARC004` | Reports `cannot read source file`, the requested path, and a concise OS detail. |

The loader also preserves the earlier authoritative Task 32 source policy:
optional UTF-8 BOM removal, LF/CRLF canonicalization, and bare-CR rejection
remain in the loader. These policy details are supporting behavior, not a
claim that Task 79 supersedes Task 32 or the historical Task 791 slice.

## Existing implementation boundary

The source loader was originally implemented as part of the preserved Task
791 out-of-sequence slice and Task 32 source-policy work. This Task 79 record
does not renumber, erase, or reclassify Task 791. It verifies the exact global
Task 79 requirement at its proper point in the sequence using the existing
loader plus the dedicated Task 79 tests.

Python remains only the temporary Stage 0 bootstrap. The loader is a compiler
front-end boundary, not native compilation; the reference evaluator remains a
separate semantic oracle; and the long-term Arc-written self-hosting
requirement remains unchanged.

## Verification plan

`tests/test_task_79_source_file_loading.py` must pass before promotion. The
complete suite, normal generated audit, roadmap-audit suite, documentation
links, project-board validation, toolchain validation, clean public-clone
reproduction, and `git diff --check` must also pass.
