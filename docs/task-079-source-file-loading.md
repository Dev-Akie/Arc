<!-- SPDX-License-Identifier: Apache-2.0 -->

# Global Task 79 — source-file loading

Status: verified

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

## Verification evidence

Task 79 is verified by implementation commit
`2d052d6ee4005a73129ec57044c95ff94485f426` and the synchronized verification
records. The focused Task 79 gate passed 5/5; the combined loader, source
policy, and error-reporting suites passed 20/20; and the complete local suite
passed 385 tests in 346.876 seconds with `OK`. Normal audit generation passed
and emitted 770 records; the roadmap-audit suite passed 4/4; documentation
links passed `checked=165 local_links=53 errors=0`; the project-board suite
passed 5/5; toolchain validation reported `lock_valid=true` with native
status `blocked`; Python byte compilation passed; and `git diff --check`
passed.

The final verification commit is
`65750e007d9e72c2e98371b8c8e4fd5583925398`. The independent public clone at
that revision reported `all_checks_passed=true`, `126/126` checks passed,
`clean_git_clone=true`, `clean_tree_after_checks=true`, 385 tests with two
expected skips, a passing 770-record audit, valid/invalid fixture checks,
Stage 0 reproducibility, and documentation links `165/53/0`. GitHub's direct
push again reported only the known protected-main bypass notices; no hosted
CI pass is claimed. Task 79 verification covers source-file loading only:
Task 32 newline policy and the historical Task 791 slice remain separate,
Python remains temporary Stage 0, native output is not claimed, the reference
evaluator remains separate, and Arc self-hosting remains incomplete.
