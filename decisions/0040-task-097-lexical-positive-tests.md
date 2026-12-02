<!-- SPDX-License-Identifier: Apache-2.0 -->

# ADR 0040: Global Task 97 positive lexical corpus

Status: verified

Decision status: Accepted and verified for the Task 97 positive lexical
corpus.

Authority: Global Task 97 at `Arc.md:8061`:

> Implement tests for keywords, identifiers, case sensitivity, numbers, strings, comments, operators, and semicolons.

## Decision

Use a repository-owned manifest and seven small `.Arc` fixtures rather than
silently treating the existing per-feature tests as a complete corpus. The
manifest names every required category, every fixture is discovered by the
focused test, and the test adds semantic assertions that a snapshot-only
comparison would not provide:

- every frozen keyword is recognized while case variants remain identifiers;
- numeric values preserve base and suffix metadata;
- strings and characters preserve decoded values and interpolation mode;
- ordinary comments disappear while documentation comments remain tokens;
- every selected symbolic operator and both logical word aliases are covered;
- adjacent semicolons remain separate tokens; and
- every positive fixture is diagnostic-free and ends in exactly one EOF.

This is a lexer/source-boundary test artifact. It does not claim parser,
reference-evaluator, native compiler, permanent-Python, or self-hosting work.
Python remains temporary Stage 0, and the reference evaluator remains
separate from compiler/native compilation. Global Task 98's negative corpus is
explicitly out of scope.

## Evidence

- `docs/task-097-lexical-positive-tests.json`
- `tests/golden/lexical_positive/`
- `tests/test_task_97_lexical_positive.py`
- `docs/task-097-lexical-positive-tests.md`

The first test-first run was red: the focused command ran 9 tests and failed
with `failures=1, errors=8` because the record, manifest, and fixtures did not
exist. After those artifacts were added, the focused contract passed 9/9;
the compatibility slice passed 80/80, the roadmap audit passed 4/4, the board
checks passed 14/14, documentation links passed `checked=201 local_links=53
errors=0`, the toolchain lock was valid with native status `blocked`,
compileall and `git diff --check` passed, and the contributor-gated complete
suite passed 474 tests in 140.441 seconds with one expected skip. The
final promotion-state local rerun also passed 474 tests in 115.687 seconds
with one expected skip and zero failures. The
synchronized commit/push and independent public remote-clone reproduction
are complete. Implementation commit and push:
`06fb1bcacf07f84e62f268c696f22715529ecae4`. The independent public
`Dev-Akie/Arc` remote-clone gate reports `all_checks_passed=true`,
`check_count=138`, `clean_git_clone=true`, `clean_tree_after_checks=true`,
`474` remote tests in `58.197s` with two expected skips, Task 97 focused
`9/9`, and documentation `checked=201 local_links=53 errors=0`. Task 97 is
verified-state commit `1b8ddc5e2293c4fecbaf0f90592646b4e00b376c` is also
pushed. Its final public gate reports `all_checks_passed=true`, `check_count=138`,
clean clone/tree, `474` remote tests in `58.665s` with two expected skips,
Task 97 focused `9/9`, a passing 770-record audit, and documentation
`checked=201 local_links=53 errors=0`. Task 97 is verified; Task 98
negative-input coverage remains explicitly separate and incomplete.
