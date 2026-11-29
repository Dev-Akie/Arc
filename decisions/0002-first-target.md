# ADR 0002: First native target

Status: Accepted as a future target; not yet implemented

## Decision

The first native target remains x86-64 Linux using ELF and the System V AMD64 ABI, as required by the supplied roadmap.

## Current host constraint

The active host is Windows. No Rust, C/C++, Linux/WSL, assembler, or linker toolchain suitable for the target was found during the initial environment check. The current implementation therefore stops at the reference evaluator and does not claim a native executable.

## Exit evidence required

A future native milestone must compile `examples/hello/Main.Arc`, run the resulting executable, print `Hello, Arc!`, return exit code `0`, and compare native results against the evaluator corpus.
