# Global Task 118 — positive parser tests for every grammar production

**Authoritative definition:** “Add positive parser tests for every grammar production.” (`Arc.md:8091`)

**Current status:** `verified`

## Audit

The normative grammar at `spec/Arc.ebnf` has 88 named production definitions.
The dedicated matrix in `tests/test_task_118_positive_grammar.py` now maps all
88 productions to 93 valid positive parser examples.

## Complete positive production matrix

`tests/test_task_118_positive_grammar.py` maps every one of the 88 named
productions in `spec/Arc.ebnf` to one or more valid Arc source examples. The
matrix contains 93 examples. Every example is sent through the existing lexer
and parser and must produce no diagnostics.

The `RepeatEachStatement` cases exercise both forms frozen by verified Task
54 and encoded by the reviewed Task 61 correction:

- `repeat each item in collection { ... };`
- `repeat each (index, item) in collection { ... };`

Decision 0060's prior hold is superseded by Decision 0061. Task 61 aligned the
later EBNF artifact with Task 54's already-frozen syntax; no Arc syntax,
parser, or evaluator behavior changed.

## Verification state

- Exact Task118 definition read from `Arc.md:8091`.
- Grammar inventory and test matrix: all 88 productions mapped to 93
  positive parser examples; both repeat-each alternatives are included.
- Focused corpus passes 4/4 tests and covers all 88/88 productions with 93 positive examples. The generated audit contains 770 tasks and a 64-phase, 860-task board; it classifies Task 118 `verified` and Task 119 `partially_implemented`.
- Task118 is verified after the full suite, generated audit, documentation,
  Stage 0/toolchain, and final integrity gates passed. Task119 remains
  `partially_implemented` and is now the next global task after this commit.

## Verification plan

## Verification record — 2026-12-04

- Focused corpus: 4/4 tests, all 88/88 productions, 93 positive examples,
  including both repeat-each alternatives.
- Related Task 54/61/72/73/114 parser and grammar regression slice: 40/40.
- Complete repository suite: `python -m unittest discover -s tests -q`, 638 tests in 668.025
  seconds, `OK`.
- Audit generation: 770 tasks and 64 phases/860 tasks; Task118 verified and
  Task119 partially implemented.
- Documentation links: checked 242, local links 53, errors 0.
- Edition freeze: all 18 manifest files verified. Stage 0 reports
  `bootstrap_compiler` and `native_output=false`; toolchain lock is valid,
  while the native assembler/linker path remains blocked on this Windows host.
- Compileall and `git diff --check` passed.

The evidence proves parser acceptance coverage, not semantic execution of
every production, native compilation, or Arc self-hosting.

## Verified-state commit — 2026-12-04

Task 118 is verified and committed as `0962355ca5d297006948c3a99955fba2ad479dcc` (`test(parser): verify all grammar productions`). The worktree was clean after the commit. Task 119 is the next eligible global task; its exact definition remains at `Arc.md:8092`.