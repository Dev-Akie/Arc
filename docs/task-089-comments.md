<!-- SPDX-License-Identifier: Apache-2.0 -->

# Global Task 89 — single-line and block comments

Status: verified

## Exact authoritative definition

`Arc.md:8053` defines Global Task 89 as:

> Implement single-line comments and block comments, including unterminated-comment diagnostics.

This record preserves that exact wording and limits the task to ordinary
single-line (`//`) and block (`/* ... */`) comment scanning plus the required
unterminated-block diagnostic. Documentation-comment retention and attachment
remain governed by the earlier frozen policy; this task does not claim later
documentation tooling.

## Implementation

The existing Stage 0 lexer implements the requirement in
`compiler/stage0/arc0/lexer.py`:

- `Lexer.tokenize()` checks `///`, `//`, and `/*` before ordinary tokens, so
  comment delimiters are recognized at the lexical boundary.
- `_skip_line_comment()` advances through every character up to, but not
  including, LF, and also handles a comment that reaches EOF.
- `_skip_block_comment()` advances through the first later `*/`. It does not
  nest an inner `/*`; if EOF arrives first it emits `ARC101` at the opening
  delimiter and leaves the lexer at EOF.
- Literal scanners run after comment dispatch, so `//` and `/* ... */` inside
  string and character literals remain literal content.
- Every cursor advance uses the existing source-position accounting, preserving
  line, column, character offset, byte offset, and diagnostic span behavior.

The normative behavior is frozen in `spec/comment-policy.md` and summarized in
`spec/lexical-rules.md`. The prior policy implementation and tests are retained;
this task adds an individual public verification seam rather than rewriting
working comment code.

## Test-first evidence

The first focused run of `tests.test_task_89_comments` was intentionally red:
the new public test file existed but the Task 89 record and ADR did not yet
exist, and the initial test expectation exposed a test-coordinate typo. The
coordinate was corrected; the authority assertion remains the gate until the
records are present.

The focused tests cover:

1. the exact roadmap definition and authority records;
2. single-line comments ending at LF and EOF, including the next token's
   source position;
3. multiline block comments, first-delimiter closure, and non-nesting
   behavior;
4. comment-looking text inside string and character literals; and
5. `ARC101` for an unterminated block comment, with the opening span and EOF
   endpoint verified.

The focused suite passes 5/5. The lexical compatibility slice
(`tests.test_task_33_lexical_policy`, `tests.test_task_62_lexical_rules`,
`tests.test_task_87_token_enum`, `tests.test_task_88_whitespace_newlines`,
`tests.test_task_89_comments`, `tests.test_compiler`, and `tests.test_ir`)
passes 47/47 in 0.355 seconds. The complete local suite passes 430 tests in
111.966 seconds with `OK` and one environment-owned skip. The generated
770-record audit and project board generation pass. The independent public
remote-clone gate at verified-state revision
`4cb255daf75fc025914d623f938935885235ac89` reports
`all_checks_passed=true`, `remote_git_clone`, clean clone/tree, 130/130 checks,
a complete suite of 430 tests in 55.456 seconds with two expected skips,
documentation links `checked=185 local_links=53 errors=0`, and zero failed
checks. A documentation-only finalization commit records the synchronized
evidence after this verified-state gate.

## Verification boundary

Task 89 does not claim identifier, numeric, string-escape, operator, parser,
native-code-generation, permanent-Python, reference-evaluator/compiler, or
self-hosting completion. Python remains the temporary Stage 0 bootstrap and the
reference evaluator remains separate from compiler/native compilation.

## Verification status

Task 89 is verified for ordinary single-line/block comment scanning and
unterminated-comment diagnostics only. Task 90 must not start until the
verified-state promotion and final evidence synchronization are committed and
pushed. The verified-state public gate used the revision above; it does not
claim hosted CI success because GitHub reported the expected direct-push rule
and `stage0` status-check bypass.
