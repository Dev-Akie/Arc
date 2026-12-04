<!-- SPDX-License-Identifier: Apache-2.0 -->

# Global Task 73 — Arc 0.1 edition freeze

Status: verified

## Exact authoritative definition

`Arc.md:8019` defines Global Task 73 as:

> Freeze the Arc 0.1 language edition and reject unreviewed syntax additions until the first conformance suite passes.

This record preserves the exact roadmap wording. It does not replace the
authoritative syntax, type-system, semantics, or roadmap material in `Arc.md`.
No unreviewed syntax additions are present in the current frozen manifest.

## Edition relationship

ADR 0012 keeps Arc 1.6 as the broader authoritative syntax/type-system
edition. This Task 73 freeze is the first implementable Arc 0.1 edition
within that authority: it freezes the selected single-source grammar and
semantic policy surface that the roadmap requires before Phase C begins. It
does not claim that the full Arc 1.6 language is implemented.

The machine-readable freeze manifest is
`spec/arc-0.1-edition.json`. It records the canonical-LF SHA-256 of every
grammar/policy source that defines the Arc 0.1 boundary, the deferred syntax
inventory, the review steps required for a future change, and the explicit
fact that the first complete conformance suite has not yet passed.

## Frozen scope

The frozen scope includes the complete Arc 0.1 grammar in `spec/Arc.ebnf`,
lexical/source/comment/identifier/literal policies, the type and conversion
rules, expression order, numeric and runtime semantics, operator/binding/
function policy, and the two earlier language-edition/subset decisions. A
grammar or policy-file hash change is an edition-boundary change until it is
reviewed and the manifest is deliberately updated.

The deferred syntax inventory includes imports/exports, classes, records,
traits, interfaces, generics, async, ownership/borrowing, raw pointers,
macros, reflection, and package syntax. The absence of these forms is a
freeze decision, not an accidental omission or permission for a parser
extension.

## Rejection gate

`scripts/check_edition_freeze.py` is the public repository/CI seam. It checks
the manifest schema and exact task definition, verifies every frozen source
hash with canonical LF normalization, requires the reviewed decision record,
requires `reject_unreviewed: true` and an empty unreviewed-additions list, and
requires the first conformance-suite state to remain explicitly
`not_yet_passed`. A changed grammar or policy file therefore fails with
`ARC_EDITION_UNREVIEWED` until the change receives the required review and
conformance evidence.

The GitHub workflow invokes the same checker before the complete test suite.
The focused tests also copy and mutate the grammar in a temporary repository
and verify that the checker rejects the unreviewed change.

## Conformance boundary

The freeze remains active until the first complete Arc 0.1 conformance suite
passes. The current Stage 0 tests, fixtures, parser determinism corpus, and
reference-evaluator checks are valuable implementation evidence but are not
silently renamed as that future conformance suite. This task freezes the
scope and enforcement rule; it does not claim full language conformance,
native compilation, or self-hosting.

## Verification record

- Test-first evidence: the initial Task 73 focused run failed because the
  manifest, record, ADR, and checker were absent; the CI gate was also absent.
- The focused Task 73 suite passed 5/5 in 0.213 seconds. It verifies the exact
  definition and artifacts, the 16-file manifest and deferred-syntax scope,
  acceptance of the reviewed freeze, rejection of a mutated grammar with
  `ARC_EDITION_UNREVIEWED`, and CI integration.
- `python -m unittest tests.test_roadmap_audit -q` passed 4/4 in 136.337
  seconds. Normal audit generation emitted 770 individual records and the
  Task 73 record is `verified` only after this record was promoted.
- The complete local suite passed 355 tests with `OK` and one expected skip in
  61.452 seconds. Documentation links passed `checked=153 local_links=53
  errors=0`; the project board contains 64 phases and 860 tasks; Stage 0
  reports `bootstrap_compiler` with `native_output=false`; toolchain
  validation reports `lock_valid=true` with native status `blocked`; and
  `git diff --check` passed.
- Implementation commit
  `4135e8d6db98ae01742272867a5a1e6e63f0e1fa` (`feat: add task 73 Arc 0.1
  edition freeze`) is pushed to `https://github.com/Dev-Akie/Arc.git`. An
  independent public clone of that exact revision passed all 126 recorded
  checks with `all_checks_passed=true`, `clean_git_clone=true`, and
  `clean_tree_after_checks=true`; its complete suite passed 355 tests with
  `OK` and two expected skips, and its generated audit emitted 770 records.
- The local `main` tip, `origin/main`, and the public-clone revision are all
  `4135e8d6db98ae01742272867a5a1e6e63f0e1fa`. No compiler source changed for
  this task. The first complete Arc 0.1 conformance suite remains explicitly
  `not_yet_passed`, so this task does not claim full conformance, native
  compilation, permanent Python, evaluator/native equivalence, or
  self-hosting.

## Boundaries

The implementation uses the temporary Python Stage 0 bootstrap only. Python
remains temporary and is not the permanent Arc compiler. The separate reference evaluator
remains separate from compiler/native compilation and is not native
compilation. No native output, permanent Python implementation,
evaluator/native equivalence, or Arc self-hosting claim is made by this task.
Task 74's bootstrap-choice work remains separate.

## Reviewed implementation-boundary update — 2026-12-03

Task 105 implements parser/AST recognition for prefix `~`, already selected
by the frozen Arc 0.1 grammar and operator inventory. No language syntax or
operator-selection decision changed: `~` remains rejected by Stage 0 checking
with `ARC336`, and runtime, lowering, and native support are not claimed. The
operator-policy document's implementation-status wording was clarified and
its digest refreshed through the required reviewed-manifest process.
`unreviewed_additions` remains empty, and first conformance remains
`not_yet_passed`.

Task 106 adds parser/AST grouping for all 20 binary operators already selected
by the frozen Arc 0.1 grammar and precedence table. It does not alter operator
selection, precedence, associativity, or evaluation order. The implementation
status wording in the frozen `spec/operator-policy.md` and
`spec/evaluation-order.md` now distinguishes full parser syntax coverage from
the smaller executable Stage 0 subset. Their reviewed digests were refreshed
in `spec/arc-0.1-edition.json`; ADR 0048 records the task decision and
`unreviewed_additions` remains empty.

## Reviewed Task 61 grammar-artifact correction — 2026-12-04

Decision 0061 aligns the Task 61 `RepeatEachStatement` production with the
verified Task 54 syntax already accepted by the parser. It removes an
accidental extra required identifier from the EBNF; it does not change the
language accepted by Stage 0. The reviewed manifest now includes the Task 54
policy source and the correction decision. Positive, negative, diagnostic,
and compile-pass/compile-fail fixture coverage is recorded in Task 61.
`unreviewed_additions` remains empty, and the first full conformance suite
remains explicitly `not_yet_passed`.

The reviewed correction passed the Task 73 edition-freeze tests. The manifest
contains 18 authoritative-file hashes, including `spec/control-flow-policy.md`
and Decision 0061. The complete repository suite passed 633 tests; this does
not promote Stage 0 tests to the future full Arc 0.1 conformance suite.
