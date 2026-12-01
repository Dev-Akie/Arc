<!-- SPDX-License-Identifier: Apache-2.0 -->

# ADR 0024: Global Task 81 diagnostic categories and stable formatting

Status: Accepted; implementation complete, verification pending for Global Task 81

Authority: Global Task 81 at `Arc.md:8036`:

> Implement diagnostic categories, severity levels, error codes, and stable
> error-message formatting.

## Decision

Represent diagnostic categories and severity levels with string-backed enums
so the Python Stage 0 API remains convenient while text and JSON output use
stable lowercase values. Classify the existing `ARCnnn` code space by its
reserved numeric ranges: source/input `000–099`, lexical `100–199`, syntax
`200–299`, semantic `300–399`, runtime `400–499`, and compiler/IR `500–599`.
Unknown but well-formed codes remain in the `internal` category rather than
being silently assigned to a source-facing category.

Centralize code validation and metadata lookup. Normalize codes to uppercase,
default every registered code to error severity, preserve explicit warning,
note, and help severities, and serialize category, severity, code, message,
source range, and hint with deterministic JSON ordering. Keep the existing
human-readable text shape stable while normalizing diagnostic message line
endings and rendering source excerpts deterministically.

## Evidence

The implementation is in `compiler/stage0/arc0/diagnostics.py`; existing
lexer/parser/semantic/runtime/CLI call sites continue to use the same `ARCnnn`
codes. Dedicated acceptance coverage is
`tests/test_task_81_diagnostics.py`. The later Task 82 compiler-result/error
contract remains a separate global task and is not silently verified by this
decision.
