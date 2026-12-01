<!-- SPDX-License-Identifier: Apache-2.0 -->

# Global Task 77 — Stage 0 project and build script

Status: implemented_not_verified

## Exact authoritative definition

`Arc.md:8032` defines Global Task 77 as:

> Create the `compiler/stage0` project and its build script.

## Project deliverable

The repository contains the temporary Stage 0 project at
`compiler/stage0/`. Its `arc0` package contains the current bootstrap
compiler modules for source loading, tokens, lexing, parsing, ASTs, semantic
checks, the reference evaluator, compiler-owned IR/lowering, formatting,
diagnostics, configuration, and the CLI. The package entry point is:

```text
python -m compiler.stage0.arc0
```

The package and project README carry Apache-2.0 SPDX headers. This project
layout is a bootstrap implementation boundary, not a claim that native Arc
output or self-hosting already exists.

## Build-script deliverable

The build script is `scripts/build_stage0.py`. Its explicit `--check` mode
parses every Python source file under `compiler/stage0/arc0`, computes a
deterministic SHA-256 source manifest, and emits schema
`arc-stage0-build-manifest-v1` with:

- `status=bootstrap_compiler`;
- `language=Python 3.13.17`;
- entry point `python -m compiler.stage0.arc0`;
- `native_output=false`; and
- the sorted Stage 0 source-file list and hashes.

Without `--check`, the script rejects the invocation and explains that the
native build is a later roadmap task. The script therefore validates the
temporary project without pretending to produce a native executable or a
translated high-level-language program.

## Existing evidence and boundary

`tests/test_build_stage0.py` checks deterministic repeated output and the
bootstrap-only manifest. `docs/build-stage0.md` documents the entry point and
`docs/compiler-repository-layout.md` preserves the repository boundary.

Python is temporary Stage 0 only. The reference evaluator remains separate
from compiler/native compilation, native output is not claimed, and the Arc
self-hosting requirement remains a later exit criterion. The authoritative
Arc syntax and type-system specifications are unchanged.

## Verification plan

`tests/test_task_77_stage0_project.py` verifies the exact definition, project
layout, package entry points, SPDX-preserving source inventory, deterministic
build manifest, explicit `--check` behavior, and the bootstrap/evaluator/
self-hosting boundaries. The final complete-suite, audit, clean-clone, and
record-synchronization evidence will be appended after the focused gate and
promotion cycle pass.
