<!-- SPDX-License-Identifier: Apache-2.0 -->

# ADR 0020: Global Task 77 Stage 0 project and build script

Status: Accepted; implementation complete, verification pending for Global Task 77

Authority: Global Task 77 at `Arc.md:8032`:

> Create the `compiler/stage0` project and its build script.

## Decision

Use `compiler/stage0/arc0` as the temporary Python Stage 0 project and
`scripts/build_stage0.py --check` as its deterministic build/validation entry
point. The project owns the currently implemented bootstrap front end,
semantic checks, reference-evaluator seam, compiler-owned IR/lowering, and
CLI. The build script validates Python syntax and emits a sorted source/hash
manifest; it does not emit native output.

Python is temporary Stage 0 only. The reference evaluator remains separate
from compiler/native compilation, and a foreign high-level language is not an
ordinary Arc output target. Arc's authoritative syntax/type system and the
long-term Arc self-hosting requirement are unchanged.

## Evidence

The project files are under `compiler/stage0/`, the build entry point is
`scripts/build_stage0.py`, the existing deterministic check is
`tests/test_build_stage0.py`, and the Task 77 focused gate is
`tests/test_task_77_stage0_project.py`. The manifest explicitly reports
`status=bootstrap_compiler` and `native_output=false`; native output is not
claimed, and Arc self-hosting remains a later milestone.
