# ADR 0010: Initial Arc subset, target boundary, and bootstrap exit plan

- Status: accepted for the current bootstrap milestone
- Date: 2026-11-29
- Authority: `Arc.md`, Part XL, Tasks 777–780

## Initial useful subset

The first useful native-program subset is the already tested Arc 0.1 core:
UTF-8 source files; type-first function declarations; `int`, `float`, `bool`,
`string`, `char`, and `void`; local variables and assignments; arithmetic,
comparison, logical short-circuit conditions, calls, conversions, arrays and
length/index access; `if`/`else`, `switch`, `while`, `do while`, `repeat`,
`repeat each`, `break`, `continue`, and `return`; `print`, `input`, and a
public `int main()` entry point. Classes, modules, ownership, async, macros,
packages, and specialist SDKs remain outside this initial subset.

The subset is evidenced by `spec/`, the examples and fixtures, the Stage 0
source, and the test suite. It is not a claim that the entire Arc 2.1
language inventory is implemented.

## Host and target

- Bootstrap host: Windows on the current development machine, running Python
  3.13.17 temporarily.
- First intended native target: x86-64 Linux, ELF, System V AMD64 ABI.
- Current limitation: the Windows host has no verified Linux/ELF
  assembler-linker path, so native output is not yet implemented.

## Ownership boundary

Arc owns syntax, semantics, type checking, diagnostics, typed HIR/MIR, IR
verification, native lowering contracts, runtime ABI, and conformance tests.
External low-level tools may be used behind those contracts. Python may host
the bootstrap implementation and test oracle only; it may never become a
required Arc application runtime or a high-level translation target.

## Measurable bootstrap exit criteria

The project may end the bootstrap exception only after all of these are
recorded and pass:

1. Every Python component is listed in the dependency register.
2. Arc-written replacements compile under the bootstrap compiler and pass the
   shared component tests.
3. The Arc-written compiler can compile the supported compiler source tree.
4. Two successive self-compilation generations agree under the declared
   deterministic/artifact-equivalence criteria.
5. A clean build no longer requires the Python compiler source implementation.
6. Native target, runtime, conformance, safety, and release evidence is
   published with the narrowest supported self-hosting status.
