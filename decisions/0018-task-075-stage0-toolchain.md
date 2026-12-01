<!-- SPDX-License-Identifier: Apache-2.0 -->

# ADR 0018: Global Task 75 Stage 0 toolchain pin

Status: Accepted; Global Task 75 verified

Authority: Global Task 75 at `Arc.md:8030`:

> Pin the Stage 0 toolchain version and record its exact installation/build procedure.

## Decision

Pin Python 3.13.17 as the temporary Stage 0 implementation and test
toolchain. Use the Python standard library only. Install it on a compatible
Windows x86-64 bootstrap host through the exact `winget` package/version
command recorded in `docs/task-075-stage0-toolchain.md`, verify the executable
path and version, then run the deterministic bootstrap build and verification
commands from that record.

## Evidence and procedure

The machine-readable pin is `docs/toolchain-lock.json`; the broader selected
host inventory is `docs/task-018-toolchain-and-bootstrap-tools.md`; the
deterministic build entry point is `docs/build-stage0.md`; and the Task 75
procedure and host metadata are recorded in
`docs/task-075-stage0-toolchain.md`.

The observed package metadata identifies `Python.Python.3.13` version
`3.13.17`, Python Software Foundation publisher, the official Python installer
URL, and installer SHA-256
`5da012101ba2e17113a9a1cd901e9ce1441086f2b7ecb5de06ec94163899a190`. The
current host already has the pinned executable, so the install command was
recorded but not rerun.

## Boundaries

The Stage 0 build check is a deterministic Python bootstrap manifest, not
native compilation. Python is temporary and must not be a permanent Arc
compiler, Arc application runtime, or high-level translation target. The
reference evaluator remains a separate semantic oracle. The locked Windows
host tools are not evidence that the first x86-64 Linux/ELF target is
available; native status remains explicitly blocked.

No native-output, permanent-Python, evaluator/native-equivalence, or Arc
self-hosting claim follows from this pin.

## Verification evidence

The implementation and evidence commit is
`9acc746edc197e496d1edd8555a1db5a8ea15eaf`. The focused Task 75 suite passed
5/5; the complete local suite passed 365 tests in 284.811 seconds; normal
audit generation emitted 770 records; documentation links passed
`157/53/0`; the project-board suite passed 5/5; Stage 0 reported
`bootstrap_compiler`/`native_output=false`; toolchain validation reported
`lock_valid=true` with native status `blocked`; reproducibility reported
`clean_copy=true`, `manifest_match=true`, and `tests_passed=true`; and
`git diff --check` passed.

An independent public clone of `https://github.com/Dev-Akie/Arc.git` at the
same revision reported `all_checks_passed=true`,
`clean_git_clone=true`, `clean_tree_after_checks=true`, no hidden local files,
and 365 tests with two expected skips. Global Task 75 is therefore verified;
the result remains limited to the temporary Stage 0 pin and procedure.
