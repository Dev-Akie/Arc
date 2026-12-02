<!-- SPDX-License-Identifier: Apache-2.0 -->

# Global Task 84 — deterministic build logs and editor diagnostics

Status: verified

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

- Implementation commit:
  `bc347460e63a102959602816a1e31b4dd71782fd` (`feat: implement task 84 build
  logs`), pushed to `https://github.com/Dev-Akie/Arc.git` on `main`.
- Focused Task 84 acceptance suite passed 5/5; the CLI/source-loader/
  error-reporting/diagnostic/compiler-result/configuration compatibility slice
  passed 34/34.
- Final verified-state complete local suite passed 408 tests in 391.260
  seconds with `OK`.
- Documentation links passed `checked=175 local_links=53 errors=0`.
- Project-board generation passed with 64 phases and 860 task cards.
- Toolchain validation passed with `lock_valid=true`, bootstrap Python
  `3.13.17`, and native status honestly `blocked` on the Windows host.
- `python -m compileall -q compiler scripts tests` and `git diff --check`
  passed.
- The pre-promotion public remote clean-clone reproduction at
  `bc347460e63a102959602816a1e31b4dd71782fd` independently reported
  `clone_mode=remote_git_clone`, `all_checks_passed=true`, 126/126 checks, no
  failures, `clean_git_clone=true`, and `clean_tree_after_checks=true`; its
  complete suite passed 408 tests in 42.190 seconds with two expected skips,
  its generated audit emitted 770 records, and its documentation links passed
  `checked=175 local_links=53 errors=0`.
- Verified-state commit:
  `2f3ebe2c1eda3df43ba1d8ed758ac171d0cba971` (`docs: verify task 84 build
  logs`), pushed to `main`.
- The final public remote clean-clone reproduction at the verified-state
  revision `2f3ebe2c1eda3df43ba1d8ed758ac171d0cba971` independently reported
  `clone_mode=remote_git_clone`, `all_checks_passed=true`, 126/126 checks, no
  failures, `clean_git_clone=true`, and `clean_tree_after_checks=true`; its
  complete suite passed 408 tests in 42.721 seconds with two expected skips,
  its generated audit emitted 770 records, and its documentation links passed
  `checked=175 local_links=53 errors=0`.

The final evidence-sync commit will append the same result after these records
are committed and the public clone is repeated once more against the complete
evidence snapshot.
