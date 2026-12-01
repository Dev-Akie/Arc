# Global Task 70 — nested language-construct fixtures

Status: implemented_not_verified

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
behavior. The final focused gate is still required before promotion to
`verified`.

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
