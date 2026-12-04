# Decision 0054 — Task 112 conditional parser verification

**Date:** 2026-12-04
**Global task:** 112 — “Implement `if`, `else if`, and `else` parsing, including nested conditionals.”
**Status:** Task 112 verified against the frozen Arc 0.1 syntax on 2026-12-04.

## Context

The authoritative `spec/Arc.ebnf` and Task 52 policy define one `if`, zero or more `else if` branches, an optional final `else`, nested conditional statements, and a semicolon after the complete conditional. Before Task 112, `Parser.parse_if` and `IfStmt` represented the accepted forms, but the global task had no individual evidence record or task-specific parser contract. The first negative diagnostic case showed `else (` returned block/parse diagnostics rather than frozen `ARC224` for a malformed `else if`.

## Decision

Keep the existing parser implementation except for the minimal diagnostic correction required by the frozen Task 52 policy: when `else` is followed by `(` without the `if` keyword, report `ARC224`. Do not change the frozen syntax or duplicate Task 52's branch-evaluation, boolean-type, or scope requirements. Reject malformed delimiters and branch order according to the existing Arc grammar.

The test seam is tokenized source passed through `Parser.parse`, with the resulting AST and diagnostics as observable outputs. CI and the contributor-reproduction gate run the same focused contract. Verification requires post-fix complete repository checks and an independent clean public clone. Both passed; the report is `docs/task-112-public-clone-report.json` at implementation commit `606ed66516f1ee9ea5432f633925bda5fa0b0989`.

## Consequences

- Task 112 is verified for conditional parsing and AST construction only.
- The parser code change is limited to reporting the already-frozen `ARC224`; the accepted grammar is unchanged.
- This does not claim evaluator behavior as native compilation, permanent Python, or Arc self-hosting.

Python remains the temporary Stage 0 bootstrap; the reference evaluator remains separate from compiler/native compilation; Arc self-hosting remains the long-term objective.
