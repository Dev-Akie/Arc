<!-- SPDX-License-Identifier: Apache-2.0 -->

# ADR 0025: Global Task 82 compiler result and error types

Status: Accepted; Global Task 82 verified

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

## Verification

Implementation commit `b77f95b8059d63cc037a54f55ca3b3a6f02603bb` was pushed to
`https://github.com/Dev-Akie/Arc.git`, followed by verified-state commit
`9fb28e2e90c1661740b3c1901446f6ae460470a5`. The focused Task 82 suite passed 4/4;
the compatibility slice passed 24/24; the roadmap/board gate passed 9/9; the
complete suite passed 398 tests in 400.948 seconds with `OK`; documentation
links passed `checked=171 local_links=53 errors=0`; toolchain validation passed
with native status `blocked`; and `git diff --check` passed. The final
public remote clean-clone reproduction at `9fb28e2e90c1661740b3c1901446f6ae460470a5`
reported `all_checks_passed=true`, 126/126 checks, no failures,
`clean_git_clone=true`, `clean_tree_after_checks=true`, 398 tests in 45.328
seconds with two expected skips, a 770-record generated audit, and
documentation links `checked=171 local_links=53 errors=0`. These checks verify
the temporary Python Stage 0 boundary only and do not claim native
compilation, evaluator/native merger, or Arc self-hosting.
