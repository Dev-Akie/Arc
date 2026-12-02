<!-- SPDX-License-Identifier: Apache-2.0 -->

# ADR 0028: Global Task 85 front-end unit-test seams

Status: Accepted; Global Task 85 verified

Authority: Global Task 85 at `Arc.md:8040`:

> Add unit tests for command-line parsing, file loading, source mapping, and
> diagnostic formatting.

## Decision

Add one dedicated public-seam regression module,
`tests/test_task_85_frontend_tests.py`, covering the four required areas as a
coherent front-end boundary:

- invoke the `arc-seed` CLI as a process for argument parsing and structured
  output;
- use `load_source_file` for identity, UTF-8, and stable loader errors;
- use `SourceFile` and `SourceSpan` for character/byte mapping; and
- use `DiagnosticBag` through text-independent JSON/editor serialization.

Earlier task-specific suites remain authoritative for their own contracts.
Task 85 adds regression coverage across the seams without rewriting compiler
behavior or coupling tests to private implementation helpers.

Python remains the temporary Python Stage 0 bootstrap, the reference evaluator
remains separate from compiler/native compilation, native output is not
claimed, and Arc self-hosting remains a future requirement.

## Evidence

- `docs/task-085-frontend-tests.md`
- `tests/test_task_85_frontend_tests.py`
- `tests/test_task_78_cli_arguments.py`
- `tests/test_task_79_source_file_loading.py`
- `tests/test_task_80_source_mapping.py`
- `tests/test_task_81_diagnostics.py`

Implementation commit `9e43d25d0f61158ee5e013629900c4797c3b93af` was pushed to
`main`. The dedicated suite passed 6/6; the Task 78–81 regression slice plus
Task 85 passed 25/25; the final complete suite passed 414 tests in
387.725 seconds; docs passed `checked=177 local_links=53 errors=0`; and the
public implementation clone passed all 126 checks with a clean clone/tree and
414 tests. The verified-state and final evidence-sync commit hashes will be
appended after the final verified-state public clone.
