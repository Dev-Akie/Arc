<!-- SPDX-License-Identifier: Apache-2.0 -->

# Global Task 92 — string literals and escapes

Status: verified

## Exact authoritative definition

`Arc.md:8056` defines Global Task 92 as:

> Implement string literals, escape sequences, invalid escape diagnostics, and unterminated-string diagnostics.

This record verifies the string/escape lexer boundary frozen by Global Task 36.
It does not redefine the authoritative syntax or claim that later parser,
native, or self-hosting work is complete.

## Implementation

The existing Stage 0 lexer in `compiler/stage0/arc0/lexer.py` implements the
public `Lexer.tokenize()` seam for this task:

- double-quoted single-line normal strings;
- the frozen simple escapes `\\n`, `\\r`, `\\t`, `\\\\`, and `\\"`;
- Unicode scalar escapes of the form `\\u{HEX}`;
- invalid simple escapes and malformed/non-scalar Unicode escapes with stable
  `ARC104`/`ARC103` diagnostics;
- raw `r"..."` strings that preserve backslashes and braces without escape
  processing or interpolation; and
- newline and end-of-input handling with `ARC102` and `ARC105` diagnostics.

Decoded value, original lexeme, interpolation mode, and source span remain
available to the parser, formatter, checker, and separate Stage 0 reference
evaluator. The normative source is `spec/string-policy.md`, the
implementation-facing extract of the earlier Task 36 policy.

## Test-first evidence

The first Task 92-focused run was intentionally red because this individual
record did not yet exist. After the record was added, the focused suite
`tests.test_task_92_string_literals` passed 6/6.

The six-test public contract covers:

1. the exact roadmap definition, Task 36 string policy, and this authority
   record;
2. normal strings and the frozen simple/Unicode escape set;
3. raw-string preservation and disabled interpolation mode;
4. invalid simple, malformed Unicode, surrogate, and out-of-range escapes;
5. newline and EOF unterminated-string diagnostics; and
6. escaped quote/backslash token atomicity and value preservation.

Task 36's existing suite remains the regression oracle for interpolation,
Unicode scalar indexing, formatter behavior, character literals, and runtime
string bounds. The string compatibility slice (`tests.test_task_36_string_policy`,
`tests.test_task_92_string_literals`, `tests.test_compiler`, and
`tests.test_ir`) passes 39/39 in 0.343 seconds. The complete local suite passes
447 tests in 113.083 seconds with `OK` and one environment-owned skip. This
task tests the lexer through `Lexer.tokenize()` and keeps the reference
evaluator separate from native compilation.

The generated 770-record audit and 64-phase/860-task project board pass. The
documentation-link gate passes `checked=191 local_links=53 errors=0`; toolchain
lock validation is valid with native status `blocked`; the deterministic Stage
0 manifest remains `bootstrap_compiler` with `native_output=false`; compileall,
the roadmap-audit suite, and `git diff --check` pass. The pre-promotion public
remote clone at `3ffbaf5bcbfd57803da4a749f3ec41da7ae9fde2` passes 133/133
checks with a clean clone/tree, 447 tests in 56.072 seconds with two expected
skips, documentation links `checked=191 local_links=53 errors=0`, and zero
failures. The final synchronized promotion commit
`2394441dd92d6b0a6015b1abb6c748ecf5a16d3c` independently passes 133/133
checks from a fresh public clone/tree, with 447 tests in 55.653 seconds with
two expected skips, documentation links `checked=191 local_links=53 errors=0`,
and zero failures.

## Verification boundary

Task 92 does not claim character-literal completion, punctuation, operators,
parser completion, native code generation, permanent Python,
evaluator/native equivalence, or Arc self-hosting. Python remains the
temporary Stage 0 bootstrap, the reference evaluator remains separate from
compiler/native compilation, and the authoritative string policy remains
owned by Task 36.

## Verification status

The record is `verified`. The focused and string compatibility suites,
complete repository suite, generated audit, project board,
documentation/toolchain/manifest/compileall gates, synchronized project
records, clean commit/push, and independent public remote-clone reproduction
all pass. Task 93 is the next global task and has not started.
