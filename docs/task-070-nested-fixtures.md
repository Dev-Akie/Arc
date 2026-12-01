# Global Task 70 — nested language-construct fixtures

Status: verified

## Exact authoritative definition

Arc.md defines Global Task 70 at `Arc.md:8016` as:

> Create nested conditional, nested loop, switch, recursion, and scope fixtures.

This record preserves the exact definition and supplements, rather than
replaces, the authoritative policies in `docs/task-050-scope-visibility-policy.md`,
`docs/task-052-conditional-policy.md`, `docs/task-053-switch-policy.md`,
`docs/task-054-loop-policy.md`, and `docs/task-057-recursion-policy.md`.

## Fixture corpus

The dedicated `fixtures/task70/` corpus contains 25 Arc source fixtures:

| Required category | Fixtures | Coverage examples |
| --- | ---: | --- |
| Nested conditional | 5 | nested `if`, `else if`, three-level branches, conditional function scope, and nested boolean conditions |
| Nested loop | 5 | nested repeat ranges, nested `while`, nested `do while`, nested `repeat each`, and nested `break`/`continue` |
| Switch | 5 | nested switch, patterns and guards, switch inside repeat, switch/default conditional, and switch inside while |
| Recursion | 5 | factorial, Fibonacci, mutual recursion, recursion with a nested scope, and recursive countdown |
| Scope | 5 | nested shadowing, nested blocks, switch-option scope, loop shadowing, and function-parameter scope |

`docs/task-070-nested-fixtures.json` is the machine-readable manifest. For
each fixture it records the required category, exact path, reference-evaluator
output, and expected exit code. The manifest therefore tests observable
behavior rather than merely checking that source files exist.

## Verification tests

`tests/test_task_70_nested_fixtures.py` verifies the exact roadmap definition,
the manifest schema, all five required categories, 25 unique fixture paths,
the exact expected output/exit result for every fixture, and valid typed IR
after lowering. Each fixture is compiled and run through the existing separate
reference evaluator, then lowered and checked by the existing IR verifier.

The fixture checks intentionally exercise the existing policies together:
lexical child scopes, nearest-name shadowing, branch selection, switch option
matching and no fall-through, loop nesting/control, recursive frame
restoration, and the documented Stage 0 return/output behavior.

## Test-first record

The dedicated test was added before the manifest and this record. Its initial
focused run was intentionally red because the manifest and record were
missing. Before recording expected results, every fixture was run through the
current pipeline; one all-returning `else if` fixture exposed the existing
lowering rule that rejects statements after a terminator, so that fixture was
rephrased with a result binding while preserving the nested conditional
behavior.

## Verification record

Task 70 is verified against the exact definition because the complete nested
fixture corpus and all required verification gates pass:

- The focused Task 70 suite passed 3/3 in 0.029 seconds. Every one of the 25
  fixtures compiled, produced the manifest's exact reference-evaluator
  output/exit result, and lowered to IR accepted by the existing verifier.
- The complete local repository suite passed 342 tests with `OK` in 273.233
  seconds. The public contributor runner reports the two existing expected
  skips explicitly.
- The normal audit generator passed and emitted 770 individual records; the
  generated audit classifies Task 70 as `verified`, and the project board
  contains 64 phases and 860 task cards.
- The first post-promotion unmodified audit-generator attempt correctly
  exposed a stale-generated-audit ordering issue in the nested Task 30
  clean-clone check: the clone regenerated `docs/task-audit-1-770.json` and
  detected that transition as a dirty tree. A guarded regeneration deferred
  only that redundant Task 30 gate, synchronized the generated audit, and the
  subsequent unmodified generator passed. No Task 70 requirement or hosted
  evidence was weakened.
- Documentation links passed with
  `checked=147 local_links=53 errors=0`; deterministic Stage 0 validation
  reported `bootstrap_compiler` with `native_output=false`; toolchain
  validation reported `lock_valid=true` with native status `blocked`; and
  `git diff --check` passed.
- The public clean-clone gate against remote `main` revision
  `d6d2a7627f2360eeffc0a6b1a7a0d57210b509a6` passed all 126/126 recorded
  checks with `clean_git_clone=true`, `all_checks_passed=true`, and
  `clean_tree_after_checks=true`. Its nested complete suite passed 342 tests
  with `OK` and 2 expected skips in 29.604 seconds; documentation links
  remained `147/53/0`; and the generated audit contained 770 records.
- Local `HEAD`, `origin/main`, and their merge base were all
  `d6d2a7627f2360eeffc0a6b1a7a0d57210b509a6`. The push was accepted by
  GitHub with its documented protected-main administrator bypass; the
  reported pull-request and `stage0` messages describe hosted rule behavior,
  not a claim that the hosted check itself passed.
- The implementation-stage evidence is committed in
  `d6d2a7627f2360eeffc0a6b1a7a0d57210b509a6`
  (`feat: add task 70 nested language fixtures`). The synchronized
  verification-record commit is
  `f815a176496d7d299e2d623da587a6afe252a6b7`
  (`docs: verify task 70 nested fixtures`).

## Verification boundary

This corpus verifies nested source behavior through the temporary Python Stage 0
compiler pipeline, the separate reference evaluator, and the typed IR
verifier. It is not native compilation. Python remains only the temporary
Stage 0 bootstrap; the reference evaluator remains separate from
compiler/native compilation; and no evaluator/native equivalence, permanent
Python, native output, or Arc-written/self-hosted compiler claim is made.

## Honest limits

The fixtures cover the five exact Task 70 categories for the currently
implemented Stage 0 subset. They do not freeze unimplemented native runtime
behavior, replace the authoritative syntax/type specifications, or complete
later conformance, ambiguity, or self-hosting tasks.

No Task 71 work is included in this record.
