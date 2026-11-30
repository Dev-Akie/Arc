# Global Task 41 — binding policy

Freeze variable declarations (`var`) and immutable bindings (`const`),
initialization, reassignment, and shadowing.

Status: `verified`

Authoritative definition: `Arc.md:7981`

> Freeze variable declarations (`var`) and immutable bindings (`const`),
> initialization, reassignment, and shadowing.

The normative rule is in [`spec/binding-policy.md`](../spec/binding-policy.md).
The policy freezes the four initialized keyword-led forms (`var`/`const`, with
or without an annotation) plus the existing type-first mutable form. It
requires an initializer, evaluates it before declaring the new binding, and
rejects missing initializers. `var` can be reassigned; `const` cannot. Duplicate
names in one lexical scope (the same scope) are rejected with `ARC320`, while a
nested scope (including a nested block) may shadow an enclosing binding and
resolve the nearest name first. A shadowing
initializer reads the enclosing binding rather than its own not-yet-created
slot.

## Evidence matrix

| Requirement | Evidence |
| --- | --- |
| `var` declarations | `spec/Arc.ebnf`, `parser.py`, `VarDecl`, the policy spec, and the positive focused program. |
| Immutable `const` bindings | `VarDecl.is_const`, `Symbol.mutable`, evaluator `Binding.mutable`, `ARC345`/`ARC402`, and the negative/positive focused tests. |
| Initialization | Grammar/parser require `= Expression`; the checker evaluates/checks the initializer before declaration; missing-initializer tests cover keyword-led and type-first forms. |
| Reassignment | Mutable `var` and type-first bindings are reassigned and compound-assigned in the passing evaluator test; `const` reassignment is rejected. |
| Shadowing | Nested `if` scope, nearest-name lookup, outer-binding initializer behavior, and scope exit are exercised by the focused evaluator comparison. |
| Same-scope safety | `Scope.declare` rejects duplicate names with `ARC320`; the focused negative test verifies it. |

## Verification record

`tests/test_task_41_binding_policy.py` was authored before the final audit gate
and exercises the existing parser/checker/evaluator behavior alongside the
public policy artifacts. Verification evidence is:

- `python -m unittest tests.test_task_41_binding_policy -q`: 4 tests, `OK`.
- `python -m unittest tests.test_task_41_binding_policy tests.test_compiler tests.test_ir -q`: 26 tests, `OK`.
- `python -m unittest discover -s tests -q`: 213 tests, `OK`, with 2 expected skips.
- `python scripts/generate_task_audit.py`: 770 individual records, including
  Task 41 `verified`.
- The repository-level documentation, Stage 0, toolchain, board, clean-clone,
  and `git diff --check` gates are recorded with the final task commit.
