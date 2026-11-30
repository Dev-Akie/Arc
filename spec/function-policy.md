# Arc 0.1 function policy

## Global Task 55

Freeze function declaration syntax, parameter order, return types, calls, and
`return` behavior.

Status: `verified`

The Stage 0 grammar uses the type-first declaration:

```ebnf
FunctionDeclaration = [ Visibility ] Type Identifier "(" [ ParameterList ] ")" Block ";" ;
ParameterList       = Parameter { "," Parameter } ;
Parameter           = Type Identifier ;
Visibility          = "public" | "private" | "protected" | "internal" ;
```

Return types are explicit; the return type precedes the function name, and every parameter is `Type name` in
source order, and the complete declaration requires `};`. The entry point is
exactly `public int main()` with no parameters. The obsolete `function` keyword
is rejected with `ARC200`; the Stage 0 subset does not add declaration-level
arrow return syntax, default/named/variadic parameters, or overloads.

Non-`void` functions require a compatible return value on every checker-
accepted path (`ARC308`); bare return is `ARC310`, a value from `void` is
`ARC311`, and a mismatched value is `ARC312`. A `void` function may fall
through or execute bare `return;`. Executing return exits the current function
immediately and gives its value to the caller.

Calls use a named function and positional arguments. Unknown functions report `ARC340`, a bare
function name reports `ARC323`, wrong arity reports `ARC341`, and an argument
type mismatch reports `ARC342`. Function signatures are registered before body
checking, so valid forward calls are supported deterministically. Duplicate
functions report `ARC302`, duplicate parameters report `ARC307`, and a missing
complete declaration semicolon reports `ARC208`.

The exact grammar remains synchronized with `spec/Arc.ebnf` and
`spec/type-system.md`. This policy is temporary Python Stage 0 and separate
reference-evaluator evidence, not native compilation, permanent Python,
evaluator/native equivalence, or self-hosting.

## Global Task 56 — overloading boundary

Task 56 explicitly permits deferral when deterministic resolution is not fully
specified. Arc 0.1 therefore has no function overloading in the Stage 0
subset: function names are unique within the source unit and a duplicate name
reports `ARC302`, even when parameter types differ. No candidate ranking,
implicit-conversion selection, generic specialization, method dispatch,
default-argument selection, or variadic overload rule is implied. The policy
remains `deferred`, not `verified`, until a deterministic 0.1 resolution
contract is authored and tested.
