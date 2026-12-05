<!-- SPDX-License-Identifier: Apache-2.0 -->

# Global Task 145 — switch validation

**Exact authoritative requirement:** “Validate switch options, duplicates, default count, and option value compatibility.” (`Arc.md:8136`)

**Status:** `verified`. Task144 and Task145 are verified; Task146 is next globally. The parser and checker already implement the frozen Task53 switch policy: options precede zero or one default (`ARC262`, `ARC230`), each option pattern must match the switch expression type (`ARC313`), duplicate static literal patterns report `ARC314`, and guards must be boolean (`ARC348`). This task adds direct acceptance coverage and manifest-backed audit evidence without changing switch grammar, type rules, or the working implementation.

## Required behavior and evidence

- Compatible integer and string option values are accepted and execute their selected blocks in the reference evaluator.
- A same-typed expression pattern is accepted; the frozen grammar permits expressions and does not require every option pattern to be a literal.
- A switch may have zero defaults or one default. A second default is rejected by the parser with `ARC230`; an option after the default is rejected with `ARC262`.
- Repeated static literal values within one comma-separated clause or across option clauses are rejected with `ARC314`. This preserves the frozen policy's static duplicate rule and does not invent rejection of dynamic patterns.
- A pattern whose type differs from the switch expression is rejected with `ARC313`.
- A non-boolean option guard is rejected with `ARC348` under the existing switch policy.

`spec/control-flow-policy.md` and `spec/Arc.ebnf` are authoritative and remain unchanged. `tests/test_task_145_switch_validation.py` contains ten tests covering the exact definition and manifest, compatible/dynamic values, zero/one default, duplicate patterns within and across clauses, three incompatible type pairs, duplicate defaults, default ordering, non-boolean guards, and generated audit/board status.

Task53's matching order and no-fall-through behavior, Task143 loop transfer rules, and Task144 return validation remain separate. The reference evaluator is a semantic oracle only, not native compilation. Python remains temporary Stage0; native code generation and genuine Arc compiler self-hosting remain incomplete.

## Verification record

Test-first run: all eight switch behavior tests passed against the existing parser/checker/evaluator; the two metadata checks failed because the Task145 record and manifest did not yet exist. Focused tests pass 10/10; related switch/control-flow and audit-row regressions pass 61/61. The sanitized complete suite passes 811 tests in 1331.448s (`OK`), including the Task30 clean-clone/reproducibility gate.

The first full-suite attempt failed three checks in the nested contributor-reproduction/audit path. Diagnosis isolated the generated Task144 row's missing explicit `tests/test_task_144_return_validation.py` path. The audit evidence strings for Tasks144 and145 were corrected; the targeted 12-test audit/evidence batch passed and the subsequent full suite passed. This failure and fix are retained in the manifest's verification history.

Canonical audit generation passes with 770 task records and a synchronized 64-phase/860-card board. After manifest promotion, Task145 is `verified` in both generated audit and project board; the promoted-state Task145/audit regression batch passes 12/12 in 494.885s. Documentation links pass 285/55/0. Stage0 reports the temporary `bootstrap_compiler`, Python 3.13.17, 19 source files, and `native_output=false`. The pinned toolchain lock is valid with zero errors; native x86-64 Linux/ELF remains blocked on this Windows host. Compileall passes; the Arc 0.1 edition freeze verifies all 18 frozen files while language conformance remains `not_yet_passed`; `git diff --check` passes.

No compiler semantic source was changed. The evaluator remains a semantic reference and is not native compilation. Python remains the temporary Stage0 bootstrap; native code generation and a genuinely Arc-written self-hosted compiler remain incomplete. Task812 remains `completed_out_of_sequence`.
