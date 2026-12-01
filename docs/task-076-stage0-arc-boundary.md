<!-- SPDX-License-Identifier: Apache-2.0 -->

# Global Task 76 — Stage 0/Arc boundary

Status: verified

## Exact authoritative definition

`Arc.md:8031` defines Global Task 76 as:

> Define the boundary between Stage 0 and Arc: Stage 0 may implement the compiler, but must not transpile Arc source into another high-level language.

## Normative boundary

Stage 0 may implement the compiler: its temporary Python implementation may
load Arc source, tokenize and parse it, build compiler-owned AST/semantic
data, check Arc types, produce compiler-owned IR, run IR verification, and
provide bounded command-line tooling. Those are compiler implementation
responsibilities, not a permission to redefine Arc syntax or types.

Stage 0 must not transpile Arc source into another high-level language. In
particular, the Python bootstrap must not translate Arc programs into Python,
JavaScript, C, Rust, or another high-level source language as the compiler's
ordinary output. The Stage 0 build check emits only a deterministic bootstrap
manifest; native output remains unavailable at this milestone.

The exact authority and prior decisions are:

- `decisions/0007-self-hosting-policy.md` makes Arc the long-term compiler
  implementation language and rejects Python as a transpilation target.
- `decisions/0008-bootstrap-candidates.md` records Python as selected for
  Stage 0 only and prohibits translation into Python or another high-level
  language.
- `decisions/0009-bootstrap-selection-and-backend.md` assigns syntax,
  semantics, type checking, typed HIR/MIR, verified lowering, and the runtime
  ABI to Arc; a low-level backend may be used only behind those contracts.
- `decisions/0010-initial-subset-target-and-stage-plan.md` and
  `docs/bootstrap-dependency-register.json` record the temporary dependency
  and its replacement/removal criteria.

## Explicit separations

Python is temporary Stage 0 only. It is not Arc's permanent compiler, Arc's
application runtime, or a high-level translation target. The reference evaluator remains a separate semantic oracle and is not native compilation.
Native output remains unavailable on the current Windows host. The long-term
Arc-written compiler and self-hosting generations remain required exit
criteria, not claims made by this boundary record.

## Verification plan

`tests/test_task_76_stage0_arc_boundary.py` verifies the exact definition,
the allowed compiler-hosting role, the prohibited transpilation role, the
dependency register's explicit boundaries, the bootstrap manifest's
`status=bootstrap_compiler`/`native_output=false` result, evaluator separation,
and the self-hosting/native-output limitations. The complete repository,
## Verification record

- Test-first evidence: the initial focused Task 76 run failed because the
  boundary record and ADR 0019 were absent; after they were added, the focused
  suite passed 5/5.
- Implementation commit: `1abd2e7993c47e4e9e9dde1166d13d647aa30117`
  (`feat: record task 76 stage0 arc boundary`) is pushed to `origin/main`.
- Complete local suite: 370 tests passed in 288.015 seconds.
- Normal audit generation: 770 individual records emitted successfully.
- Documentation links: `checked=159 local_links=53 errors=0`.
- Project-board suite: 5/5 passed; board remains 64 phases and 860 tasks.
- Stage 0 check: `status=bootstrap_compiler`, `native_output=false`.
- Toolchain validator: `lock_valid=true`, host tools `pinned`, native status
  `blocked` with the documented Windows/Linux-ELF limitation.
- Reproducibility check: `clean_copy=true`, `manifest_match=true`,
  `tests_passed=true`.
- `git diff --check`: passed.
- Independent public clone of `https://github.com/Dev-Akie/Arc.git` at
  revision `1abd2e7993c47e4e9e9dde1166d13d647aa30117`: all recorded checks
  passed, clean clone/tree, 370 tests with two expected skips, and generated
  770-record audit.

These results verify the Stage 0/Arc boundary only. They do not claim native
output, a permanent Python compiler, evaluator/native equivalence, or Arc
self-hosting.
