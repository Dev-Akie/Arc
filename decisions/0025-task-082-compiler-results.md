<!-- SPDX-License-Identifier: Apache-2.0 -->

# ADR 0025: Global Task 82 compiler result and error types

Status: Accepted; implementation complete, verification pending for Global Task 82

Authority: Global Task 82 at `Arc.md:8037`:

> Implement internal compiler result/error types; avoid uncontrolled process
> termination for ordinary source errors.

## Decision

Represent compiler outcomes as values. `CompilerResult[T]` carries either a
successful value or a tuple of structured `CompilerError` values; it exposes
an `ok` predicate and factory methods without exiting the host process.
`CompileResult` remains the concrete front-end result and preserves its
existing source, token, AST, and diagnostic fields while inheriting the
structured result contract. `CompilerError` wraps the stable `Diagnostic`
payload and records the compiler phase for internal consumers.

The library pipeline returns controlled result/error values for ordinary source
failures. Only the CLI entry point maps those values to process exit statuses;
the reference evaluator's `RuntimeFailure` remains separate from compile
diagnostics and no native-compilation claim is made.

## Evidence

The implementation boundary is `compiler/stage0/arc0/pipeline.py` and
`compiler/stage0/arc0/diagnostics.py`. Dedicated acceptance coverage is
`tests/test_task_82_compiler_results.py`. The previous Task 59/66 runtime
policy remains authoritative and is not silently replaced by this task.
