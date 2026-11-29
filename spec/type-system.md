# Arc 0.1 type system

## Types

The first slice supports `int` (checked signed 64-bit), `float` (IEEE-754-like 64-bit), `bool`, `string`, `char`, `void`, and one-dimensional arrays written `T[]`.

`var` infers its type from its initializer. `const` creates a binding that cannot be reassigned. Explicit declarations must match their initializer type; there are no silent numeric widenings.

## Expressions

- Arithmetic requires two `int` operands or two `float` operands. `string + string` concatenates.
- Equality requires matching types. Ordering requires matching numeric types or matching strings.
- `&&`, `||`, and `!` require `bool` and use short-circuit evaluation.
- Conditions in `if`, `while`, `do while`, and switch guards require `bool`.
- Array indexes require `int`; indexing returns the element type. `.length` returns `int`.
- `print(value)` returns `void`; `input(prompt)` returns `string`.
- `expression -> Type` is explicit conversion. The implemented safe forms are numeric-to-numeric, numeric-to-string, string-to-numeric, char-to-string, and string-to-char. Fallible text conversions report a runtime conversion error.

## Functions

Function declarations use the latest normative type-first form:

```arc
public int add(int left, int right) {
    return left + right;
};
```

Every non-void function must return a compatible value on the paths accepted by the Stage 0 checker. The required entry point is `public int main()` with no parameters.
