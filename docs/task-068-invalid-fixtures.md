# Global Task 68 — invalid diagnostic fixture corpus

Status: verified

## Exact authoritative definition

Arc.md defines Global Task 68 at Arc.md:8014 as:

> Create at least 100 invalid fixtures with the exact expected diagnostic category and source span.

## Corpus delivered

The repository contains 100 new numbered .Arc fixtures under
fixtures/invalid/, in addition to the five earlier repository fixtures. The
machine-readable record is docs/task-068-invalid-fixtures.json. It records
every numbered fixture's expected diagnostic code, severity, and exact
start/end line-column range.

Every numbered Task 68 fixture is deliberately constructed to produce exactly
one diagnostic through the existing Stage 0 front end. The corpus covers:

- unexpected characters, unterminated block comments, invalid Unicode escapes,
  invalid escape sequences, and unbalanced/empty interpolation;
- obsolete declaration syntax, unsupported imports, invalid visibility on
  variables, missing initializers, empty statements, invalid assignment
  targets, and loop-control statements outside loops; and
- unknown names, mixed-type arrays and operators, unsafe conversions, invalid
  print arity, immutable assignments, and non-boolean conditions.

The manifest is authoritative for the expected category and source span. The
test compares the actual Diagnostic.code, severity, and SourceSpan-derived
range; it does not infer success from a nonzero process exit code alone.

## Verification boundary

The fixtures are checked with the existing temporary Python Stage 0
compile_source pipeline. This is a negative front-end conformance corpus:
it is not native compilation and does not claim permanent Python, replacement of the
separate reference evaluator, evaluator/native equivalence, or Arc compiler
self-hosting. No compiler architecture was changed to make the fixtures pass.

## Test-first record

tests/test_task_68_invalid_fixtures.py was added before the manifest and this
record. The initial focused run intentionally failed because the Task 68
record and manifest did not yet exist. The completed test verifies the exact
roadmap definition, at least 100 unique fixture paths, file presence, exactly
one diagnostic per fixture, exact diagnostic category/severity/source range,
and the explicit Stage 0/reference-evaluator boundary.

## Current implementation evidence

The 100 numbered fixtures and their manifest are present. Every Arc-owned
fixture carries the Apache-2.0 SPDX identifier, and the focused Task 68 plus
lexer and compiler slice passes. The independent contributor reproduction also
passes from a clean clone of implementation revision
`aaa66761679c2fd2d54ab686f8ec8f59b6b23bd2`.

## Verification record

Task 68 is verified because the focused tests, the related
lexer/parser/semantic regression slice, the complete suite, audit generation,
and independent clean-clone reproduction all pass. The synchronized records
and remote parity are finalized as part of the project handoff. The evidence
is:

- The focused negative-fixture, lexer, and compiler slice passed 19/19 in
  0.049 seconds.
- The complete repository suite passed 333 tests with OK and 2 expected skips
  in 317.148 seconds.
- The standalone roadmap audit passed 4/4 in 147.798 seconds.
- Documentation links passed with checked=145 local_links=53 errors=0; Stage 0
  reported bootstrap_compiler/native_output=false; toolchain validation
  reported lock_valid=true with native status blocked; the board contains 64
  phases and 860 task cards; and git diff --check passed.
- The generated audit emits 770 records and classifies Task 68 as `verified`.
- The independent clean-clone reproduction of implementation revision
  `aaa66761679c2fd2d54ab686f8ec8f59b6b23bd2` passed all 126 recorded checks with
  `all_checks_passed=true`, `clean_git_clone=true`, and
  `clean_tree_after_checks=true`. Its nested complete suite passed 333 tests
  with 2 expected skips in 34.846 seconds; documentation links were
  `checked=145 local_links=53 errors=0`; the generated audit contained 770
  records; the deterministic Stage 0 manifest passed; and the toolchain gate
  remained honestly `blocked` only for unavailable native Linux/ELF tools.
- The implementation commit is `aaa66761679c2fd2d54ab686f8ec8f59b6b23bd2`.
  The synchronized evidence commit containing this verified record and the
  final generated audit is recorded in the Obsidian project note and completion
  report after the final local/remote parity check.

No Task 69 work is included in this record.

## Honest limits

The corpus records the behavior of the currently implemented Stage 0
diagnostics. It does not freeze unimplemented native/compiler behavior, and it
does not replace the authoritative Arc syntax or type-system specifications.
