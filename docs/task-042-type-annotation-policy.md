# Global Task 42 — type annotation and inference policy

Freeze explicit type annotations and the limited type-inference rules available
in 0.1.

Status: `verified`

Authoritative definition: `Arc.md:7982`

The normative policy is frozen in
[`spec/type-annotation-policy.md`](../spec/type-annotation-policy.md). Arc
0.1 requires explicit function parameter and return types and explicit
type-first declarations. `var` and `const` may omit their annotation only
when their initializer provides an exact type. Non-empty homogeneous arrays
infer their element type; empty arrays require an explicit array annotation.
Aliases are canonicalized (`int`/`i64`, `float`/`f64`), but annotations never
introduce implicit numeric widening or conversion. This limited inference rule
applies to local lexical bindings; the same front-end rule is retained for the
existing top-level binding syntax. There is no numeric widening.

## Evidence matrix

The limited type inference rule is initializer-driven and intentionally
local; it is not whole-program type inference.

| Requirement | Evidence |
| --- | --- |
| Explicit type annotations | `spec/type-annotation-policy.md`, `spec/Arc.ebnf`, `parser.py`, typed `VarDecl`/`Parameter`/`FunctionDecl` nodes, and the positive/negative focused programs. |
| Limited type inference | `semantics.py` derives unannotated binding types from initializers only; `tests/test_task_42_type_annotation_policy.py` covers scalar and homogeneous-array inference. |
| Empty-array context | Explicit `int[]` context accepts `[]`; an unannotated `[]` reports `ARC325`; the focused test covers both boundaries. |
| Exact compatibility | `same_type` preserves aliases and array element structure; `ARC318` rejects mismatched annotations and no-widening cases. |
| Function annotations | The grammar/parser require a return type and parameter types; missing forms are rejected with `ARC252`. |
| Non-native boundary | The policy, source tests, Stage 0 manifest, and separate-evaluator language keep Python temporary and make no native/self-hosting claim. |

## Verification record

`tests/test_task_42_type_annotation_policy.py` was written before this record
and the normative specification. Its initial red run had 2 failures: the
public artifacts were absent and the existing checker did not pass an
explicit array annotation as context to an empty array initializer. The narrow
semantic fix now passes that declared type as the expression context without
changing the general inference rules. Final focused, compiler/IR, complete
suite, generated-audit, documentation, Stage 0/toolchain, and clean-clone
results are:

- `python -m unittest tests.test_task_42_type_annotation_policy -q`: 4 tests,
  `OK`.
- `python -m unittest tests.test_task_42_type_annotation_policy tests.test_compiler tests.test_ir -q`: 26 tests, `OK`.
- `python -m unittest discover -s tests -q`: 217 tests, `OK`, with 2 expected
  skips.
- The committed clean-clone roadmap-audit gate passes; the generated audit,
  documentation, Stage 0/toolchain, board, and `git diff --check` results are
  recorded with the final Task 42 commit.
