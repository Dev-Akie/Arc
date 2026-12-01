<!-- SPDX-License-Identifier: Apache-2.0 -->

# ADR 0018: Global Task 75 Stage 0 toolchain pin

Status: Accepted; implementation complete, verification pending for Global Task 75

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
