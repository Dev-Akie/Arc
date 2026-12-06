<!-- SPDX-License-Identifier: Apache-2.0 -->

# Global Task 148 — canonical primitive type representations

**Exact authoritative requirement:** “Define canonical internal representations for every primitive type.” (`Arc.md:8148`)

**Status:** `verified` after the complete suite, generated-audit promotion, project gates, and final integrity checks passed.

## Authoritative inventory

The normative source for the Arc 0.1 type model is [`spec/type-system.md`](../spec/type-system.md), established by Task63 and backed by the membership decisions of Tasks39–40. Its canonical primitive names are:

- Boolean: `bool`.
- Signed integers: `i8`, `i16`, `i32`, `i64`, `i128`.
- Unsigned integers: `u8`, `u16`, `u32`, `u64`, `u128`.
- Binary floating point: `f32`, `f64`.
- Text and character: `string`, `char`.
- No-value function result: `void`.

The stable source aliases are `int` for `i64` and `float` for `f64`. They use the same canonical representation tags while retaining their own source spelling in `ArcType.name`. `byte`, `unit`, and `null` remain deferred and are not registered. The source registry covers the 16 canonical primitive names plus the two aliases.

## Internal representation

`compiler/stage0/arc0/semantics.py` now defines `PrimitiveKind`, one enum tag for each canonical Arc 0.1 primitive, and an immutable `CANONICAL_PRIMITIVE_TYPES` mapping from those tags to canonical descriptors. `ArcType.primitive` carries the tag. `TYPE_REGISTRY` uses an explicit mapping for the complete source-type inventory; its `int` and `float` descriptors preserve those spellings while sharing the `i64` and `f64` tags respectively.

The existing Task39 `PRIMITIVE_TYPE_NAMES` constant remains unchanged. It records the original frozen primitive subset; the separate `CANONICAL_PRIMITIVE_NAMES` inventory also includes `char` and `void` under Task40/Task63. `unknown` is an internal error-recovery type without a primitive tag. Arrays remain composite types carrying an element type, also without a primitive tag.

## Scope boundaries

- This defines semantic type identity tags only. It does not add equality or compatibility rules beyond existing behavior, conversions, runtime values, target sizes/alignments, ABI layout, or native type mappings.
- The general Arc overview includes concepts outside the Arc 0.1 type-system inventory. Task148 follows the normative Arc 0.1 list in `spec/type-system.md`; it does not register additional types such as `byte`, `unit`, or `null`.
- Python remains only the temporary Stage0 bootstrap. The reference evaluator remains separate from native compilation. Native code generation and Arc compiler self-hosting remain incomplete; Task812 remains `completed_out_of_sequence`.

## Verification record

- Test-first: new acceptance tests failed before the representation and evidence existed. After the representation implementation, all three type-tag behavior tests pass; record/manifest evidence failures then drove creation of these files.
- Focused Task148 tests pass 5/5 in 0.019 seconds after audit generation, including the immutable canonical-map and generated-status checks.
- Related Tasks39/40/42/63/65/66/148 and Task37 numeric-policy tests pass 37/37 in 0.203 seconds.
- The sanitized, unguarded complete suite passes 827/827 in 846.075 seconds (`OK`, no skips), including clean-clone and reproducibility checks.
- Canonical audit generation emits 770 task records and a synchronized 64-phase/860-task project board with Task148 `verified`; the post-generation focused audit/status test passes 5/5.
- Documentation links pass 288 checked / 56 local / 0 errors. Stage0 validation confirms temporary Python 3.13.17, 19 source files, and `native_output=false`; the toolchain lock is valid with zero errors. Compileall and the Arc 0.1 edition-freeze check pass (18 frozen files; conformance remains `not_yet_passed`); final `git diff --check` passes.
- The first complete-suite attempt had one Task30 clean-clone reproducibility failure because Task121's date-stamped report still said 2026-12-05. Refreshing that report on 2026-12-06 changed only `generated_on`; its 108-case, two-process determinism check had 0 mismatches and 0 failures. The final complete suite then passed.
- Task148 is verified; Task149 is next globally. Read its exact definition from `Arc.md` before starting.
