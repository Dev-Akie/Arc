<!-- SPDX-License-Identifier: Apache-2.0 -->

# Global Task 74 — documented bootstrap choice

Status: verified

## Exact authoritative definition

`Arc.md:8029` defines Global Task 74 as:

> Finalize the documented bootstrap choice: temporary implementation-language seed compiler, or a deliberately larger assembly seed compiler.

This record finalizes the choice without changing Arc's syntax, type system,
runtime contracts, or long-term self-hosting requirement.

## Finalized choice

Arc uses a temporary implementation-language seed compiler written in Python
3.13.17 for Stage 0. Python was selected because it is available on the
current Windows development host, supports rapid lexer/parser/type-checker
development and standard-library tests, and allows the compiler-owned IR and
native-backend boundaries to be tested before the Arc-written compiler exists.

This is an implementation-language choice, not a choice to make Python part of
Arc. The Stage 0 compiler reads Arc source directly and produces compiler-owned
AST/IR artifacts; it must not translate Arc source into Python or another
high-level language. Python is not a permanent Arc compiler, Arc application
runtime, or required dependency for ordinary compiled Arc applications. The
separate reference evaluator remains an isolated semantic oracle and is not
native compilation.

## Alternative considered

A deliberately larger assembly seed compiler was evaluated and not selected.
Assembly would avoid a high-level bootstrap dependency, but it would make a
lexer, parser, diagnostics system, semantic/type checker, reference evaluator,
and compiler-owned IR much larger, target-specific, and harder to test and
replace. The project therefore keeps assembly behind the future low-level
backend boundary rather than using it as the first compiler implementation.

| Candidate | Decision | Reason |
|---|---|---|
| Python 3.13.17 temporary Stage 0 implementation language | Selected | Available host tool, productive standard-library implementation and tests, explicit removal criteria |
| Deliberately larger assembly seed compiler | Not selected | Disproportionate implementation and maintenance cost for the front end and semantic pipeline; target-specific bootstrap burden |

## Existing decision evidence

This Task 74 record consolidates, and does not replace, the earlier decisions:

- `decisions/0001-bootstrap-strategy.md` establishes Python 3.13.17 as the
  temporary implementation language and prohibits high-level translation.
- `decisions/0008-bootstrap-candidates.md` compares Python, Rust, C/C++, and
  assembly and records Python as selected for Stage 0 and assembly as not
  selected.
- `decisions/0009-bootstrap-selection-and-backend.md` records the temporary
  Python host, the x86-64 Linux native-target boundary, and the Arc-owned
  checked-AST/HIR/MIR/backend pipeline.
- `decisions/0010-initial-subset-target-and-stage-plan.md` records measurable
  bootstrap exit criteria, including Arc-written replacement components,
  self-compilation, deterministic generations, and a clean build without the
  Python source implementation.
- `docs/bootstrap-dependency-register.json` lists every current Python
  component as `bootstrap_only` and records its Arc replacement task and
  removal criterion.

## Boundaries and exit condition

The reference evaluator is a separate semantic oracle, not native compilation
and not a substitute for the compiler. Python remains strictly temporary Stage
0 infrastructure. The Arc-written compiler must eventually replace the
registered Python components, compile the supported compiler source tree,
rebuild itself through successive generations, and pass native/conformance
evidence before the bootstrap exception ends. Task 74 does not claim native
output or Arc self-hosting.

## Verification record

- Test-first evidence: the initial Task 74 focused run failed because this
  record and ADR 0017 did not exist; the missing artifacts were reported by
  the focused tests.
- After the missing artifacts were added, the focused Task 74 suite passed 5/5
  in 0.015 seconds. It verifies the exact definition, explicit Python versus
  assembly choice, dependency register, no-transpilation rule, separate
  reference evaluator, CI integration, and Arc self-hosting exit criteria.
- The complete local suite passed 360 tests with `OK` and one expected skip in
  61.219 seconds. The normal audit generator emitted 770 individual records;
  the promoted Task 74 record is `verified`; documentation links passed
  `checked=155 local_links=53 errors=0`; the project board contains 64 phases
  and 860 tasks; Stage 0 reports `bootstrap_compiler` with
  `native_output=false`; toolchain validation reports `lock_valid=true` with
  native status `blocked`; and `git diff --check` passed.
- Implementation commit
  `3b55c77b8cd68c9e405ecf95f82363a4950c0588` (`feat: document task 74
  bootstrap choice`) is pushed to `https://github.com/Dev-Akie/Arc.git`. An
  independent public clone of that exact revision passed all 126 recorded
  checks with `all_checks_passed=true`, `clean_git_clone=true`, and
  `clean_tree_after_checks=true`; its complete suite passed 360 tests with
  `OK` and two expected skips in 30.243 seconds, and its generated audit
  emitted 770 records.
- The verification commit and final synchronized project-record state follow
  this local promotion. No compiler source changed for Task 74. The decision
  remains a bootstrap choice only and does not claim native output, permanent
  Python, evaluator/native equivalence, or Arc self-hosting.
