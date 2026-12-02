<!-- SPDX-License-Identifier: Apache-2.0 -->

# Global Task 90 — identifiers and case-sensitive keyword recognition

Status: verified

## Exact authoritative definition

`Arc.md:8054` defines Global Task 90 as:

> Implement identifiers and case-sensitive keyword recognition.

This record limits the task to recognizing the frozen Arc 0.1 identifier and
keyword categories. Numeric literal behavior remains Task 91 scope; Unicode
identifier policy, inventories, and naming conventions remain frozen by the
earlier Task 35 policy.

## Implementation

`compiler/stage0/arc0/lexer.py` implements the public lexical boundary:

- `IDENT_START_RE` accepts an ASCII letter or underscore as an identifier start.
- `IDENT_CONT_RE` accepts ASCII letters, digits, and underscores after the
  first character.
- `_scan_identifier()` consumes the complete valid spelling, preserves the
  exact lexeme/value, and emits `KEYWORD` only when the complete spelling is in
  the centralized, case-sensitive `KEYWORDS` inventory; otherwise it emits
  `IDENT`.
- `RESERVED_WORDS` and `CONTEXTUAL_KEYWORDS` remain distinct inventories, with
  their union used for lexical keyword classification.
- The existing cursor path preserves token line, column, character offset, and
  byte-offset spans.

The normative policy is `spec/identifier-policy.md`; the token model and
scanning order are also specified in `spec/lexical-rules.md`. This task
verifies the existing implementation at its public `Lexer.tokenize()` seam and
does not rewrite parser or numeric-literal behavior.

## Test-first evidence

The first focused run of `tests.test_task_90_identifiers_keywords` was
intentionally red because the individual Task 90 record and ADR did not yet
exist. The five-test public contract covers:

1. the exact roadmap definition and authority records;
2. valid ASCII identifier starts and continuations;
3. case-sensitive identifier values and distinct spellings;
4. the complete frozen keyword inventory and case-variant behavior; and
5. line/column and character-offset spans for identifiers and keywords.

The focused suite passes 5/5. The lexical compatibility slice
(`tests.test_task_33_lexical_policy`, `tests.test_task_35_identifier_policy`,
`tests.test_task_62_lexical_rules`, `tests.test_task_87_token_enum`,
`tests.test_task_88_whitespace_newlines`, `tests.test_task_89_comments`,
`tests.test_task_90_identifiers_keywords`, `tests.test_compiler`, and
`tests.test_ir`) passes 60/60 in 0.362 seconds. The complete local suite passes
435 tests in 112.568 seconds with `OK` and one environment-owned skip.
Documentation links pass `checked=187 local_links=53 errors=0`; the Stage 0
manifest remains `bootstrap_compiler` with `native_output=false`; toolchain
validation remains valid with native status `blocked`; compileall,
generated-audit, project-board, and `git diff --check` pass. The final public
remote-clone reproduction at verified-state commit
`498627ffa960993fed07cf71175495f5974d2fc0` passes 131/131 checks with a clean
clone/tree, 435 tests in 55.501 seconds with two expected skips,
`documentation_links: checked=187 local_links=53 errors=0`, and zero failures.

## Verification boundary

Task 90 does not claim numeric, string, operator, semicolon, parser,
native-code-generation, permanent-Python, reference-evaluator/compiler, or
self-hosting completion. Python remains the temporary Stage 0 bootstrap and the
reference evaluator remains separate from compiler/native compilation.

## Verification status

The record is `verified`. The focused suite, lexical compatibility slice,
complete suite, generated audit, documentation checks, clean-clone
reproduction, and synchronized project records all pass. The pre-promotion
commit `ab968799c2be608928542b4143dc2bace643fc80` passed 131/131 checks from a
clean public clone, and the final synchronized-record promotion commit
`498627ffa960993fed07cf71175495f5974d2fc0` independently passes 131/131
checks from a clean public clone/tree, 435 tests in 55.501 seconds with two
expected skips, `documentation_links: checked=187 local_links=53 errors=0`,
and zero failed checks. Task 91 is the next global task and has not started.
