# Decision 0059 — Task 117 AST debug output

**Task:** 117 — “Implement AST pretty-print/debug output.”

**Status:** `implemented_not_verified`

## Decision

Keep the canonical AST as the existing dataclass tree. Use `ast_to_data` as the serialization boundary and the existing `ast` CLI command for human-readable debug output. The representation uses explicit node names, nested JSON values, sorted keys, and two-space indentation; source spans are excluded to avoid embedding source identity/position metadata into this structural debug view. Do not conflate this debug output with formatting Arc source code.

The implementation already exists in `compiler/stage0/arc0/ast.py` and `compiler/stage0/arc0/cli.py`. Preserve it and add a direct behavioral contract plus CI, contributor-reproduction, generated-audit, and project-board verification. A production-code change is warranted only if a contract test exposes a concrete defect.

## Evidence required

- Exact Task 117 definition from `Arc.md:8090`.
- Direct tests covering all registered AST node kinds, nested collections, span omission, stable readable JSON, and CLI output on valid Arc input.
- Focused task contract registered in CI and contributor clean-clone reproduction.
- Full suite, generated 770-task audit and 860-task board, documentation, Stage 0, toolchain-lock, compileall, and diff checks.
- Independent public clone at the exact implementation revision, followed by synchronized verified-state records and confirmed public `main`.

## Current evidence

The six initial behavior tests pass against existing production code. The complete focused suite passes 9/9; related Task102/103 AST/compiler/CLI regressions pass 25/25; and the full local suite passes 629 tests in 601.476 seconds (`OK`, zero skips). Independent public clone of `805017e4eb4b3bc5489cfa7e15965d1d8814f9ad` passed 158/158 checks, with a clean clone/tree, Task117 focused 9/9, and remote suite 629 tests in 68.992 seconds (`OK`, two expected nested-gate skips). Docs, Stage0, toolchain lock, compileall, audit/board, and diff checks pass. GitHub reported direct-push bypass of PR-only and required `stage0`; no hosted CI success is claimed. Task117 remains `implemented_not_verified` pending synchronization of these results into the final status commit and confirmation of the synchronized public head.

Python remains temporary Stage 0; reference evaluation is separate from native compilation; self-hosting is mandatory; Task 812 remains `completed_out_of_sequence`.
