<!-- SPDX-License-Identifier: Apache-2.0 -->

# Global Task 73 — Arc 0.1 edition freeze

Status: implemented_not_verified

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
- The final focused test suite, complete repository suite, audit generation,
  clean-clone reproduction, and final project-record synchronization are
  recorded after promotion of this record to `Status: verified`.

## Boundaries

The implementation uses the temporary Python Stage 0 bootstrap only. Python
remains temporary and is not the permanent Arc compiler. The separate reference evaluator
remains separate from compiler/native compilation and is not native
compilation. No native output, permanent Python implementation,
evaluator/native equivalence, or Arc self-hosting claim is made by this task.
Task 74's bootstrap-choice work remains separate.
