# Arc 0.1 type system

## Arc 0.1 primitive inventory

Global Task 39 freezes the following primitive types for Arc 0.1:

| Family | Exact type names | Meaning |
| --- | --- | --- |
| Boolean | `bool` | `true` or `false` |
| Signed integers | `i8`, `i16`, `i32`, `i64`, `i128` | Two's-complement signed integers with the named width |
| Unsigned integers | `u8`, `u16`, `u32`, `u64`, `u128` | Non-negative integers with the named width |
| Binary floating point | `f32`, `f64` | IEEE-754 binary floating-point values with the named precision |
| Text | `string` | UTF-8 text with Arc-defined scalar/indexing semantics |

The beginner-facing spellings `int` and `float` remain part of the existing
Arc syntax. `int` is the stable spelling for the signed 64-bit alias `i64`,
and `float` is the stable spelling for the `f64` alias. They are kept as
distinct source spellings where a contract requires an exact spelling;
in particular, Task 38 requires the entry point to be written exactly as
`public int main()`, not `public i64 main()`.

The Stage 0 front end registers every frozen name and checks fixed-width types
in declarations and function signatures. Its current IR representation erases
integer widths to the bootstrap `int` lane and floating widths to the bootstrap
`float` lane; width-specific range, overflow, rounding, and native ABI behavior
remain later numeric-semantics/backend work. This boundary is explicit and is
not a claim that the temporary Python bootstrap is Arc's permanent compiler.

## Global Task 40 membership decisions

Task 40 closes the type-surface ambiguity left by the primitive inventory:

| Subject | Arc 0.1 status | Normative rule |
| --- | --- | --- |
| `char` | Included | A Unicode scalar value; string indexing returns `char`. It is not a byte or UTF-16 code unit. |
| `byte` | Deferred | There is no distinct `byte` type spelling in Arc 0.1. Numeric byte-sized values use `u8` until a later byte-oriented API and representation are specified. |
| `void` | Included | The canonical no-value return type for action-only functions; `print` returns `void`. |
| `unit` | Deferred as a separate spelling | Arc 0.1 does not add `unit` as an alias; `void` is the canonical action-only result type. |
| `null` | Deferred | Arc 0.1 has no null literal, nullable type, or implicit null value. |

The implementation and grammar intentionally recognize `char` and `void` while
rejecting `byte`, `unit`, and `null` as type/value spellings. The complete
rationale and evidence matrix are in
`docs/task-040-type-membership-decisions.md`. These decisions define the Arc
0.1 source boundary only; they do not claim native compilation, permanent
Python implementation, evaluator/native equivalence, or self-hosting.

One-dimensional arrays are written `T[]` for any non-`void` element type.

The complete Arc 0.1 binding contract is frozen in
`spec/binding-policy.md` by Global Task 41. In summary, `var` infers its type
from a required initializer and can be reassigned; `const` creates a binding
that cannot be reassigned; explicit declarations must match their initializer
type; duplicate names in one scope are rejected; and nested scopes resolve the
nearest binding first. There are no silent numeric widenings.

Global Task 42 freezes the annotation and inference boundary in
`spec/type-annotation-policy.md`: function parameters, function returns, and
type-first declarations are explicit; only `var`/`const` initializers provide
inference; non-empty arrays infer homogeneous element types; empty arrays need
an explicit array annotation; and annotations never introduce implicit numeric
widening or conversion.

## Expressions

- Arithmetic requires two matching numeric operands from the frozen integer or
  floating-point families. `string + string` concatenates. The exact overflow,
  division, and floating-point behavior is frozen by later semantic tasks.
- Equality requires matching types. Ordering requires matching numeric types or matching strings.
- `&&`, `||`, and `!` require `bool` and use short-circuit evaluation.
- Conditions in `if`, `while`, `do while`, and switch guards require `bool`.
- Array indexes require an integer type; indexing returns the element type.
  `.length` returns the stable `int` alias.
- `print(value)` returns `void`; `input(prompt)` returns `string`.
- `expression -> Type` is explicit conversion. The implemented safe forms are numeric-to-numeric, numeric-to-string, string-to-numeric, char-to-string, and string-to-char. Fallible text conversions report a runtime conversion error.

## Functions

Function declarations use the latest normative type-first form:

Global Task 55 freezes the complete Stage 0 function boundary in
`spec/function-policy.md`, including parameter order, explicit return types,
positional named calls, and `return` behavior.

```arc
public int add(int left, int right) {
    return left + right;
};
```

Every non-void function must return a compatible value on the paths accepted by the Stage 0 checker. The required entry point is `public int main()` with no parameters.
