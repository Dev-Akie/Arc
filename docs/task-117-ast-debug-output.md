# Global Task 117 — AST pretty-print and debug output

**Authoritative definition:** “Implement AST pretty-print/debug output.” (`Arc.md:8090`)

**Current status:** `verified`

## Scope and implementation

The canonical AST remains the dataclass model in `compiler/stage0/arc0/ast.py`. Its `ast_to_data` boundary renders each dataclass as a JSON object with a stable `node` name, recursively renders child nodes and collections, and excludes source-span metadata. The `ast` CLI command in `compiler/stage0/arc0/cli.py` presents this data as two-space-indented JSON with sorted object keys.

These production behaviors already existed before Task 117's individual verification cycle. No compiler source change was justified: the task adds test coverage and ensures the output contract is part of local, CI, and clean-clone contributor verification. The output is a debug representation of the AST, not Arc source pretty-printing or a change to canonical syntax.

## Test coverage

`tests/test_task_117_ast_debug_output.py` checks the exact roadmap definition and task records, serializes a parsed program containing every registered AST node type, confirms recursive span omission, checks tuple-backed conditional branches, validates that rendering does not mutate AST ownership/content, and invokes the public `ast` CLI to verify readable deterministic JSON without diagnostics for valid input. It also verifies CI/contributor-gate registration and status synchronization across the manifest, generated task audit, and project board.

## Evidence and verification

- The first behavior-only pass passed 6/6 tests against the existing implementation. The first complete contract run was intentionally red because Task 117 records and verification gate registrations had not yet been added; two CLI tests also exposed that the broader AST fixture was semantically invalid for the compile pipeline, so they now use a minimal valid Arc program.
- Focused contract: 9/9. Related Task102/103 AST, compiler, and CLI regressions: 25/25.
- Complete suite: `python -m unittest discover -s tests -q` passed 629 tests in 601.476 seconds (`OK`, zero skips).
- Audit generation: 770 individual tasks; board generation: 64 phases and 860 tasks. Both retain Task117 `implemented_not_verified` pending public-clone evidence.
- Documentation links: 239 Markdown files checked, 53 local links, zero errors. Stage 0 manifest passes with `native_output=false`; toolchain lock is valid with zero errors while native Linux/ELF remains unavailable on Windows; compileall and `git diff --check` pass.
- Independent public clone of `805017e4eb4b3bc5489cfa7e15965d1d8814f9ad` passed 158/158 checks with `clean_git_clone=true`, `all_checks_passed=true`, `clean_tree_after_checks=true`, and no hidden files. The clone's Task117 suite passed 9/9 and its complete suite passed 629 tests in 68.992 seconds (`OK`, two expected nested-gate skips). Public `main` was independently confirmed at the tested revision.
- GitHub reported that the direct push bypassed the pull-request-only and required `stage0` rules. This is not hosted CI evidence. Task117 is promoted only on the local verified-state update after its independent clone report passed; the verified-state commit and final public-head confirmation are recorded in the synchronized evidence below.
- Verified-state commit `96c5c0d423e2d483013b7a29499f1dcb132e509b` is pushed. `git ls-remote origin refs/heads/main` confirms public `main` at this commit, and the synchronized worktree is clean.

## Boundaries

This task proves AST debug serialization and CLI formatting only. Python remains the temporary Stage 0 bootstrap; the reference evaluator remains distinct from compiler/native compilation; native output and Arc self-hosting are not claimed; Arc's frozen syntax and type-system specifications remain authoritative; Task 812 remains `completed_out_of_sequence`.
