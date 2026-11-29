# ADR 0002: First native target

Status: Accepted for Task 17 selection/documentation; native target implementation remains future work

## Decision

The first native target remains x86-64 Linux using ELF and the System V AMD64 ABI, as required by the supplied roadmap.

This decision record satisfies the roadmap's Task 17 choice-and-documentation
requirement. It does not claim that Arc already emits, links, or runs a native
Linux executable; those are later native-target tasks.

## Current host constraint

The active host is Windows. No Rust, C/C++, Linux/WSL, assembler, or linker toolchain suitable for the target was found during the initial environment check. The current implementation therefore stops at the reference evaluator and does not claim a native executable.

## Consequences

The bootstrap host and the first native target remain separate decisions. The
Windows host can validate Stage 0 behavior, but it does not provide evidence
that Arc emits or runs the selected Linux/ELF target. Native-target work must
wait for a reproducible assembler, linker, runtime, and execution path.

## Exit evidence required

A future native milestone must compile `examples/hello/Main.Arc`, run the resulting executable, print `Hello, Arc!`, return exit code `0`, and compare native results against the evaluator corpus.
