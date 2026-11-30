# Arc 0.1 binding policy

## Global Task 41

Freeze variable declarations (`var`) and immutable bindings (`const`),
initialization, reassignment, and shadowing.

Status: `implemented_not_verified` pending the final Task 41 verification run.

Authoritative definition: `Arc.md:7981`

> Freeze variable declarations (`var`) and immutable bindings (`const`),
> initialization, reassignment, and shadowing.

## Declaration forms

Arc 0.1 supports these initialized binding forms:

```arc
var counter = 0;
var counter: int = 0;
const limit = 10;
const limit: int = 10;
int total = 0;
```

The first four forms are the keyword-led forms. The type-first form is the
existing mutable-variable spelling and is equivalent to `var total: int = 0`.
Every declaration requires exactly one initializer and a terminating
semicolon. A declaration without `=` is not a declaration with an implicit
zero, empty string, or null value; it is rejected by the parser. `void` cannot
be the type of a variable, as established by the Task 40 type boundary.

## Initialization

Initialization is eager and occurs exactly once when execution reaches the
declaration. The initializer is type-checked before the new binding is added to
the current scope. Therefore an initializer can read an enclosing binding with
the same name when a nested declaration shadows it:

```arc
var value = 3;
if (true) {
    var value = value + 1; // reads the enclosing value; creates 4 locally
};
```

An explicitly annotated declaration requires an exactly compatible initializer
type under the Task 39 alias rules; there are no silent numeric widenings.
`var` inference uses the initializer's type. `const` is immutable after its
initializer has completed; it is not required to be a compile-time constant.

## Mutability and reassignment

- `var` bindings may be assigned and compound-assigned after initialization.
- `const` bindings may be read but cannot be assigned or compound-assigned.
  The semantic checker reports `ARC345` for a rejected assignment.
- A failed declaration or assignment never creates or changes a binding.
- The checker enforces the rule before lowering; the reference evaluator also
  carries mutability and raises `ARC402` if an invalid program reaches runtime.

This policy concerns named bindings. Indexed assignment and loop-iteration
bindings retain their separate existing Stage 0 rules; it does not claim a
complete memory or ownership model.

## Scope and shadowing

Arc uses lexical nested scopes:

```text
global scope
├── function parameter scope
│   └── function-body scope
│       └── if/switch/loop block scope
└── another top-level function scope
```

The nearest binding wins lookup. A name may be declared once in a given scope;
redeclaring it in that same scope is rejected with `ARC320`. A declaration in a
nested scope (including a nested block) may shadow an enclosing binding,
including a function parameter;
the shadow ends when control leaves that block. The outer binding is not
mutated merely because an inner binding has the same spelling. The initializer
rule above ensures that a shadowing declaration does not read its own
uninitialized slot.

Function parameters are mutable bindings in the current Arc 0.1 subset. The
function body is a nested lexical scope, so a local declaration may shadow a
parameter; an inner control-flow block may shadow either. The full
declaration-before-use, definite-initialization, visibility, and name-resolution
precedence corpus remains covered by later Tasks 49–50; Task 41 freezes the
binding creation, mutability, and shadowing behavior exercised here.

## Compiler/evaluator boundary

`compiler/stage0/arc0/parser.py` creates `VarDecl` nodes with the binding kind,
optional annotation, and required initializer. `semantics.py` checks the
initializer before `Scope.declare`, stores mutability in `Symbol`, rejects
same-scope duplicates and immutable assignments, and resolves nested scopes
from inner to outer. `evaluator.py` mirrors the rule with nested `Environment`
objects and mutable/immutable `Binding` values. This is reference-evaluator and
Stage 0 front-end evidence, not native compilation. Python remains temporary,
the evaluator remains separate from compiler/native compilation, and no
self-hosting claim follows.

## Verification evidence

`tests/test_task_41_binding_policy.py` covers the exact record/spec/grammar,
required initializer diagnostics, mutable reassignment, immutable rejection,
same-scope duplicate rejection, positive shadowing, initializer lookup of the
outer binding, and the corresponding reference-evaluator results.
