# ADR 0048: Task 106 binary-expression parsing

Status: verified

Status: implemented_not_verified

## Context

Global Task 106 requires binary expressions grouped using Arc 0.1's frozen
precedence and associativity table. The EBNF selects 20 binary spellings. The
temporary Stage 0 parser previously consumed only the executable subset,
despite the policy selecting bitwise and shift forms for Arc 0.1.

## Decision

Derive a parser-facing `ARC_01_BINARY_PRECEDENCE` and
`ARC_01_BINARY_ASSOCIATIVITY` from the frozen complete table, excluding the
unary forms and assignments. Keep `STAGE0_BINARY_PRECEDENCE` as the separate
executable subset for existing implementation policy. Parse every selected
binary form into the existing `Binary` AST node and group according to the
frozen table. Keep assignment parsing separate for Task 107.

This is syntax and AST coverage. Do not add bitwise or shift typing, evaluator,
IR, or native semantics; unsupported bitwise and shift forms continue to fail
Stage 0 semantic checking with ARC336. Keep excluded `**` rejected.

## Consequences

- The parser consumes all 20 binary Arc 0.1 forms and all frozen precedence
  levels without altering the authoritative table.
- All 400 ordered binary operator pairings, including repeated operators,
  and left-associativity of every binary form have automated AST coverage.
- Existing executable Stage 0 operators continue to use their smaller policy
  set, preventing syntax support from being described as runtime support.
- The Task 73 frozen implementation-status prose/hash requires its reviewed
  manifest update; no grammar or operator selection changes.

## Verification

The initial red run executed three tests and reported 11 failing cases: the
selected bitwise/shift forms were not parsed, compilation stopped at ARC211,
and the Task 106 evidence artifacts were absent. After the parser change, the
eight behavior tests pass, including all 400 ordered operator pairings, all 20
same-form associativity checks, source spans, assignment separation, the `**`
negative case, and the ARC336 semantic boundary. The complete focused
contract, repository suite, audit, and freeze checks pass. Implementation
commit `eb034697c2aa06650c7b78b1526457383bfbb4bf` is pushed to `origin/main`.
The independent public-clone gate passed 146/146 checks with a clean
clone/tree, zero hidden files, 523 tests with two expected skips, Task 106
focused 9/9, audit 770, and docs `217/53/0`.

## Local verification — 2026-12-03

- Task 106 focused contract: 9/9; Task 43/44/64/69/73/105 regressions:
  32/32; Task 103/104 span regressions: 14/14.
- Complete local suite: 523 tests in 61.927 seconds, `OK`, two expected skips.
- After promotion to the verified state, the full suite passed again: 523
  tests in 63.480 seconds, two expected skips.
- After synchronizing the final gate evidence, the full suite passed again:
  523 tests in 61.410 seconds, two expected skips.
- Verified-state commit `ad821bc39154dd2a83797becb88eb90f1c5a0f5c` is pushed;
  its final independent public-clone gate passed 146/146 with a clean
  clone/tree, zero hidden files, 523 tests in 67.153 seconds with two skips,
  Task 106 focused 9/9, audit 770, and docs `217/53/0`.
- Generated audit: 770 records with Task 106 still
  verified; project board: 64 phases and 860 tasks.
- Documentation links: `217/53/0`; edition freeze verifies 16 files with no
  unreviewed additions; Stage 0 remains Python 3.13.17
  `bootstrap_compiler`/`native_output=false`; toolchain lock valid and native
  output blocked; compileall and `git diff --check` pass.
- GitHub's direct push response reported bypasses for the pull-request and
  required `stage0` rules. This is not claimed as a hosted CI pass.
