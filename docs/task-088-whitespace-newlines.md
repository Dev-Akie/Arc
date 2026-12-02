<!-- SPDX-License-Identifier: Apache-2.0 -->

# Global Task 88 — whitespace and newline scanning

Status: verified

## Exact authoritative definition

`Arc.md:8052` defines Global Task 88 as:

> Implement whitespace and newline scanning while preserving source positions.

The exact requirement is limited to whitespace/newline scanning and the
observable source positions of the next token and EOF. It does not advance
Task 89 comment scanning or any later lexical task.

## Implementation boundary

`compiler/stage0/arc0/lexer.py` now has an explicit `_scan_whitespace()`
boundary. It consumes one contiguous run of Arc 0.1 whitespace: space, tab,
and canonical LF. Every character is consumed through the existing cursor
advance logic, so LF increments the one-based line and resets the column to
one, while spaces/tabs advance the source-character column by one. No
whitespace token is emitted.

The canonical source loader remains the newline authority: it accepts LF and
CRLF, normalizes CRLF to LF before lexing, and rejects bare CR with `ARC005`.
Task 88 therefore does not add a second newline policy to the lexer. The
reference evaluator remains separate from compiler/native compilation; Python
remains the temporary Stage 0 bootstrap; native output and Arc self-hosting
are not claimed.

## Test-first evidence

The initial focused run was intentionally red: four tests ran and the
authority-record assertion failed because this task record and ADR did not yet
exist. The public-seam suite `tests/test_task_88_whitespace_newlines.py`
covers:

- exact roadmap/record/ADR authority and status vocabulary;
- spaces, tabs, blank LF lines, and the absence of whitespace tokens;
- line/column and character-offset preservation for tokens after whitespace;
- CRLF normalization through `load_source_file` before lexing; and
- EOF position after trailing spaces, tabs, and blank lines.

## Verification status

The focused Task 88 suite passes 4/4; the compatibility slice passes 30/30;
the complete local suite passes 425 tests in 515.192 seconds with `OK`; the
generated audit emits 770 records; documentation links pass
`checked=183 local_links=53 errors=0`; the Stage 0 manifest remains
`status=bootstrap_compiler` with `native_output=false`; toolchain validation
remains valid with native status `blocked`; compileall and `git diff --check`
pass. The public clean-clone gate passed at the implementation revision; the
verified-state promotion commit is
`0a14dfe059cab5483b20f29bf19901a0b37bb2b7`.

The final public reproduction at that exact revision reported
`all_checks_passed=true`, `clone_mode=remote_git_clone`,
`clean_git_clone=true`, `clean_tree_after_checks=true`, and 129/129 checks
with zero failures. Its complete suite passed 425 tests in 56.613 seconds
with two expected skips; its generated audit emitted 770 records; and its
documentation links passed `checked=183 local_links=53 errors=0`. Task 88 is
verified for the whitespace/newline and source-position boundary only; Task 89
has not started.
