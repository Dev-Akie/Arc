# ADR 0001: Stage 0 bootstrap strategy

Status: Accepted for the first implementation slice

## Decision

Use Python 3.13.17 as the temporary Stage 0 compiler implementation language. Stage 0 reads Arc source directly and owns the lexer, parser, diagnostics, semantic checks, type checks, and reference evaluator. It must not translate Arc source into Python or any other high-level source language.

## Reason

Python is already available on the development host, while the Rust/C/C++ toolchains named by the roadmap are not. This keeps the first verified compiler slice runnable without an installation step and preserves the bootstrap boundary described by Part XXX.

## Consequences

The Stage 0 tool is not the final Arc compiler and does not prove native compilation or self-hosting. The next bootstrap decision is to add an Arc-owned IR and an x86-64 Linux backend when a target toolchain and test environment are available.
