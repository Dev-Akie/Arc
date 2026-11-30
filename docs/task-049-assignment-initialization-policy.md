# Global Task 49 — assignment and definite-initialization policy

Status: `verified` after the focused, compiler/IR, complete-suite, audit,
project-board, toolchain, documentation-link, and clean-tree gates recorded
below.

## Exact authoritative definition

Arc.md defines Task 49 as:

> Freeze assignment rules, lvalue rules, mutability, definite initialization, and reading-before-initialization diagnostics.

This record preserves the exact definition and freezes the Arc 0.1 boundary.
The reference evaluator remains separate; this record is not native compilation
and does not describe interpretation as native compilation.

## Assignment and lvalue rules

Assignment uses the right-associative assignment row frozen by Task 44. `=`
stores a value of the target's exact type. `+=`, `-=`, `*=`, `/=`, and `%=`
apply the corresponding frozen operator and then store its result; string
concatenation is the selected `string += string` case. A rejected assignment is
diagnosed before the reference evaluator executes it and cannot mutate a
binding.

Arc 0.1 recognizes these lvalue categories:

| Lvalue | Rule | Diagnostic boundary |
| --- | --- | --- |
| Named binding | Resolve the nearest lexical binding; it must be mutable and the value type must match exactly. | Unknown target `ARC344`; immutable target `ARC345`; type mismatch `ARC332`. |
| Array index | The collection must be an array, the index must be `int`, and the value must match the element type. | Invalid collection/index uses the existing index diagnostics. |
| String index | Readable as a `char`, but strings are immutable at the language boundary and cannot be assignment targets. | `ARC346`. |
| Member | User-defined mutable members are not part of Arc 0.1. | `ARC346`. |
| Other expression | A literal, arithmetic result, call, or conversion is not an assignable location. | Parser `ARC254`. |

Assignment changes an existing binding or array element; it never creates a
new name. The parser preserves right-associative chains such as
`first = second = value`, while the checker verifies every target and value.

## Mutability

`var` bindings and function parameters are mutable. `const` bindings and
repeat-iteration bindings are immutable. Mutability belongs to the binding,
not to the value's surface syntax: assigning a new array to a mutable binding
is permitted, but the binding's `const` status does not change. The Task 41
declaration and shadowing policy remains authoritative and is extended here
with the assignment/lvalue and read-before-initialization diagnostics.

## Definite initialization

Arc 0.1 has no uninitialized declaration form. Every `var`, `const`, and
type-first variable declaration has exactly one initializer; the initializer
is checked before the new binding is installed. A declaration therefore enters
its scope initialized, and later assignment is an update rather than a first
definition. There is no implicit zero, empty string, null, or arbitrary
sentinel value.

```arc
var total = 1;       // initialized before the next statement
total = total + 2;   // update of an existing mutable binding
const limit = 10;    // initialized and permanently read-only
```

The parser rejects `var missing;` and `int missing;` with the existing missing-
initializer diagnostics. This design makes the definite-initialization proof
explicit for the supported source forms without inventing a new declaration
syntax that would conflict with the authoritative grammar.

## Reading before initialization

An initializer cannot read its own binding when no initialized enclosing
binding exists:

```arc
var value = value + 1; // ARC353
```

The checker reports `ARC353` at the read. If an initialized outer binding is
present, the existing Task 41 shadowing rule applies instead:

```arc
var value = 3;
if (true) {
    var value = value + 1; // reads the initialized outer value
};
```

This policy separates self-read-before-initialization from Task 50's broader
declaration-before-use and name-resolution precedence corpus. It also keeps
the checker ahead of runtime: invalid source is rejected before the reference
evaluator can observe a partially initialized slot.

## Implementation boundary

`compiler/stage0/arc0/parser.py` already enforces assignment-target syntax and
right-associative parsing. `semantics.py` now tracks the binding currently
being initialized and emits `ARC353` for an invalid self-read while retaining
the Task 41 outer-binding shadowing behavior. It also preserves exact type,
mutability, and lvalue checks. `evaluator.py` executes valid named and array
index assignments and retains immutable-binding runtime protection as a
defensive boundary. This is reference-evaluator and Stage 0 front-end
evidence, not native compilation; Python remains temporary and the eventual
self-hosted Arc compiler must reproduce the same policy.

## Evidence matrix

| Task 49 requirement | Evidence | Verification |
| --- | --- | --- |
| Assignment rules | Assignment/compound-assignment policy, exact types, no mutation after rejection | `test_initialized_mutable_and_index_lvalues_execute_without_uninitialized_state` |
| Lvalue rules | Named and array-index lvalues; parser invalid-target and member/string read-only boundaries | `test_assignment_lvalue_and_mutability_boundaries_are_diagnostic` and compiler regression tests |
| Mutability | `var`/parameter versus `const`/repeat binding behavior; `ARC345` | focused negative and positive tests plus Task 41 policy |
| Definite initialization | Required initializer for every declaration; no implicit slot value | `test_read_before_initialization_and_missing_initializer_are_rejected` |
| Reading-before-initialization diagnostics | Self-reference without an initialized outer binding reports `ARC353`; outer shadowing remains valid | focused self-reference and Task 41 shadowing tests |
| Stage boundary | Separate evaluator, temporary Python Stage 0, no native claim | record/spec coverage and Stage 0 manifest `native_output: false` |

## Verification record

Task 49 is marked `verified` only after all of these pass:

- Focused Task 49 suite: 4 tests, all passed.
- Task 49 plus compiler/IR regression slice: 26 tests, all passed.
- Complete repository suite: 243 tests passed, 2 expected skips in 135.585
  seconds (`python -m unittest discover -s tests -q`).
- The unmodified `python scripts/generate_task_audit.py` passes its clean-clone
  gate and emits all 770 records; `python scripts/generate_project_board.py`
  emits 64 phases and 860 tasks; documentation links pass with
  `checked=122 local_links=53 errors=0`; `python scripts/build_stage0.py
  --check` reports `native_output: false`; toolchain validation reports
  `lock_valid: true` with native status `blocked`; and `git diff --check`
  passes.
- The active Part XL tasks remain independently classified; Task 812 is still
  `completed_out_of_sequence` and does not justify skipping Task 49.

Implementation commit: `fc1ab63444ca768a3d545051b5299d39f209ca70`
(`feat: verify task 49 assignment initialization policy`). Synchronized
evidence commit: `a0589b734e2694e454ab8e9d0ad3e95e88a348c3`
(`docs: record task 49 verification evidence`).
