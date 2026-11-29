# ADR 0007: Arc self-hosting and temporary bootstrap policy

- Status: accepted as the repository implementation policy
- Date: 2026-11-29
- Authority: `Arc.md`, Part XL, Sections 405–415, Tasks 771–780

## Decision

Arc's long-term compiler implementation must be written in Arc. Python is
permitted only as the temporary Stage 0 bootstrap implementation described by
the latest specification. The Python compiler is not Arc's parent language,
not a transpilation target, not a native compiler, and not a required runtime
for Arc applications.

The bootstrap exception ends when the Arc-written compiler can be compiled by
the bootstrap compiler, can compile its own supported source tree, and passes
the shared syntax, semantic, IR-verification, native-execution, and
self-compilation evidence gates. The exact remaining Python components and
their removal criteria are listed in
[`docs/bootstrap-dependency-register.json`](../docs/bootstrap-dependency-register.json).

## Consequences

- Source, type-system, IR, runtime, ABI, diagnostic, and conformance contracts
  remain Arc-owned even while Python hosts the temporary implementation.
- The reference evaluator stays separate from the compiler and is labelled an
  oracle in all records and tests.
- Every milestone must report the percentage and scope of Arc-written compiler
  functionality; no current milestone may claim self-hosting.
- Native code generation remains a later task and is not implied by the
  existence of the Python evaluator or the Python IR implementation.
