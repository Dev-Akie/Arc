# Global Task 40 — type-membership decisions

Decide whether `char`, byte, void/unit, and null are part of 0.1 or deferred;
document each decision.

Status: `verified`

Authoritative definition: `Arc.md:7980`

> Decide whether `char`, byte, void/unit, and null are part of 0.1 or deferred;
> document each decision.

## Arc 0.1 decisions

The Arc 0.1 type surface makes the following explicit decisions. “Included”
means that the spelling and its semantic role are part of the edition contract;
it does not claim that every native representation, ABI rule, optimizer, or
self-hosted compiler stage already exists.

| Subject | Arc 0.1 decision | Exact boundary and rationale |
| --- | --- | --- |
| `char` | **Included** | `char` is a Unicode scalar value. It is the result type of string indexing and is available for function signatures and conversions already covered by the frozen string policy. Arc does not treat it as an arbitrary byte or as a UTF-16 code unit. |
| byte | **Deferred** | Arc 0.1 has no separate `byte` type spelling. Numeric byte-sized values use the frozen `u8` type; a distinct byte-oriented API, representation, and conversion policy require a later task. |
| `void` | **Included** | `void` is the canonical no-value return type for action-only functions. A function returning `void` completes without producing a value; `print` also returns `void`. |
| `unit` | **Deferred as a separate spelling** | Arc 0.1 does not add a second unit-type name. The canonical spelling for an action-only result is `void`, so `unit` is not silently accepted as an alias. |
| `null` | **Deferred** | Arc 0.1 has no null literal, nullable type, or implicit null value. Reference-like/optional values and their initialization, comparison, representation, and runtime behavior require a later language decision. |

These choices preserve the earlier verified string/Unicode and runtime
contracts while closing the ambiguity left by Task 39. In particular, the
existing `string` indexing rule returns `char`, and existing action-only
functions use `void`; those are included uses, not accidental leftovers.

## Evidence from the current implementation

The temporary Stage 0 implementation already provides bounded evidence for the
included subset:

- `compiler/stage0/arc0/semantics.py` registers `char` and `void` in
  `TYPE_REGISTRY`.
- `compiler/stage0/arc0/parser.py` and `spec/Arc.ebnf` accept `char` and
  `void` as type names.
- The semantic string-index rule types `text[index]` as `char`.
- `void` functions and the `print` contract are checked by the existing
  compiler/type-system tests.
- `byte`, `unit`, and `null` are absent from the type registry and the
  authoritative `TypeName` production. Focused negative tests confirm that
  declarations or expressions using them are rejected with diagnostics rather
  than silently becoming an unrelated type.

This is a source/specification and reference-evaluator boundary. The reference
evaluator remains separate from native compilation; passing these tests does
not describe interpretation as native compilation. This is not native compilation.
Python remains only the
temporary Stage 0 bootstrap, and no self-hosting claim follows.

## Verification record

Test-first work added `tests/test_task_40_type_membership.py` before this
record. Its initial run had one expected failure because this record was
absent; the three implementation-boundary checks passed. After this record and
the normative type-system decision table were added, the focused suite passed
all four tests. The generated global audit, complete test suite, documentation
links, Stage 0/toolchain checks, and `git diff --check` are required before the
task is committed as verified.

## Requirement coverage

| Task 40 requirement | Evidence |
| --- | --- |
| Decide `char` | Included as a Unicode scalar; covered by the record, `spec/type-system.md`, and the positive compile test. |
| Decide byte | Deferred as a distinct type; `u8` is the current numeric byte-sized choice; covered by the record and negative registry/grammar test. |
| Decide `void` | Included as the canonical no-value return type; covered by the record, existing semantics, and the positive compile test. |
| Decide `unit` | Deferred as a separate spelling; `void` remains canonical; covered by the record and negative grammar/registry test. |
| Decide `null` | Deferred with no null literal or nullable type in Arc 0.1; covered by the record and negative compile test. |
| Document each decision | The table above records a status, boundary, and rationale for every required subject, with source/spec/test evidence. |
