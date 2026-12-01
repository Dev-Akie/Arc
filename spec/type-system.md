# Arc 0.1 type system — normative Global Task 63 extract

## Exact authoritative definition

Global Task 63 is:

> Write `spec/type-system.md` with every 0.1 type and conversion rule.

`Arc.md` remains authoritative. This file collects the Arc 0.1 type names,
identity rules, binding rules, expression typing rules, and explicit conversion
rules established by the earlier primitive, membership, binding, annotation,
operator, numeric, string, and function decisions. A later compiler stage may
refine representation only through an explicit language decision; it may not
silently add a conversion or change a type's meaning.

## Primitive type inventory

The following are the complete Arc 0.1 primitive names. Width and precision
are part of type identity, not platform-dependent aliases.

| Family | Type names | Value model |
| --- | --- | --- |
| Boolean | `bool` | Exactly `true` or `false`. |
| Signed integer | `i8`, `i16`, `i32`, `i64`, `i128` | Two's-complement; width `n` has range `-2^(n-1)` through `2^(n-1)-1`. |
| Unsigned integer | `u8`, `u16`, `u32`, `u64`, `u128` | Non-negative; width `n` has range `0` through `2^n-1`. |
| Binary floating point | `f32`, `f64` | IEEE-754 binary32/binary64, including signed zero, subnormals, infinities, and NaN. |
| Text | `string` | UTF-8 text indexed by Unicode scalar value. |
| Character | `char` | One Unicode scalar, excluding surrogates and values above `U+10FFFF`. |
| No value | `void` | Action-only function result; it has no value and cannot be a variable or array element type. |

### Stable aliases and deferred names

`int` is the stable signed 64-bit (`i64`) spelling and `float` is the stable
binary64 (`f64`) spelling. They compare equal to their canonical forms for
ordinary compatibility. The entry point retains its exact source spelling:
`public int main()`, not `public i64 main()`.

`byte` is deferred as a distinct type because byte-sized numeric values use
`u8`; `unit` is deferred as a separate spelling because `void` is canonical;
and `null` is deferred because Arc 0.1 has no nullable type, null literal, or
implicit null value. These are decisions, not silently accepted aliases.

## Type identity and canonical aliases

Arc canonicalizes `int` to `i64` and `float` to `f64`, then compares primitive
names exactly. Arrays compare structurally by recursively comparing element
types. Consequently:

```text
int == i64       true       float == f64      true
i32 == u32       false      f32 == f64       false
int[] == i64[]   true       int[] == float[] false
```

Different widths, signedness, floating precision, and primitive families are
not equal merely because a host representation can hold the same value. There
is no implicit numeric promotion. There is no implicit numeric widening.

## Arrays

The one-dimensional spelling is `T[]`, for any non-`void` primitive `T`.
Arrays are homogeneous: a non-empty literal infers its element type from the
first item and every later item must match exactly. An empty literal requires
an explicit context such as `var values: int[] = [];`. `void[]` is invalid
(`ARC301`). Indexing an array requires an integer index and returns `T`;
`array.length` returns `int`. Arrays have identity-only conversions: there is
no covariance, implicit element-wise conversion, nested-array syntax, or
array-to-string conversion in the Arc 0.1 source surface.

## Bindings, annotations, and inference

Function parameters, function return types, and type-first declarations are
explicit:

```arc
public int add(int left, int right) { return left + right; };
var count: int = 1;
const limit: int = 10;
int total = count;
```

`var` and `const` may omit an annotation only when their initializer supplies
an exact type. Every binding has exactly one initializer; there is no implicit
zero, empty string, or null value. `var` and function parameters are mutable;
`const` is immutable after initialization. Inference is initializer-driven and
local, not whole-program inference:

- unsuffixed integer and floating literals default to `int` and `float`;
- boolean, string, and character literals default to `bool`, `string`, and
  `char`;
- non-empty arrays infer a homogeneous element type;
- empty arrays require an explicit array annotation; and
- later assignments, call sites, returns, control-flow joins, and enclosing
  function types do not widen or change an inferred binding.

