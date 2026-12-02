<!-- SPDX-License-Identifier: Apache-2.0 -->

# Global Task 84 — deterministic build logs and editor diagnostics

Status: implemented_not_verified

## Exact authoritative definition

`Arc.md:8039` defines Global Task 84 as:

> Implement deterministic build logs and machine-readable diagnostic output for
> editor integration.

The exact requirement is: Implement deterministic build logs and
machine-readable diagnostic output for editor integration.

## Contract and implementation boundary

The temporary Stage 0 command-line boundary now exposes two stable,
timestamp-free JSON contracts:

1. `arc-build-log-v1` records the command, source, complete `CompilerConfig`,
   ordered events, diagnostics, and the final exit status. Event sequence
   numbers are assigned by insertion order. No wall-clock time, random ID,
   process ID, or host-specific value is inserted into the log. The same input
   and configuration therefore produce byte-for-byte stable JSON.
2. `arc-editor-diagnostics-v1` wraps the existing stable diagnostic entries in
   an editor-facing envelope containing the command, source, complete
   configuration, status, and diagnostic list. `--json` remains the legacy
   list format for compatibility; explicit `--diagnostics-format json` selects
   the new envelope.

The `build` command emits the build-log contract in JSON mode. It records
source loading, compilation, native-backend availability, and completion. The
current native backend is intentionally unavailable in Stage 0, so a valid
source build records `ARC517` and exits 2; this is a truthful build result,
not a claim that Python interpreted or compiled the source natively. Text mode
keeps the existing human-readable native-backend message and adds the same
deterministic event sequence.

Python remains only the temporary Stage 0 bootstrap. The reference evaluator
remains separate from compiler/native compilation, and Arc self-hosting and
native code generation remain incomplete.

## Public seams

- `compiler/stage0/arc0/buildlog.py`: `BuildEvent` and `BuildLog`.
- `compiler/stage0/arc0/diagnostics.py`: `DiagnosticBag.as_editor_dict()` and
  `DiagnosticBag.as_editor_json()`.
- `compiler/stage0/arc0/cli.py`: explicit JSON diagnostic mode and structured
  `build` output.
- `tests/test_task_84_build_logs.py`: deterministic serialization, ordered
  events, complete configuration reporting, editor envelope, legacy JSON
  compatibility, and CLI build/check behavior.

## Verification plan

The focused Task 84 suite must pass before promotion. The existing CLI,
source-loader, error-reporting, diagnostic, compiler-result, and configuration
compatibility tests must remain green. The complete suite, normal generated
audit, project-board validation, documentation links, toolchain validation,
clean public-clone reproduction, and `git diff --check` must also pass.

## Verification evidence

Implementation and final verification evidence will be recorded here after the
complete local and public clean-clone cycle. Until then this task remains
`implemented_not_verified`.
