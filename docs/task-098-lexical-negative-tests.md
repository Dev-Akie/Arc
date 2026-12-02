<!-- SPDX-License-Identifier: Apache-2.0 -->

# Global Task 98 — negative lexical tests

Status: verified

## Exact authoritative definition

Arc.md:8062 defines Global Task 98 as:

> Implement negative tests for malformed characters, literals, comments, and invalid escape sequences.

This record establishes a manifest-driven negative lexer corpus. It does not
change the authoritative Arc syntax or type-system specifications and does not
start Global Task 99 fuzzing or Global Task 101 whole-corpus determinism.

## Corpus and coverage

docs/task-098-lexical-negative-tests.json defines 17 isolated Arc fixtures
under tests/golden/lexical_negative:

- malformed_characters covers unsupported ASCII and non-ASCII source
  characters with ARC100;
- malformed_literals covers malformed bases and suffixes (ARC109 and ARC110),
  unterminated strings (ARC105), invalid character cardinality (ARC107), and
  empty interpolation (ARC108);
- malformed_comments covers two unterminated block-comment spellings with
  ARC101; and
- invalid_escape_sequences covers unknown simple escapes (ARC104) and
  malformed/non-scalar Unicode escapes (ARC103) in strings and characters.

Every case is required to produce the manifest's exact lexical diagnostic
sequence, a single EOF token, the manifest's expected source start, and stable
message fragments. The unterminated string fixture intentionally records the
ordered ARC102 newline and ARC105 unterminated-string recovery diagnostics.

## Test-first evidence

The initial Task 98 run was intentionally red: the dedicated test existed
before the authority record, manifest, and fixtures, so
python -m unittest tests.test_task_98_lexical_negative -q ran 5 tests and
failed because the Task 98 record was missing. After adding the manifest,
record, and 17 fixtures, the focused green contract passes 5/5 and validates
the exact diagnostic sequences, lexical category, source starts, and EOF
behavior.

## Verification boundary

This is negative testing of the temporary Python Stage 0 lexer only. It is not native compilation and does not describe interpretation as native compilation;
it does not claim native output and does not make Python permanent. The reference evaluator remains
separate from compiler/native compilation. Task 99 arbitrary-byte/Unicode
fuzzing, Task 100 token inspection, and Task 101 full-corpus determinism remain
separate roadmap tasks.

## Verification status

Task 98 is verified: the focused negative corpus, lexical compatibility and
complete repository suites, generated audit and project board,
documentation/toolchain/compileall/diff gates, synchronized records,
implementation commit/push, and independent public remote-clone reproduction
all pass. Task 99 remains a separate later task.

## Verification performed

- Focused negative lexical contract: 5/5 passed.
- Lexical/compiler compatibility slice (Tasks 87–98 plus compiler/IR
  contracts): 85/85 passed in 0.385s.
- Generated task audit: 770 individual records; roadmap/board checks: 14/14
  passed in 43.018s; the board regenerates 64 phases and 860 task cards.
- Documentation links: checked=203 local_links=53 errors=0.
- Toolchain lock: valid; native status remains honestly blocked because the
  Windows host has no verified x86-64 Linux/ELF assembler-linker path.
- Compileall and git diff --check passed; Git emitted only normal working-copy
  LF-to-CRLF warnings.
- Contributor-gated complete suite: 479 tests passed in 135.656s with one
  expected environment-owned skip and zero failures.
- The public Dev-Akie/Arc remote-clone gate at implementation commit
  bea050c07c9e8e11745f7f73c5e0a3ab28870474 reports
  all_checks_passed=true, check_count=139, clone_mode=remote_git_clone,
  clean_git_clone=true, clean_tree_after_checks=true, the complete remote
  suite 479 tests in 66.001s with two expected skips, Task 98 focused 5/5,
  a passing generated 770-record audit, and documentation
  checked=203 local_links=53 errors=0.
- Verified-state commit 4f6730c7a1a0ce27aeb377f0b1bc27924a1680ca is pushed.
  Its final independent public remote-clone gate reports
  all_checks_passed=true, check_count=139, clone_mode=remote_git_clone,
  clean_git_clone=true, clean_tree_after_checks=true, the complete remote
  suite 479 tests in 60.478s with two expected skips, Task 98 focused 5/5,
  a passing generated 770-record audit, and documentation
  checked=203 local_links=53 errors=0.

The implementation and verified-state commits are publicly reproduced; Task 99
is now the next global task and has not started.
