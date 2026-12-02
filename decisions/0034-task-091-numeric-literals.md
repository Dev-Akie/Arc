<!-- SPDX-License-Identifier: Apache-2.0 -->

# ADR 0034: Global Task 91 numeric literals

Status: verified

Decision status: Accepted and verified.

Authority: Global Task 91 at `Arc.md:8055`:

> Implement numeric literals: decimal integers, other approved bases, floating-point numbers, exponents, and suffixes.

## Decision

Use the frozen Global Task 37 numeric-literal policy at the existing public
`Lexer.tokenize()` seam. The lexer recognizes decimal, binary, octal, and
hexadecimal integers; decimal floating-point forms; exponents; digit
separators; and the frozen integer/floating suffix inventory. It preserves
lexemes, decoded values, base metadata, suffix metadata, and source spans, and
reports malformed complete candidates using the stable `ARC109`/`ARC110`
diagnostic boundary.

This decision does not expand the authoritative syntax or move fixed-width
type semantics into the lexer. Stage 0's supported default/i64/f64 execution
and the explicit unsupported-suffix boundary remain the existing Task 37/65
contract. Python remains temporary Stage 0, the reference evaluator remains a
separate semantic oracle, and native compilation/self-hosting are not claimed.

## Evidence

- `compiler/stage0/arc0/lexer.py`
- `compiler/stage0/arc0/tokens.py`
- `spec/numeric-literal-policy.md`
- `docs/task-037-numeric-literal-policy.md`
- `docs/task-091-numeric-literals.md`
- `tests/test_task_37_numeric_policy.py`
- `tests/test_task_91_numeric_literals.py`

The first Task 91-focused run was red because the individual authority record
was absent; after adding the record and correcting an independent worked-value
expectation, the focused suite passes 6/6. The numeric compatibility slice
passes 41/41 in 0.341 seconds, and the complete local suite passes 441 tests in
113.720 seconds with `OK` and one environment-owned skip. Full synchronized
status, commit/push, and public remote-parity verification remain pending. The
generated audit, project board, documentation links (`189/53/0`), toolchain
lock, manifest, compileall, roadmap-audit suite, and `git diff --check` gates
pass; native output remains honestly blocked on this host. The pre-promotion
public clone at `d79429c2f4139afc5a013e8c5cbdfc0a6cbc6e09` passes 132/132
checks with a clean clone/tree, 441 tests in 55.745 seconds with two expected
skips, documentation links `checked=189 local_links=53 errors=0`, and zero
failures. The final synchronized promotion commit
`de8ec3f3672e1736f5872cec877ffe552b277c50` independently passes 132/132
checks from a fresh public clone/tree, with 441 tests in 55.468 seconds with
two expected skips, documentation links `checked=189 local_links=53 errors=0`,
and zero failures. Task 92 is the next global task and has not started.
