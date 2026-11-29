# ADR 0004: Stage 0 test seams

Status: Accepted for the first implementation slice

Tests observe behavior through two public seams:

1. The `arc0` command line: `tokens`, `ast`, `check`, `run`, and `fmt`.
2. The source-level compiler/evaluator API used by the CLI: parse/check/run a complete `.Arc` program and return diagnostics or captured output.

Tests do not assert private helper layout. This keeps the suite useful if the Stage 0 internals are later split into an Arc-owned IR pipeline.
