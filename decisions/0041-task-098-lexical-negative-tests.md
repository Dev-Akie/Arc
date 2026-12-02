<!-- SPDX-License-Identifier: Apache-2.0 -->

# ADR 0041: Global Task 98 negative lexical corpus

Status: verified

Decision status: Accepted and verified for the Task 98 negative lexical
corpus.

Authority: Global Task 98 at Arc.md:8062:

> Implement negative tests for malformed characters, literals, comments, and invalid escape sequences.

## Decision

Use a repository-owned manifest and isolated fixtures for the four required
negative categories. Exercise the lexer directly so the contract proves
lexical diagnostics and source starts without conflating parser or type-checker
errors with malformed source text. Require the exact manifest diagnostic
sequence and one EOF token per fixture, while preserving stable error codes
and message fragments from the authoritative lexical policies. The
unterminated-string fixture records the expected ARC102 then ARC105 recovery
sequence caused by its physical newline and missing closing quote.

The corpus intentionally covers ARC100, ARC101, ARC103, ARC104, ARC105,
ARC107, ARC108, ARC109, and ARC110. It does not claim fuzzing, token-CLI,
full-corpus determinism, native compilation, permanent Python,
evaluator/compiler equivalence, or self-hosting.

## Evidence

- docs/task-098-lexical-negative-tests.json
- tests/golden/lexical_negative/
- tests/test_task_98_lexical_negative.py
- docs/task-098-lexical-negative-tests.md

The test-first red run passed through the intended missing-artifact failure.
After adding the manifest, record, and 17 fixtures, the focused contract passes
5/5. Compatibility, full-suite, synchronized-record, and public remote-clone
evidence are separated: the compatibility slice passes 85/85, the roadmap and
board checks pass 14/14, documentation links pass checked=203 local_links=53
errors=0, the toolchain lock is valid with native status blocked, compileall
and git diff --check pass, and the contributor-gated suite passes 479 tests in
135.656 seconds with one expected skip. Implementation commit
bea050c07c9e8e11745f7f73c5e0a3ab28870474 is pushed. The independent public
Dev-Akie/Arc remote-clone gate reports all_checks_passed=true, check_count=139,
clean clone/tree, 479 remote tests in 66.001s with two expected skips, Task 98
focused 5/5, a passing 770-record audit, and documentation
checked=203 local_links=53 errors=0. Task 98 is verified; Task 99 fuzzing and
Task 101 determinism remain separate and incomplete. Verified-state commit
4f6730c7a1a0ce27aeb377f0b1bc27924a1680ca is pushed, and its final public gate
reports all_checks_passed=true, check_count=139, clean clone/tree, 479 remote
tests in 60.478s with two expected skips, Task 98 focused 5/5, a passing
770-record audit, and documentation checked=203 local_links=53 errors=0.
