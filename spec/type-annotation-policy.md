# Arc 0.1 type annotation and inference policy

## Global Task 42

Freeze explicit type annotations and the limited type-inference rules available
in 0.1.

Status: `implemented_not_verified` pending the final Task 42 verification run.

Authoritative definition: `Arc.md:7982`

## Annotation sites

Arc 0.1 requires explicit types at these declaration sites:

```arc
int add(int left, int right) { return left + right; };
var count: int = 1;
const limit: int = 10;
int total = count;
```

Function return types and parameter types are never inferred. The type-first
variable form (`Type name = expression;`) is always explicitly annotated. A
keyword-led `var` or `const` declaration may carry an optional annotation
after its name. The conversion form `expression -> Type` is also explicit; it
is not a type-inference mechanism.

Every annotation names a type in the frozen Arc 0.1 registry. Array types use
`T[]` and cannot use `void` as their element type. An annotation is checked
against the initializer's actual type. The match is exact under the existing
canonical aliases (`int`/`i64` and `float`/`f64`) and exact array element
structure. There is no numeric widening: there is no implicit widening,
narrowing, boxing, union construction, or conversion merely because an
annotation is present.

An explicit array annotation supplies the only contextual type accepted by the
Stage 0 checker: it can type an empty array literal, for example
`var values: int[] = [];`. A non-array annotation cannot make `[]` valid.

## Limited inference

The limited type inference rule is initializer-driven and intentionally
local; it is not whole-program type inference.

Inference is initializer-driven and deliberately small:

- An unannotated `var` or `const` binding takes the exact type returned by its
  initializer. `const` changes mutability, not the inference rule.
- Integer, floating, boolean, string, and character literals use the existing
  default Stage 0 types `int`, `float`, `bool`, `string`, and `char`.
- A non-empty array literal infers a homogeneous array type from its first
  element and requires every later element to have that same type.
- An empty array literal has no element evidence and therefore requires an
  explicit array annotation. It is not inferred as `void[]`, `unknown[]`, or
  an implementation-defined default.
- Inference does not use later assignments, control-flow joins, call sites,
  parameter positions, return statements, or an enclosing function's result.
  Function parameters and return types remain explicit.
- A value can change type only through an explicit `-> Type` conversion whose
  source/target pair is permitted by the existing conversion rules.

For example, `var answer = 1; answer = 2.0;` is rejected because the binding
has already been inferred as `int`; it is not silently widened to `float`.
Likewise, `var answer: float = 1;` is rejected rather than changing the
literal's type by assignment context.

## Diagnostics and implementation boundary

`semantics.py` resolves an explicit annotation before checking its initializer
so the annotation can provide the empty-array context, then requires exact
compatibility. Unknown or invalid type references use the existing `ARC300`/
`ARC301` diagnostics; an explicit initializer mismatch is `ARC318`; an empty
array without context is `ARC325`; and heterogeneous array elements are
`ARC326`. `parser.py` and `spec/Arc.ebnf` enforce the declaration sites and
the required function annotations before semantic checking.

The reference evaluator receives declarations that have passed this semantic
boundary and evaluates the same initializer-driven values. It remains a
separate semantic oracle; this policy does not claim native compilation,
permanent Python implementation, evaluator/native equivalence, or
self-hosting. The current typed IR supports local declarations; global
variables remain an explicit later lowering limitation (`ARC501`).