Annotations check exact compatibility and never introduce implicit numeric
widening or conversion. `var value = 1; value = 2.0;` and `var values = [];`
are therefore rejected.

## Expression typing

The checker computes one Arc type for each accepted expression. `unknown` is
an internal recovery type, not a source type.

| Form | Requirement | Result |
| --- | --- | --- |
| Literal | Literal and suffix rules | `int`, `float`, `bool`, `string`, or `char` by default; an approved suffix selects its fixed-width type in a complete typed implementation. |
| Unary `+`, `-` | Numeric operand | Same numeric type. |
| Unary `!` | `bool` operand | `bool`. |
| `+`, `-`, `*`, `/`, `%` | Matching numeric operands; `string + string` is the concatenation exception | Matching numeric type or `string`. |
| `<`, `<=`, `>`, `>=` | Matching numbers or strings | `bool`. |
| `==`, `!=` | Matching types | `bool`, with NaN behavior from `spec/numeric-semantics.md`. |
| `&&`, `||`, `and`, `or` | `bool` operands | `bool`, short-circuiting in the frozen evaluation order. |
| `&`, `\|`, `^`, `<<`, `>>` | Matching integer types | Matching integer type; no implicit signedness/width promotion. These are selected 0.1 rules even though Stage 0 execution remains later work. |
| Assignment/compound assignment | Mutable lvalue and exact right-hand type | Target type. |
| Named call | Exact positional arity and types | Declared return type. |
| `print(value)` | One supported value | `void`. |
| `input([string])` | Zero or one string prompt | `string`. |
| `array[index]` | Integer index | Element type. |
| `string[index]` | Integer index | `char`. |
| `array.length`/`string.length` | Array or string receiver | `int`. |
| `expression -> Type` | Allowed explicit conversion | Target type. |

Conditions in `if`, `switch` guards, `while`, and `do while` require `bool`.
Switch patterns match the switch expression exactly. A non-`void` function
returns a compatible value on every checker-accepted path; a `void` function
uses a bare return only. `int + float`, `i32 + u32`, and `bool + int` are not
made valid by an operator.

## Explicit conversion rules

The only source conversion syntax is postfix `expression -> Type`. It is
explicit, type-checked, and produces the target type. It is not annotation,
inference, promotion, or permission to reinterpret bits.

| Source | Target | Rule |
| --- | --- | --- |
| Any type | Same type | Identity; arrays require identical element structure. |
| Integer or floating type | Integer or floating type | Explicit only; target width, signedness, precision, range, rounding, and overflow apply. |
| Numeric type | `string` | Explicit decimal numeric formatting; float special formatting follows `spec/numeric-semantics.md`. |
| `char` | `string` | Explicit one-scalar string conversion. |
| `string` | Numeric type | Explicit parsing under the target numeric rules; invalid/out-of-range text fails at runtime. |
| `string` | `bool` | Explicit trimmed `true`/`false`; other text fails at runtime. |
| `string` | `char` | Explicit only for exactly one Unicode scalar. |
| `bool` | Numeric type or `string` | Not a source conversion. Boolean formatting is a display concern, not a truth-to-number/string conversion. |
| `void` | Any value type | Not allowed; `void` has no value. |
| Any value type | `void` | Not allowed as a value conversion; action-only calls already have `void` result type. |
| Array | Different-element array | Not allowed; no covariance or implicit element-wise conversion. |
| Any type | `byte`, `unit`, or `null` | Not applicable because those names are deferred, not Arc 0.1 types. |

The conversion classes named by this matrix are deliberately explicit:
numeric-to-numeric, numeric-to-string, string-to-numeric, string-to-bool,
string-to-char, and char-to-string. No other source conversion is implied by
the existence of a host-language cast or display operation.

### Numeric conversion behavior

