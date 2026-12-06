<!-- SPDX-License-Identifier: Apache-2.0 -->

# Global Task 151 — explicit type annotation checking

**Exact authoritative requirement:** “Implement explicit type annotation checking.” (`Arc.md:8151`)

**Status:** `verified` after the complete suite, successful final audit promotion, post-generation acceptance test, and repository validation gates passed.

## Frozen behavior and implementation

Task 42's authoritative policy remains in `spec/type-annotation-policy.md`,
`spec/type-system.md`, and `spec/Arc.ebnf`. Task 151 verifies that the existing
Stage 0 checker enforces that policy at each annotation site:

- Keyword-led `var` and `const` bindings accept an optional declared type;
  type-first bindings, function parameters, and function return types keep the
  explicit forms required by the grammar.
- Semantic type references resolve through the frozen Arc 0.1 registry.
  Unknown semantic names report `ARC300`; `void[]` reports `ARC301`; and a
  variable cannot have type `void` (`ARC319`).
- The initializer must have the declared type exactly. The stable aliases
  `int`/`i64` and `float`/`f64` compare equal, while differing primitive types
  and array element types do not. Annotation syntax does not insert an
  implicit conversion or numeric widening (`ARC318`).
- An explicit array annotation provides context for an empty array. A scalar
  annotation or no annotation does not; the empty literal reports `ARC325`.
  Heterogeneous array elements remain invalid (`ARC326`).
- Explicit conversion expressions (`expression -> Type`) remain governed by
  their separate conversion policy; this task does not broaden them.

The working implementation is in
`compiler/stage0/arc0/semantics.py`: `type_from_ref` resolves declared types,
`Checker.check_variable` checks annotated initializers with the declared type
as context and requires `same_type`, and function signature collection resolves
parameter and return annotations before body checking. The parser continues to
enforce the existing type-first grammar and the frozen reserved `TypeName`
inventory. An exploratory test initially expected an unknown type-first
identifier to reach semantic `ARC300`; inspection of `spec/Arc.ebnf` and the
Task 72 lookahead rule showed that an unknown spelling is outside that syntax
production. The acceptance matrix therefore checks unknown semantic names at
the supported annotation sites and does not change the grammar or parser
lookahead.

No compiler behavior needed rewriting: the checker implementation was already
introduced and frozen under Task 42. This task adds independent, task-numbered
positive and negative acceptance evidence for its complete annotation
contract. Python remains only the temporary Stage 0 bootstrap. The reference
evaluator remains separate from compiler/native compilation, and Arc-written
compiler self-hosting remains a future objective.

## Evidence and verification

`tests/test_task_151_explicit_type_annotations.py` exercises the public
`compile_source` and `run_source` interfaces. It checks accepted `var`,
`const`, type-first, parameter, return, alias, array, and empty-array
annotations; unknown and invalid type references; exact scalar and array
mismatches; no implicit conversion; required function annotations; and the
generated audit/board status against the task manifest.

The corrected test-first red run passed all five behavioral methods and failed
only the evidence-presence/generated-audit methods because the Task 151 record
and manifest had not yet been created. The earlier test draft's unknown
type-first expectation was removed after confirming that the authoritative
grammar restricts `TypeName`; no normative grammar change was made.

Verification to date:

- Focused acceptance: **7/7** in 0.020 seconds after final generation; the Task151 status assertion matched the generated audit and board.
- Related Tasks42/149/150 type-policy regression slice: **27/27** in 0.070
  seconds. The separate Task25 governance tests pass **13/13**.
- Complete suite: the sanitized, recursion-guarded
  `python -m unittest discover -s tests -q` run passes **850 tests** in
  181.798 seconds (`OK`, one expected Task30 recursion-guard skip). The first
  attempts failed only in clean-checkout tests because inherited
  `GIT_CONFIG_VALUE_0` and `GIT_CONFIG_VALUE_5` were empty. Removing inherited
  `GIT_CONFIG_*` variables from the test process made the Task86 clean-copy
  tests pass **2/2**; no repository or system Git configuration was changed.
- Audit generation: sanitized preflight generation exited 0 and preserved
  Task151 as `implemented_not_verified`; the final sanitized
  `python scripts/generate_task_audit.py` exited **0**, passed the Task30
  clean-clone contributor gate, wrote **770** task records and a synchronized
  **64-phase/860-card** board, and promoted Task151 to `verified`. The
  post-generation Task151 test confirms both generated statuses.
- Documentation links: **291 Markdown files / 56 local links / 0 errors**.
- Stage0: Python **3.13.17**, **19** source files,
  `native_output=false`; toolchain lock valid with **0 errors**. Native
  x86-64 Linux/ELF tools remain unavailable on this Windows host.
- Python compileall passes; Arc 0.1 edition freeze verifies **18** frozen
  files, with conformance still `not_yet_passed`.
- The first verified-state generation correctly withheld promotion because
  two manifest-gate phrases did not match this record; the Task151 row test
  exposed the mismatch. The gate was aligned to the documented wording and
  the next complete generation and clean-clone gate passed. No syntax, type
  policy, or compiler semantic source was changed.
- `git diff --check` passes after final audit generation and the synchronized
  records.
