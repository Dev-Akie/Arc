<!-- SPDX-License-Identifier: Apache-2.0 -->

# ADR 0027: Global Task 84 deterministic build logs

Status: Accepted; Global Task 84 verified

Authority: Global Task 84 at `Arc.md:8039`:

> Implement deterministic build logs and machine-readable diagnostic output for
> editor integration.

## Decision

Add a versioned Stage 0 build-log contract, `arc-build-log-v1`, and an editor
diagnostic envelope, `arc-editor-diagnostics-v1`.

`BuildLog` contains the selected command, source identity, the complete
immutable `CompilerConfig`, an ordered list of timestamp-free `BuildEvent`
values, diagnostics, and a final status/exit code. Event details are normalized
to JSON-compatible values and serialized with sorted keys. This makes a run
reproducible without pretending that host timing or process identity is part
of the compiler result.

`DiagnosticBag.as_editor_json()` preserves the existing diagnostic entries and
adds the command, source, configuration, and status needed by an editor. The
legacy `--json` list remains unchanged for existing integrations. Explicit
`--diagnostics-format json` selects the new envelope, and the `build` command
uses the build-log contract in that mode.

The Stage 0 `build` command reports the unavailable native backend as a
structured compiler diagnostic (`ARC517`) and exit code 2. It does not invoke
the reference evaluator as a compiler substitute and does not claim native
output.

## Consequences

- Editor integrations can consume deterministic JSON without scraping human
  text or depending on timestamps.
- The full configuration is visible in diagnostics and build logs, so an
  editor can distinguish edition, target, optimization, output, and format
  selections.
- Existing consumers of `--json` retain the prior diagnostic-array contract.
- Native emission, runtime integration, and self-hosting remain future work;
  this ADR only establishes the Stage 0 reporting boundary.

## Evidence

- `compiler/stage0/arc0/buildlog.py`
- `compiler/stage0/arc0/diagnostics.py`
- `compiler/stage0/arc0/cli.py`
- `tests/test_task_84_build_logs.py`

The implementation commit is
`bc347460e63a102959602816a1e31b4dd71782fd`. The focused Task 84 suite passed
5/5, the compatibility slice passed 34/34, and the complete local suite passed
408 tests in 391.260 seconds with `OK`. Documentation links passed
`checked=175 local_links=53 errors=0`; the board generated 64 phases and 860
tasks; toolchain validation was valid with native status `blocked`; compileall
and `git diff --check` passed. A public remote clone at that implementation
revision passed all 126 checks, including 408 tests and a clean clone/tree.
The verified-state commit is
`2f3ebe2c1eda3df43ba1d8ed758ac171d0cba971` (`docs: verify task 84 build logs`).
The final public clone at that revision passed all 126 checks with no failures,
including 408 tests in 42.721 seconds with two expected skips, a clean
clone/tree, a 770-record audit, and documentation links
`checked=175 local_links=53 errors=0`. A final evidence-sync commit will record
the same result after this evidence text is pushed.
