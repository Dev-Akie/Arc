<!-- SPDX-License-Identifier: Apache-2.0 -->

# ADR 0016: Global Task 73 Arc 0.1 edition freeze

Status: Accepted; Global Task 73 verified

Authority: Global Task 73 at `Arc.md:8019`:

> Freeze the Arc 0.1 language edition and reject unreviewed syntax additions until the first conformance suite passes.

## Decision

Freeze the selected Arc 0.1 grammar and semantic policy surface described by
`spec/arc-0.1-edition.json`. Treat the manifest's canonical hashes as the
reviewed edition boundary. Until the first complete Arc 0.1 conformance suite
passes, any changed grammar or policy source is an unreviewed syntax/semantic
addition and must be rejected by the repository/CI freeze checker.

ADR 0012 remains authoritative for the relationship between the broader Arc
1.6 language authority and this bounded Arc 0.1 implementation edition. This
ADR does not redefine Arc 1.6 or claim that the Stage 0 subset implements it.

## Required change process

No new syntax may be accepted by silently changing the parser, grammar, or
policy document. A future change must:

1. add or update an authoritative language decision record;
2. update the frozen manifest's reviewed hashes and scope inventory;
3. add positive, negative, diagnostic, and conformance coverage; and
4. pass the complete repository gate before the edition status changes.

`unreviewed_additions` is empty for the current edition. The freeze checker
reports `ARC_EDITION_UNREVIEWED` for a changed frozen source or malformed
review state.

No unreviewed syntax additions are present in the current frozen manifest.

## Reviewed Task 61 grammar-artifact correction — 2026-12-04

Decision 0061 corrects `RepeatEachStatement` in the Task 61 EBNF so it matches
the already-frozen Global Task 54 binding forms. No accepted parser syntax is
added or changed. The reviewed manifest now hashes the EBNF, the Task 54
`spec/control-flow-policy.md`, and
`decisions/0061-task-061-grammar-policy-alignment.md`. The positive and
negative fixtures verify the accepted pair/item forms and the `ARC239`
rejection for an extra identifier. The first complete Arc 0.1 conformance
suite remains `not_yet_passed`.

## Reviewed implementation-boundary update — 2026-12-03

Task 105 adds parser/AST recognition for prefix `~`, which was already present
in the frozen Arc 0.1 grammar and selected operator inventory. It does not add
or alter syntax: the Stage 0 checker still rejects `~` with `ARC336`, and no
reference-evaluator, lowering, or native execution support is claimed. The
updated `spec/operator-policy.md` only distinguishes syntax parsing from
execution status; its operator selection is unchanged. Its reviewed digest is
refreshed in `spec/arc-0.1-edition.json`, and
`decisions/0047-task-105-unary-expressions.md` records the implementation
decision. `unreviewed_additions` remains empty, and the first conformance-suite
state remains `not_yet_passed`.

## Evidence

- `spec/arc-0.1-edition.json` contains the edition identity, exact definition,
  frozen source hashes, deferred syntax inventory, rejection policy, and
  pending conformance status.
- `scripts/check_edition_freeze.py` validates the manifest and rejects a
  changed frozen source.
- `docs/task-073-edition-freeze.md` records the scope and boundary.
- `tests/test_task_73_edition_freeze.py` verifies the public checker seam,
  manifest coverage, CI integration, and mutation rejection.
- The focused suite passed 5/5; the complete local suite passed 355 tests with
  one expected skip; the roadmap audit passed 4/4; documentation links,
  Stage 0, toolchain, board, and `git diff --check` passed; and an independent
  public clone of commit `4135e8d6db98ae01742272867a5a1e6e63f0e1fa` passed all
  126 recorded checks with a clean tree and a 355-test suite with two expected
  skips. The first complete Arc 0.1 conformance suite remains
  `not_yet_passed` by design.

## Reviewed implementation-boundary update — Global Task 106

Task 106 implements parser/AST coverage for the 20 binary operators already
selected by the frozen Arc 0.1 grammar and precedence/associativity table.
The selected operators and their table values are unchanged. The implementation
status prose in the frozen `spec/operator-policy.md` and
`spec/evaluation-order.md` now distinguishes syntax parsing from Stage 0
execution. Their digests were refreshed in `spec/arc-0.1-edition.json` through
this reviewed process; ADR 0048 records the parser decision. The deferred
syntax inventory is unchanged, `unreviewed_additions` remains empty, and the
first conformance suite remains `not_yet_passed`.

## Boundaries

Python remains only the temporary Stage 0 bootstrap. The separate reference
evaluator is a semantic oracle, not native compilation. This decision does
not claim native output, permanent Python, evaluator/native equivalence, or
Arc self-hosting. The first complete Arc 0.1 conformance suite remains a
future gate and has not yet passed.

No later global task is used to satisfy Task 73.