Integer-to-integer conversion applies the target range and signedness;
integer-to-floating rounds to the target IEEE format; floating-to-integer
truncates toward zero only for finite in-range values; and floating-to-
floating rounds to target precision. `string -> int` uses the signed `int`
range, and `string -> float`/`f64` accepts the finite and documented special
spellings. No host-language arbitrary precision, silent wraparound, or
implicit narrowing may leak into the Arc contract.

### Conversion diagnostics

The checker rejects an invalid pair with `ARC335`. The current separate Stage 0
reference evaluator uses `ARC426` for bool-to-int, `ARC427` for non-finite or
out-of-range float-to-int, `ARC428` for invalid int text, `ARC429` for
bool-to-float, `ARC430` for invalid/out-of-range float text, `ARC431` for
invalid bool text, `ARC432` for text-to-char of the wrong scalar length, and
`ARC433` when the temporary evaluator lacks a target representation. `ARC350`
records the current fixed-width numeric suffix boundary in the bootstrap.

`ARC433` and `ARC350` are honest implementation limitations, not extra source
conversions. A width-preserving native implementation must implement the
matrix above and preserve its range/rounding rules.

## Type-related diagnostic catalogue

`ARC300` unknown type; `ARC301` invalid `void[]`; `ARC306` non-canonical main
return spelling; `ARC318` annotation mismatch; `ARC319` variable `void`;
`ARC321` out-of-range default integer; `ARC325` untyped empty array; `ARC326`
heterogeneous array; `ARC328` mismatched numeric arithmetic; `ARC329`/`ARC330`
invalid comparison; `ARC331`/`ARC332` invalid compound/ordinary assignment;
`ARC333`/`ARC334` invalid index/member; `ARC335` invalid explicit conversion;
`ARC342` call argument mismatch; `ARC348`/`ARC349` invalid boolean condition or
integer index; `ARC350`/`ARC352` bootstrap numeric boundaries; and `ARC353`
read-before-initialization.

## Examples and common mistakes

This is valid because both conversions are explicit and the array is
homogeneous:

```arc
public f64 average(int total, int count) {
    return (total -> f64) / (count -> f64);
};
public int main() {
    var values: int[] = [1, 2, 3];
    var parsed = ((values[0] -> string) -> int);
    return parsed;
};
```

These are invalid: `var number = 1; number = 1.0;` (no implicit widening),
`var empty = [];` (no element context), `true -> string` (no boolean-to-string
source conversion), `int[]` initialized by `[1, 2.0]` (heterogeneous), and
`void[]` (no-value types cannot be elements).

Do not confuse a type alias with a promotion, a lexer-recognized fixed-width
suffix with implemented fixed-width execution, an evaluator display helper
with a source conversion, or a reference-evaluator result with native code
generation.

## Implementation and verification boundary

`spec/Arc.ebnf`, `parser.py`, and `ast.py` parse type names, array suffixes,
and `-> Type`. `compiler/stage0/arc0/semantics.py` provides `ArcType`, the
registry, canonical aliases, structural array identity, expression typing,
and `valid_conversion`. `evaluator.py` executes the bounded `int`/`float`/
text/char subset, while `lowering.py` emits typed conversion operations for
the tested IR subset.

The Python implementation is strictly the temporary Python Stage 0 bootstrap.
The separate reference evaluator remains separate from the actual compiler and
is not native compilation; this document is not native compilation evidence.
Current typed IR erases integer and floating widths (the current IR is
width-erased), fixed-width suffix execution remains an explicit `ARC350` boundary,
and no native ABI or self-hosting claim follows from this document. Native
code generation, width-preserving backends, the compiler written in Arc, and
genuine self-hosting remain later roadmap work.

## Verification boundary

Task 63 is a specification/conformance task. Its focused tests must confirm
the exact definition, complete inventory and deferred decisions, conversion
matrix, checker alignment, supported reference conversions, negative
diagnostics, and the explicit temporary/non-native boundary. Full-suite,
generated-audit, documentation, toolchain, clean-clone, and `git diff --check`
gates are required before this task is marked `verified`.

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
