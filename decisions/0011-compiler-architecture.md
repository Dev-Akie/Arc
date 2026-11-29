<!-- SPDX-License-Identifier: Apache-2.0 -->

# ADR 0011: Arc compiler architecture

Status: Accepted as the target architecture; implementation is partial and the native/self-hosted exit gate remains open

Authority: Global Task 27 and the architecture/self-hosting requirements in
`Arc.md`, including the authoritative Arc syntax/type-system sections and
Part XL Sections 405–415.

## Context

Arc must own its syntax, type system, diagnostics, semantic rules, compiler
intermediate representations, runtime contracts, and eventual native code
generation. A temporary host implementation is permitted only as a bootstrap
stage. The reference evaluator is useful for semantic comparison, but it is
not the compiler and must not be presented as native compilation.

## Decision

Use the following compiler-owned pipeline and ownership boundary:

```text
Arc source
  -> canonical source loader and UTF-8 validation
  -> lexer and token stream
  -> parser and Arc AST
  -> name resolution and semantic analysis
  -> type checking
  -> typed HIR
  -> compiler-owned MIR/IR and verifier
  -> target-independent lowering contracts
  -> declared low-level native backend interface
  -> object emission, linker/runtime integration, and executable tests
```

The compiler pipeline owns the meaning of Arc programs at every stage. The
first native backend may use a documented low-level assembler, linker, or
backend library behind the Arc-owned lowering and ABI contracts, but Arc
source is not translated into Python, JavaScript, C, C++, Rust, or another
high-level source language.

The temporary Python Stage 0 implementation may host the loader, lexer,
parser, diagnostics, semantic/type checks, compiler-owned IR, CLI, and the
separate reference evaluator while the bootstrap exception remains active.
Python is not a permanent compiler language, a required Arc application
runtime, or a translation target. The reference evaluator executes programs
as an independent semantic oracle; compiler IR lowering never calls it to
implement compilation.

The public interfaces are source-oriented CLI commands and compiler APIs:
`tokens`, `ast`, `check`, `run`, `fmt`, and the later `ir`/native commands.
Each stage must have explicit diagnostics, deterministic inputs/outputs where
the roadmap requires them, and tests at its public seam. IR verification is a
precondition for later optimization and native lowering.

## Consequences

- The architecture can replace Python components one at a time with Arc-owned
  implementations without changing the language contracts.
- The evaluator/compiler split prevents an interpreter result from being
  misreported as native code generation or compiler correctness evidence.
- HIR, native backend, runtime, linker, and self-hosting work remain future
  implementation milestones; this ADR does not mark them complete.
- Target-specific tools are isolated behind a backend boundary, so the current
  missing Linux/ELF assembler-linker path is recorded as a capability blocker
  rather than hidden inside the front end.
- Serialized IR, caches, and package/build artifacts require versioning and
  validation before they can be trusted by later stages.

## Evidence

- `decisions/0001-bootstrap-strategy.md` records the temporary Python boundary.
- `decisions/0002-first-target.md` records the first target separately from the
  bootstrap host.
- `decisions/0007-self-hosting-policy.md` and
  `docs/bootstrap-dependency-register.json` record the Arc replacement and
  bootstrap-exit requirements.
- `compiler/stage0/arc0/` contains the current Stage 0 front end, evaluator,
  formatter, CLI, and compiler-owned IR seams; `tests/` exercises their public
  behavior.
- `compiler/stage0/arc0/ir.py`, `lowering.py`, `evaluator.py`, and
  `tests/test_ir.py` preserve the compiler/evaluator separation. The current
  IR/CFG implementation is a bootstrap subset and is not native output.

## Review and exit criteria

Revisit this ADR when typed HIR is implemented, when the first native backend
is selected, when a runtime/ABI is frozen, or when Arc-written compiler
components replace Python. The architecture is not complete until the
Arc-written compiler passes the bootstrap, native execution, reproducibility,
and self-compilation evidence gates in `Arc.md`.
