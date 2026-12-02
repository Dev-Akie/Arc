<!-- SPDX-License-Identifier: Apache-2.0 -->

# Global Task 93 — punctuation and grouping symbols

Status: verified

## Exact authoritative definition

`Arc.md:8057` defines Global Task 93 as:

> Implement all punctuation and grouping symbols.

This record verifies the punctuation boundary frozen by the Arc 0.1 lexical
rules. It does not redefine the authoritative grammar or claim later operator,
parser, or native-backend completion.

## Implementation

The existing Stage 0 lexer in `compiler/stage0/arc0/lexer.py` implements the
public `Lexer.tokenize()` seam for every frozen punctuation spelling:

`(` `)` `{` `}` `[` `]` `;` `,` `.` `:` `?`.

Each punctuation token uses its exact spelling as both `kind` and `lexeme`,
and the existing cursor/source-span path preserves line, column, character
offset, and byte-offset information. The scanner orders literal/comment paths
before punctuation so payload characters do not escape their lexical seams.
The decimal-point ambiguity is explicit: a dot followed by a decimal digit is
part of a floating literal, while a member-access dot is punctuation.

The normative implementation-facing source is `spec/lexical-rules.md`; the
complete token inventory is already frozen by Task 87 and the authoritative
grammar remains in `spec/Arc.ebnf`.

## Test-first evidence

The first Task 93-focused run was intentionally red because this individual
record did not yet exist. After the record was added, the focused suite
`tests.test_task_93_punctuation` passed 5/5.

The five-test public contract covers:

1. the exact roadmap definition, lexical punctuation policy, and this authority
   record;
2. every frozen punctuation spelling and its token/lexeme identity;
3. grouping-symbol line/column preservation;
4. member-access dot versus decimal-point scanning; and
5. punctuation inside raw literal/comment payloads remaining within their
   existing lexical seams.

## Verification boundary

Task 93 does not claim arithmetic/logical/bitwise/operator completion, string
or numeric semantic changes, parser completion, native code generation,
permanent Python, evaluator/native equivalence, or Arc self-hosting. Python
remains the temporary Stage 0 bootstrap and the reference evaluator remains
separate from compiler/native compilation.

## Verification status

Task 93 is `Status: verified`. The focused and lexical
compatibility suites, complete repository suite, generated audit, project
board, documentation/toolchain/manifest/compileall gates, synchronized project
records, clean commit/push, and independent public remote-clone reproduction
all passed. Task 94 is the next globally eligible task.

## Current pre-promotion evidence

- Focused Task 93 suite: `5/5`.
- Punctuation compatibility slice (`Task 87`, `Task 92`, `Task 93`, compiler,
  and IR suites): `38/38` in `0.347s`.
- Complete contributor-gated local suite: `452` tests in `113.611s`, `OK`,
  with one environment-owned skip.
- Generated audit: `770` individual task records; project board: `64` phases
  and `860` tasks.
- Roadmap audit: `4/4` tests passed in `39.432s`.
- Toolchain lock: valid and pinned; native output remains honestly `blocked`
  because this Windows host has no verified x86-64 Linux/ELF assembler-linker
  path.
- Documentation links: `checked=193 local_links=53 errors=0`.
- `compileall` and `git diff --check`: passed.

- Pre-promotion implementation/evidence commit:
  `c0360161e13d9115bbbf1ab5e79b6c998024a813`.
- Independent public clone at that revision: `all_checks_passed=true`,
  `134/134` checks, `clone_mode=remote_git_clone`, `clean_git_clone=true`,
  `clean_tree_after_checks=true`.
- Public-clone complete suite: `452` tests in `57.883s`, `OK`, with two
  expected skips; Task 93 focused contract: `5/5`.
- Public-clone documentation links: `checked=193 local_links=53 errors=0`.
- GitHub accepted the push while reporting the configured pull-request bypass
  and expected `stage0` status check; no hosted CI success is claimed.
