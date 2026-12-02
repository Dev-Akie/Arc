<!-- SPDX-License-Identifier: Apache-2.0 -->

# ADR 0037: Global Task 94 operator tokens

Status: verified

Decision status: Accepted and verified; Global Task 94 is complete within its
selected operator-token boundary.

Authority: Global Task 94 at `Arc.md:8058`:

> Implement all arithmetic, comparison, logical, bitwise, shift, assignment, and compound-assignment tokens selected for 0.1.

## Decision

Reuse the frozen Arc 0.1 operator inventory from Task 43 and make the public
lexer emit every selected symbolic spelling as one exact token. Keep `and` and
`or` as case-sensitive keyword aliases. Add `<<` and `>>` to the existing
longest-match two-character operator path so they cannot be split into the
single-character comparison tokens `<` and `>`.

This is a lexical implementation decision. It does not silently enable the
currently deferred Stage 0 bitwise/shift parser, checker, evaluator, or
lowering behavior, and it does not expand the authoritative syntax with
`**`, `++`, `--`, `??`, `?.`, ranges, pipelines, or bitwise compound forms.
Python remains temporary Stage 0, the reference evaluator remains separate
from compiler/native compilation, and native compilation/self-hosting are not
claimed.

## Evidence

- `compiler/stage0/arc0/lexer.py`
- `compiler/stage0/arc0/tokens.py`
- `compiler/stage0/arc0/operator_policy.py`
- `spec/operator-policy.md`
- `spec/lexical-rules.md`
- `docs/task-094-operator-tokens.md`
- `tests/test_task_94_operator_tokens.py`

The test-first red run found the absent record and the split-shift behavior;
the focused green run follows the lexer change and verifies all five public
operator-token cases. The operator/lexical compatibility slice passes 54/54
in `0.630s`, and the complete contributor-gated suite passes 457 tests in
`127.040s` with one environment-owned skip. The Task 73 edition-freeze
manifest was reviewed and its lexical-policy digest updated before the suite
was rerun. The generated audit contains 770 records, the project board contains
64 phases and 860 task cards, roadmap audit passes 4/4 in 40.556 seconds,
documentation links pass `checked=195 local_links=53 errors=0`, and
toolchain/compileall/diff gates pass with native status honestly blocked.
The synchronized implementation/evidence commit and public push are
`cbd44a1b0d423d7e554e44d14c7850640c985e39`. An independent public clone at
that revision reports `all_checks_passed=true` with 135/135 checks, a clean
clone/tree, 457 tests in 56.845 seconds with two expected skips,
`checked=195 local_links=53 errors=0`, and zero failures. GitHub reported only
the configured pull-request bypass and expected `stage0` check; hosted CI
success is not claimed. Task 95 is the next globally eligible task.
