<!-- SPDX-License-Identifier: Apache-2.0 -->

# ADR 0032: Global Task 89 comment scanning

Status: verified

Decision status: Accepted; Global Task 89 verified.

Authority: Global Task 89 at `Arc.md:8053`:

> Implement single-line comments and block comments, including unterminated-comment diagnostics.

## Decision

Use the existing Stage 0 lexical boundary for ordinary comments. Recognize
`//` before ordinary tokens and consume through LF or EOF; recognize `/*` and
consume through the first `*/` without nesting; and report `ARC101` at the
opening delimiter when a block comment reaches EOF. Keep literal scanning after
comment dispatch so comment markers inside string and character literals are
data. Preserve source positions through the existing cursor-advance path.

This is a verification of the already implemented lexer behavior from the
earlier lexical-policy work, not a replacement of the authoritative Arc syntax
or a claim that documentation generation, native compilation, or self-hosting
exists. Python remains temporary Stage 0 and the reference evaluator remains a
separate semantic oracle.

## Evidence

- `compiler/stage0/arc0/lexer.py`
- `spec/comment-policy.md`
- `spec/lexical-rules.md`
- `docs/task-089-comments.md`
- `tests/test_task_89_comments.py`
- `tests/test_task_33_lexical_policy.py`
- `tests/test_task_62_lexical_rules.py`

The first Task 89-focused run was red because the individual authority record
and ADR were absent. The coordinate expectation was corrected before the
implementation gate. The focused suite passes 5/5; the lexical compatibility
slice passes 47/47 in 0.355 seconds; and the complete local suite passes 430
tests in 111.966 seconds with `OK` and one environment-owned skip. The public
remote-clone gate at verified-state revision
`4cb255daf75fc025914d623f938935885235ac89` passed with
`all_checks_passed=true`, 130/130 checks, a clean clone/tree, 430 tests in
55.456 seconds with two expected skips, documentation links
`checked=185 local_links=53 errors=0`, and zero failed checks. The
documentation-only finalization commit records the synchronized evidence.
