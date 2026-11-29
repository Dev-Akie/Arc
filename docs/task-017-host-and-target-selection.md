# Task 17 — First host environment and first target

## Authoritative requirement

The exact global Task 17 definition is:

> Choose and document the first host environment and first target. Keep the first target to x86-64 Linux unless a documented constraint requires another choice.

Authoritative source: `Arc.md:7943`.

This record is bounded to the selection and documentation requirement. It does
not implement a native backend, emit an object file, link an executable, or
replace any compiler source.

## Selected environments

Bootstrap host: Windows x86-64.

First native target: x86-64 Linux.

| Role | Selection | Evidence |
|---|---|---|
| Bootstrap development host | Windows x86-64 on the current development machine | `docs/target-config.json`; `decisions/0009-bootstrap-selection-and-backend.md`; `decisions/0010-initial-subset-target-and-stage-plan.md` |
| First native target | x86-64 Linux, ELF, System V AMD64 ABI | `decisions/0002-first-target.md`; `docs/target-config.json`; `decisions/0009-bootstrap-selection-and-backend.md`; `decisions/0010-initial-subset-target-and-stage-plan.md` |

The host and target are deliberately different concepts. The host is where
the temporary bootstrap and its tests run. The target is the platform for the
first Arc native output. Selecting a Linux target does not claim that the
current Windows host can already produce Linux executables.

The machine-readable declaration in `docs/target-config.json` records:

```json
{
  "host": {
    "os": "windows",
    "architecture": "x86_64",
    "role": "bootstrap_development_host"
  },
  "first_native_target": {
    "architecture": "x86_64",
    "os": "linux",
    "object_format": "ELF",
    "abi": "System V AMD64",
    "available": false
  }
}
```

## Documented constraint

The first target remains x86-64 Linux because that is the roadmap's required
default and no reason has been established to choose another target. The
current Windows host has no verified x86-64 Linux/ELF assembler-linker path.
Consequently, **native target availability: false** on this host. The missing
Linux/ELF toolchain is a documented constraint on current execution and
verification; it is not a reason to silently substitute Windows PE as Arc's
first target.

The existing configuration and toolchain seam are checked by
`tests/test_toolchain_config.py`. The related bootstrap/native status is also
represented by `docs/toolchain-lock.json` and the validation boundary in
`scripts/validate_toolchain_lock.py`.

## What this evidence does and does not prove

This is documentation and selection evidence, not native compilation evidence.
It proves that the project has made and recorded the required first-host and
first-target choice, and that the target availability limitation is disclosed.
It does **not** prove any of the following:

- Arc source can be lowered to x86-64 instructions.
- An ELF object or executable can be emitted or linked.
- A Linux executable can be run from this Windows host.
- The reference evaluator is a native compiler.
- The Stage 0 compiler is self-hosted.

The exact implementation boundary is preserved: `Arc source -> Arc-owned
front end and checked IR -> future target backend -> native output`. The
reference evaluator remains a separate semantic oracle and is not relabelled
as native compilation.

## Bootstrap and self-hosting boundaries

Python 3.13.17 is temporary Stage 0 bootstrap infrastructure. It is permitted
to host the current seed compiler and tests while Arc-written replacements are
developed. Python is not Arc's permanent compiler implementation, an Arc
application runtime, or a high-level translation target.

The first target decision therefore does not end the bootstrap exception. Arc self-hosting remains a required future milestone. Arc-written compiler
components must replace the registered Python components, and successive
self-compilation and clean-build evidence must pass before the bootstrap
exception ends.

## Explicit evidence references

1. `Arc.md:7943` — exact authoritative Task 17 definition.
2. `decisions/0002-first-target.md` — first native target decision.
3. `decisions/0009-bootstrap-selection-and-backend.md` — Windows bootstrap host,
   x86-64 Linux target, and native-backend boundary.
4. `decisions/0010-initial-subset-target-and-stage-plan.md` — host/target
   separation and bootstrap exit criteria.
5. `docs/target-config.json` — machine-readable host/target declaration with
   `available: false`.
6. `tests/test_toolchain_config.py` — existing host/target distinction and
   unavailable-native-toolchain checks.
7. `tests/test_task_17_host_target_selection.py` — focused public-artifact
   checks for this record, exact wording, separation, constraint disclosure,
   and the rejection of a false native-availability claim.

## Verification posture

This record supplies bounded, reproducible evidence for the Task 17
selection/documentation requirement. It deliberately keeps native target
availability false and makes no native-compilation claim. Whether the global
audit should classify Task 17 as `verified` or retain a narrower partial status
is a separate sequencing/audit decision and is not changed by this
record-only task.

This record does not claim native code generation, native executable output, or self-hosting.
