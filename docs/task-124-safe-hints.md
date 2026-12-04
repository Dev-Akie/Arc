<!-- SPDX-License-Identifier: Apache-2.0 -->

# Global Task 124 — evidence-bounded diagnostic hints

**Authoritative definition (`Arc.md:8106`):** “Add hints and suggestions only when the compiler can justify them safely.”

**Status:** `verified`

## Implementation

Stage 0 suggests a name only when one unique, case-sensitive candidate differs
by exactly one insertion, deletion, or substitution. Unknown value names search
visible lexical bindings; unknown calls search declared functions and the
`print`/`input` built-ins; unknown assignment targets search visible mutable
bindings. Ties, unrelated namespaces, immutable targets, and larger spelling
distances produce no hint. Hints ask “Did you mean …?” and never change source.

The parser's obsolete `function` keyword hints describe the accepted type-first
form; the nested-declaration hint describes the top-level-only grammar rule.
The example no longer requires `public`. Diagnostic codes, messages, JSON
shape, grammar, and type-system rules remain unchanged.

## Test-first evidence

The initial tests failed for all four new positive identifier cases because no
semantic suggestions were emitted. Additional red tests found that the
top-level legacy-keyword example unnecessarily required `public` and the
nested declaration had no location hint. The tests now cover unique
insertion/deletion/substitution candidates, shadowing, built-ins,
mutable-target candidates, ambiguous and distant names,
immutable targets, namespace boundaries, syntax hints, and stable text/JSON
output.

## Verification

The focused Task124 suite passes 15/15; related Task41/50/70/81/82/85/122/123
regressions pass 57/57; the complete suite passes 686 tests in 618.962 seconds
(`OK`). Documentation links pass 256 checked / 53 local / 0 errors; Stage 0
reports `native_output=false`; the toolchain lock is valid with the native
Linux/ELF assembler-linker unavailable on this Windows host; compileall and
`git diff --check` pass. The final audit and board contain 770 individual task
records and 64 phases/860 cards; both classify Task124 `verified`.

## Boundaries

This work changes Stage 0 diagnostic guidance only. Python remains temporary,
the reference evaluator remains separate, and native code generation and the
Arc-written self-hosted compiler remain future requirements.

**Next global task:** Task125, only after Task124 is fully verified and committed.

Verified-state commit: `74f569976486d0d28756a8d567707f36db3a580d` (`feat(diagnostics): add safe name suggestions`).
