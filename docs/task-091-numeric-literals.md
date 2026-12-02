<!-- SPDX-License-Identifier: Apache-2.0 -->

# Global Task 91 — numeric literals

Status: verified

## Exact authoritative definition

`Arc.md:8055` defines Global Task 91 as:

> Implement numeric literals: decimal integers, other approved bases, floating-point numbers, exponents, and suffixes.

This record verifies the lexer boundary for the numeric forms frozen by Global
Task 37. It does not redefine the authoritative syntax or claim the later
fixed-width type-system, native arithmetic, or self-hosting work is complete.

## Implementation

The existing Stage 0 lexer in `compiler/stage0/arc0/lexer.py` implements the
public `Lexer.tokenize()` seam for this task:

- decimal integers, including unprefixed leading-zero decimal spellings;
- binary (`0b`/`0B`), octal (`0o`/`0O`), and hexadecimal (`0x`/`0X`) integers;
- digit separators only between digits in the same run;
- decimal floating-point forms with a leading or trailing decimal point;
- `e`/`E` exponents with optional signs;
- the frozen integer and floating suffix inventory, retained as token metadata;
- complete-candidate validation so malformed bases, separators, exponents, and
  incompatible/unknown suffixes cannot silently split into valid-looking
  tokens; and
- numeric base, suffix, value, lexeme, and source-span preservation for later
  parser, formatter, checker, and typed-compiler stages.

The normative source is `spec/numeric-literal-policy.md`, which is the
implementation-facing extract of the authoritative Task 37 policy. Existing
Task 37 tests cover range and Stage 0 checker boundaries; this Task 91 record
focuses on the lexical implementation itself.

## Test-first evidence

The first Task 91-focused run was intentionally red because this individual
record did not yet exist. The independent expected value for
`1_000.25_0e-3` was corrected before implementation verification: the value is
`1.00025`, not `0.00100025`. After the record was added, the focused suite
`tests.test_task_91_numeric_literals` passed 6/6.

The six-test public contract covers:

1. the exact roadmap definition, Task 37 numeric policy, and this authority
   record;
2. decimal integers, explicit binary/octal/hexadecimal bases, and separators;
3. decimal floating forms, exponents, and decimal separators;
4. every frozen integer/floating suffix and numeric metadata preservation;
5. unary-sign separation from the numeric token; and
6. malformed-candidate atomicity plus stable `ARC109`/`ARC110` diagnostics.

Task 37's existing focused suite remains a regression oracle for evaluator,
checker, formatter, range, and default/suffix boundaries. The numeric
compatibility slice (`tests.test_task_37_numeric_policy`,
`tests.test_task_90_identifiers_keywords`,
`tests.test_task_91_numeric_literals`, `tests.test_compiler`, and
`tests.test_ir`) passes 41/41 in 0.341 seconds. The complete local suite passes
441 tests in 113.720 seconds with `OK` and one environment-owned skip. Numeric
behavior is tested through `Lexer.tokenize()` and the separate
Stage 0/reference-evaluator pipeline; this is not a claim that interpretation
is native compilation.

The generated 770-record audit and 64-phase/860-task project board pass. The
documentation-link gate passes `checked=189 local_links=53 errors=0`; toolchain
lock validation is valid with native status `blocked`; the deterministic Stage
0 manifest remains `bootstrap_compiler` with `native_output=false`; compileall,
the roadmap-audit suite, and `git diff --check` pass. The pre-promotion public
remote clone at `d79429c2f4139afc5a013e8c5cbdfc0a6cbc6e09` passes 132/132
checks with a clean clone/tree, 441 tests in 55.745 seconds with two expected
skips, documentation links `checked=189 local_links=53 errors=0`, and zero
failures. The final synchronized promotion commit
`de8ec3f3672e1736f5872cec877ffe552b277c50` independently passes 132/132
checks from a fresh public clone/tree, with 441 tests in 55.468 seconds with
two expected skips, documentation links `checked=189 local_links=53 errors=0`,
and zero failures.

## Verification boundary

Task 91 does not claim string literals, escapes, punctuation, operators,
parser completion, native code generation, permanent Python, evaluator/native
equivalence, or Arc self-hosting. Python remains the temporary Stage 0
bootstrap, the reference evaluator remains separate from compiler/native
compilation, and the authoritative numeric policy remains owned by Task 37.

## Verification status

The record is `verified`. The focused and numeric compatibility suites,
complete repository suite, generated audit, project board,
documentation/toolchain/manifest/compileall gates, synchronized project
records, clean commit/push, and independent public remote-clone reproduction
all pass. Task 92 is the next global task and has not started.
