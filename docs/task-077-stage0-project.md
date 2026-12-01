<!-- SPDX-License-Identifier: Apache-2.0 -->

# Global Task 77 — Stage 0 project and build script

Status: verified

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
self-hosting boundaries.

## Verification evidence

The implementation commit is `04f8d0fba545ce0d6ea7c91aacff89a32efd33d8`
(`feat: record task 77 stage0 project`). The focused Task 77 gate passed 5/5;
the existing deterministic Stage 0 build gate passed 1/1; the complete local
suite passed 375 tests in 293.249 seconds; documentation links passed
`checked=161 local_links=53 errors=0`; and `git diff --check` passed.

The independent public clone of `https://github.com/Dev-Akie/Arc.git` at the
implementation commit reported `all_checks_passed=true`,
`clean_git_clone=true`, `clean_tree_after_checks=true`, 375 tests with two
expected skips, a passing 770-record audit, a passing deterministic
`bootstrap_compiler` manifest, and passing clean-build reproducibility. The
records and final audit promotion are committed with the verification cycle.

Task 77 is verified only for the temporary Stage 0 project/build-script
boundary. It does not claim native output, a permanent Python compiler,
reference-evaluator/native equivalence, or Arc self-hosting. Task 78 remains
the next global task and has not started.
