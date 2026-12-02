<!-- SPDX-License-Identifier: Apache-2.0 -->

# ADR 0035: Global Task 92 strings and escapes

Status: verified

Decision status: Accepted and verified.

Authority: Global Task 92 at `Arc.md:8056`:

> Implement string literals, escape sequences, invalid escape diagnostics, and unterminated-string diagnostics.

## Decision

Use the frozen Global Task 36 string policy at the existing public
`Lexer.tokenize()` seam. Normal strings decode the closed simple escape set and
Unicode scalar escapes; raw strings preserve their contents and disable
interpolation; malformed/non-scalar escapes use `ARC103`/`ARC104`; and
newline/EOF termination uses `ARC102`/`ARC105`.

This decision preserves the existing string token value, lexeme, interpolation
mode, and source-span contract. It does not expand the authoritative syntax or
move interpolation evaluation into the lexer. Python remains temporary Stage
0, the reference evaluator remains a separate semantic oracle, and native
compilation/self-hosting are not claimed.

## Evidence

- `compiler/stage0/arc0/lexer.py`
- `compiler/stage0/arc0/tokens.py`
- `spec/string-policy.md`
- `docs/task-036-string-and-unicode-policy.md`
- `docs/task-092-string-literals.md`
- `tests/test_task_36_string_policy.py`
- `tests/test_task_92_string_literals.py`

The first Task 92-focused run was red because the individual authority record
was absent. After adding the record, the focused suite passes 6/6. The string
compatibility slice passes 39/39 in 0.343 seconds, and the complete local suite
passes 447 tests in 113.083 seconds with `OK` and one environment-owned skip.
The generated audit, project board, documentation links (`191/53/0`),
toolchain lock, manifest, compileall, roadmap-audit suite, and `git diff
--check` gates pass; native output remains honestly blocked on this host. The
pre-promotion public clone at `3ffbaf5bcbfd57803da4a749f3ec41da7ae9fde2`
passes 133/133 checks with a clean clone/tree, 447 tests in 56.072 seconds with
two expected skips, documentation links `checked=191 local_links=53 errors=0`,
and zero failures. The final synchronized promotion commit
`2394441dd92d6b0a6015b1abb6c748ecf5a16d3c` independently passes 133/133
checks from a fresh public clone/tree, with 447 tests in 55.653 seconds with
two expected skips, documentation links `checked=191 local_links=53 errors=0`,
and zero failures. Task 93 is the next global task and has not started.
