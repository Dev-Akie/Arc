<!-- SPDX-License-Identifier: Apache-2.0 -->

# Global Task 149 — type equality and compatibility

**Exact authoritative requirement:** “Implement type equality and compatibility rules.” (`Arc.md:8149`)

**Status:** `verified` after complete-suite, generated-audit, project, and final integrity checks passed.

## Normative rules

`spec/type-system.md`, established by Task63, is the authoritative Arc 0.1 contract:

- Primitive types compare by canonical identity. The source alias `int` equals `i64`, and `float` equals `f64`.
- Every other primitive identity is exact. Width, signedness, floating precision, and primitive family differences are unequal.
- Arrays compare structurally by recursively comparing their element types. They have no covariance or implicit element-wise conversion.
- Contextual compatibility for annotations, initializers, assignments, calls, returns, operators, switch patterns, and homogeneous array elements is exact type equality. There is no implicit numeric promotion or widening.
- Explicit `expression -> Type` conversions use the separate conversion matrix. A pair allowed by that matrix does not thereby become implicitly compatible.
- Explicit conversions remain separate from implicit compatibility.
- `unknown` is an internal error-recovery type, not a source primitive; identity of two recovery types does not make an unknown source spelling valid.

The required examples follow directly: `int`/`i64` and `float`/`f64` are equal; `i32`/`u32` and `f32`/`f64` are unequal; `int[]`/`i64[]` are equal; `int[]`/`float[]` are unequal.

## Implementation

`compiler/stage0/arc0/semantics.py:same_type` now compares the Task148 `PrimitiveKind` tags directly and compares array element types recursively. Unrepresented internal recovery types compare by their internal names. Existing semantic checks reuse this exact identity rule at their contextual compatibility sites. `Checker.valid_conversion` continues to handle only explicit conversion syntax separately.

No implicit conversion, numeric promotion, target layout, ABI, or source-type policy was added. The reference evaluator remains separate from native compilation; Python remains temporary Stage0.

## Verification record

- Test-first acceptance coverage was added before the equality change. The initial run exposed the missing Task149 evidence files; all behavioral cases passed against the prior subset implementation after the test switch example was corrected to the frozen `option` grammar.
- Focused Task149 tests cover the full primitive-tag comparison matrix, canonical aliases, recursively identical and mismatched arrays, accepted alias compatibility at declarations/assignments/calls/returns, rejection at annotation/assignment/call/return/switch/array contexts, and explicit conversion boundaries.
- Focused Task149 suite passes 7/7 in 0.020 seconds after final audit gate hardening.
- Related Tasks39/40/42/53/55/63/65/66/145/148/149 regressions pass 59/59 in 0.241 seconds.
- The sanitized, unguarded complete suite passes 834/834 in 738.278 seconds (`OK`, no skips), including clean-clone and reproducibility checks.
- Documentation links pass 289 checked / 56 local / 0 errors. Stage0 validation confirms temporary Python 3.13.17, 19 source files, and `native_output=false`; the toolchain lock is valid with zero errors. Compileall and the Arc 0.1 edition-freeze check pass (18 frozen files; conformance remains `not_yet_passed`).
- Final canonical audit generation exited 0 and emits 770 task records plus a synchronized 64-phase/860-task board with Task149 `verified`; the post-generation focused tests pass 7/7.
- Final `git diff --check` passes. Task150 is next globally.

Task150 remains the next task after Task149 passes its complete verification and commit.
