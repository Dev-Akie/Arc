<!-- SPDX-License-Identifier: Apache-2.0 -->

# Global Task 97 — positive lexical tests

Status: verified

## Exact authoritative definition

`Arc.md:8061` defines Global Task 97 as:

> Implement tests for keywords, identifiers, case sensitivity, numbers, strings, comments, operators, and semicolons.

This record establishes a positive lexer corpus at the public Stage 0 lexer
seam. It does not redefine Arc syntax or the type system, and it does not
start Global Task 98's malformed-character, malformed-literal, malformed-
comment, or invalid-escape tests.

## Corpus and coverage

`docs/task-097-lexical-positive-tests.json` is the machine-readable manifest
for seven checked-in `.Arc` fixtures under
`tests/golden/lexical_positive/`:

- `keywords.Arc` covers every frozen `KEYWORDS` spelling;
- `identifiers.Arc` covers valid ASCII identifier forms and distinct case
  spellings, including keyword case variants as identifiers;
- `numbers.Arc` covers decimal, binary, octal, hexadecimal, separators,
  floating-point forms, exponents, and every approved numeric suffix;
- `strings.Arc` covers normal escape decoding, raw text, interpolation text,
  Unicode characters, and character escapes;
- `comments.Arc` covers ordinary line/block comments, documentation comments,
  line spanning, and an end-of-file line comment;
- `operators.Arc` covers every selected symbolic Arc 0.1 operator plus `and`
  and `or`; and
- `semicolons.Arc` covers separated and adjacent semicolon tokens.

## Test-first evidence

The initial Task 97 run was intentionally red: the new positive-corpus test
file existed before its authority record, manifest, and fixtures, so the
focused command ran 9 tests and failed with `failures=1, errors=8` because of
the missing-artifact errors. After the manifest, record, and seven fixtures
were added, the focused green run passed 9/9.

`tests/test_task_97_lexical_positive.py` discovers the manifest cases, rejects
diagnostics and `INVALID_NUMBER` tokens, requires a single EOF, and asserts
category-specific token kinds, lexemes, decoded values, numeric bases/suffixes,
case distinctions, documentation-comment retention, every selected operator,
and adjacent semicolon behavior.

## Verification boundary

Task 97 is positive lexical coverage only. It does not claim malformed-input
coverage in Task 98, arbitrary-byte/Unicode fuzzing in Task 99, the `tokens`
CLI in Task 100, complete corpus determinism in Task 101, parser completion,
native output, permanent Python, reference-evaluator/compiler equivalence, or
Arc self-hosting. Python remains the temporary Stage 0 bootstrap and the
reference evaluator remains separate from compiler/native compilation.

## Verification performed

- Focused positive lexical contract: `9/9` passed.
- Lexical/compiler compatibility slice (Tasks 87–97 plus compiler/IR
  contracts): `80/80` passed in `0.558s`.
- Generated task audit: `770` individual records; roadmap audit: `4/4`
  passed in `42.384s`.
- Project board: `64` phases and `860` task cards regenerated; board plus
  Task 97 checks: `14/14` passed.
- Documentation links: `checked=201 local_links=53 errors=0`.
- Toolchain lock: valid; native status remains honestly `blocked` because the
  Windows host has no verified x86-64 Linux/ELF assembler-linker path.
- Compileall and `git diff --check`: passed; Git emitted only its normal
  working-copy LF-to-CRLF warnings.
- Contributor-gated complete suite: `474` tests passed in `140.441s`, with
  one expected environment-owned skip and zero failures.
- Final promotion-state local rerun: `474` tests passed in `115.687s`, with
  one expected environment-owned skip and zero failures.
- The public `Dev-Akie/Arc` remote-clone gate at implementation commit
  `06fb1bcacf07f84e62f268c696f22715529ecae4` reports
  `all_checks_passed=true`, `check_count=138`,
  `clone_mode=remote_git_clone`, `clean_git_clone=true`,
  `clean_tree_after_checks=true`, the complete remote suite `474` tests in
  `58.197s` with two expected skips, Task 97 focused `9/9`, and
  documentation `checked=201 local_links=53 errors=0`.
- Verified-state commit `1b8ddc5e2293c4fecbaf0f90592646b4e00b376c` is pushed.
  Its final independent public remote-clone gate reports
  `all_checks_passed=true`, `check_count=138`, clean clone/tree, the complete
  remote suite `474` tests in `58.665s` with two expected skips, Task 97
  focused `9/9`, a passing generated 770-record audit, and documentation
  `checked=201 local_links=53 errors=0`.

## Verification status

Task 97 is `verified`: the focused positive corpus, compatibility and complete
repository suites, generated audit and project board, documentation/toolchain/
manifest/compileall/diff gates, implementation commit/push, and independent
public remote-clone reproduction all pass. This verification is limited to
positive lexical coverage; Task 98 must remain a separate later task.
