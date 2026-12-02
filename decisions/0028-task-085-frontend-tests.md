<!-- SPDX-License-Identifier: Apache-2.0 -->

# ADR 0028: Global Task 85 front-end unit-test seams

Status: Accepted for implementation; Global Task 85 implemented but not yet verified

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

Complete verification and commit evidence will be appended after the focused,
full-suite, audit, toolchain, and public-clone gates pass.
