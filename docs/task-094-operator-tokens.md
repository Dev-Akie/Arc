<!-- SPDX-License-Identifier: Apache-2.0 -->

# Global Task 94 — Arc 0.1 operator tokens

Status: verified

## Exact authoritative definition

`Arc.md:8058` defines Global Task 94 as:

> Implement all arithmetic, comparison, logical, bitwise, shift, assignment, and compound-assignment tokens selected for 0.1.

This record verifies the lexical token boundary for the selected Arc 0.1
operator vocabulary. It does not redefine the authoritative grammar or claim
that every selected operator is already supported by the temporary parser,
checker, separate reference evaluator, lowering path, native backend, or
self-hosted compiler.

## Selected token set

The authoritative Task 43 policy in `spec/operator-policy.md` selects:

- arithmetic: `+`, `-`, `*`, `/`, `%`;
- comparison: `<`, `<=`, `>`, `>=`;
- equality: `==`, `!=`;
- logical: `&&`, `||`, readable keyword aliases `and` and `or`, and unary `!`;
- bitwise: `&`, `|`, `^`, and unary `~`;
- shift: `<<` and `>>`;
- assignment: `=`; and
- compound assignment: `+=`, `-=`, `*=`, `/=`, and `%=`.

The word aliases remain case-sensitive keyword tokens. Every symbolic form is
emitted as one token whose kind and lexeme preserve the exact source spelling.
The existing conversion arrow `->` remains supported as a separate grammar
terminal. Longer operators are matched before their one-character prefixes;
in particular, `<<` and `>>` are not split into `<`/`<` or `>`/`>`.

## Implementation

`compiler/stage0/arc0/lexer.py` now includes `<<` and `>>` in
`TWO_CHAR_OPERATORS`, ahead of the one-character operator path. The existing
arithmetic, comparison, equality, logical, bitwise, assignment, compound, and
conversion spellings remain unchanged. `spec/lexical-rules.md` enumerates the
complete selected operator inventory and records the shift longest-match rule.

## Test-first evidence

The initial five-test Task 94 run was intentionally red: the authority record
did not yet exist, and the lexer split `<<` and `>>` into two comparison
tokens. After adding the operator set to the lexer and creating this record,
`tests.test_task_94_operator_tokens` passes all five tests. The focused
contract covers the exact roadmap boundary, every selected symbolic spelling,
case-sensitive `and`/`or` aliases, longest-match behavior for shifts and
compound operators, and operator characters inside literal/comment seams.

## Verification boundary

Task 94 does not claim operator type-checking, bitwise or shift evaluation,
operator precedence implementation, parser completion, source-span mapping,
native code generation, permanent Python, evaluator/compiler equivalence, or
Arc self-hosting. Python remains the temporary Stage 0 bootstrap and the
reference evaluator remains separate from compiler/native compilation.

## Verification status

Task 94 is `Status: verified`. The focused and operator compatibility suites,
complete repository suite, generated audit, project board,
documentation/toolchain/manifest/compileall gates, synchronized project
records, clean commit/push, and independent public remote-clone reproduction
all passed. Task 95 is the next globally eligible task.

## Current pre-promotion evidence

- Focused Task 94 suite: `5/5`.
- Operator/lexical compatibility slice (Tasks 43, 44, 62, 73, 87, 93, 94,
  compiler, and IR): `54/54` in `0.630s`.
- Complete contributor-gated local suite: `457` tests in `127.040s`, `OK`,
  with one environment-owned skip.
- The Task 73 edition-freeze gate initially rejected the lexical-spec change
  as unreviewed; the reviewed digest in `spec/arc-0.1-edition.json` was then
  updated to `b4b7bec48d50798fc7b242ac8a0c76ab258c7fcd443e287d813ce37d3967b6fe`,
  and `tests.test_task_73_edition_freeze` passed `5/5`.

- Generated audit: `770` individual task records; project board: `64` phases
  and `860` tasks; roadmap audit: `4/4` tests in `40.556s`.
- Toolchain lock: valid and pinned; native output remains honestly `blocked`
  because this Windows host has no verified x86-64 Linux/ELF assembler-linker
  path.
- Documentation links: `checked=195 local_links=53 errors=0`.
- `compileall` and `git diff --check`: passed.

- Implementation/evidence commit:
  `cbd44a1b0d423d7e554e44d14c7850640c985e39`.
- Independent public clone at that revision: `all_checks_passed=true`,
  `135/135` checks, `clone_mode=remote_git_clone`, `clean_git_clone=true`,
  `clean_tree_after_checks=true`.
- Public-clone complete suite: `457` tests in `56.845s`, `OK`, with two
  expected skips; Task 94 focused contract: `5/5`.
- Public-clone documentation links: `checked=195 local_links=53 errors=0`.
- GitHub accepted the push while reporting the configured pull-request bypass
  and expected `stage0` status check; no hosted CI success is claimed.
