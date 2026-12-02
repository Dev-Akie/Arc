<!-- SPDX-License-Identifier: Apache-2.0 -->

# ADR 0033: Global Task 90 identifiers and keywords

Status: verified

Decision status: Accepted and verified.

Authority: Global Task 90 at `Arc.md:8054`:

> Implement identifiers and case-sensitive keyword recognition.

## Decision

Use the frozen Arc 0.1 ASCII identifier policy. A valid identifier begins with
`[A-Za-z_]` and continues with `[A-Za-z0-9_]*`. Compare the complete spelling
case-sensitively against the centralized reserved/contextual keyword
inventories; emit a `KEYWORD` token for an exact match and an `IDENT` token for
all other valid spellings. Preserve the source spelling and source span.

This decision reuses the existing Stage 0 lexer implementation and does not
expand the authoritative syntax. Numeric literal recognition remains Task 91
scope. Python remains temporary Stage 0, the reference evaluator remains a
separate semantic oracle, and native compilation/self-hosting are not claimed.

## Evidence

- `compiler/stage0/arc0/lexer.py`
- `spec/identifier-policy.md`
- `spec/lexical-rules.md`
- `docs/task-090-identifiers-keywords.md`
- `tests/test_task_90_identifiers_keywords.py`
- `tests/test_task_35_identifier_policy.py`
- `tests/test_task_87_token_enum.py`

The first Task 90-focused run was red because the individual authority record
and ADR were absent. The focused suite passes 5/5, and the lexical
compatibility slice passes 60/60 in 0.362 seconds; the complete local suite
passes 435 tests in 112.568 seconds with `OK` and one environment-owned skip;
documentation links pass `checked=187 local_links=53 errors=0`; and the
toolchain, manifest, compileall, audit, board, and diff gates pass. The
pre-promotion public remote clone at
`ab968799c2be608928542b4143dc2bace643fc80` passes 131/131 checks with a clean
clone/tree, 435 tests in 55.749 seconds with two expected skips,
`documentation_links: checked=187 local_links=53 errors=0`, and zero failures.
The final synchronized-record promotion commit is
`498627ffa960993fed07cf71175495f5974d2fc0`. A fresh public remote clone of
that exact revision passes 131/131 checks with a clean clone/tree, 435 tests in
55.501 seconds with two expected skips, `documentation_links: checked=187
local_links=53 errors=0`, and zero failures. Task 91 is the next global task
and has not started.
