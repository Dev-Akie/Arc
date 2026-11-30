# Arc 0.1 binding policy

## Global Task 41

Freeze variable declarations (`var`) and immutable bindings (`const`),
initialization, reassignment, and shadowing.

Status: `verified`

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

## Global Task 49 — assignment and definite-initialization policy

The authoritative Task 49 definition is:

> Freeze assignment rules, lvalue rules, mutability, definite initialization, and reading-before-initialization diagnostics.

Arc 0.1 applies the following rules on top of the Task 41 binding contract:

- Assignment expressions use the Task 44 assignment row and are
  right-associative. The right-hand side must have the target's exact type;
  compound assignment applies the corresponding frozen operator and then
  stores the result.
- A named lvalue is a binding resolved by lexical lookup. It must be mutable;
  `var` bindings and function parameters are mutable, while `const` bindings
  and repeat-iteration bindings are not. Assignment changes the nearest
  existing binding and never creates a new binding.
- An array index is an lvalue when the collection is an array and the assigned
  value has the element type. String indexing is read-only, and user-defined
  member assignment is outside the Arc 0.1 subset and reports `ARC346`.
  Invalid assignment syntax is rejected by the parser with `ARC254`; unknown
  named targets use `ARC344`; immutable targets use `ARC345`.
- Every Arc 0.1 declaration has exactly one initializer. There is no
  uninitialized local slot or implicit zero/empty/null value, so the checker
  establishes definite initialization at declaration and does not allow a
  later assignment to retroactively declare a name.
- A binding cannot be read from its own initializer when no initialized
  enclosing binding exists. The checker reports `ARC353` (`binding ... is read
  before initialization`) for that case. A nested declaration may still read
  an already initialized enclosing binding with the same spelling, as frozen
  by Task 41. The broader declaration-before-use and name-resolution
  precedence corpus remains Task 50.
- A rejected assignment has no observable mutation. The semantic checker
  rejects invalid assignments before the reference evaluator runs; the
  evaluator's `Binding`/environment path is evidence for the valid subset and
  is not native compilation.

The implementation boundary is explicit: `semantics.py` tracks a declaration's
initializer while checking it and emits `ARC353` for a self-read without an
enclosing initialized symbol. `parser.py` enforces assignment lvalue syntax,
and `evaluator.py` executes the accepted named and array-index assignments.
Python remains the temporary Stage 0 bootstrap; the reference evaluator remains
separate from compiler/native compilation, and this policy does not claim
native compilation, evaluator/native equivalence, or self-hosting.

## Global Task 50 — scope, visibility, and name-resolution policy

The authoritative Task 50 definition is:

> Freeze scope nesting, visibility, declaration-before-use rules, and name-resolution precedence.

### Scope nesting

Arc 0.1 uses lexical scopes with this relationship:

```text
compilation unit
├── module-level value scope (global variables)
└── function scope
    ├── parameter bindings
    └── function-body/block scopes
        └── nested if/switch/loop block scopes
```

Each block creates a child scope. The nearest binding with a matching name
wins, and a child declaration may shadow an outer value until control leaves
that block. The child does not leak after the block. Loop iteration names are
created in the loop's child scope and remain immutable under Task 49.

### Visibility

Functions are top-level declarations in the single Stage 0 compilation unit.
`public` marks an externally visible/exported function and is required for the
`main` entry point. `private`, `protected`, and `internal` are non-exported
module visibility markers; because imports, multiple modules, and inheritance
are not in the Arc 0.1 Stage 0 subset, all four spellings are callable from
within the same compilation unit. Cross-module visibility enforcement belongs
to the later module/package work and is not silently claimed here.

### Declaration-before-use

Value declarations are sequential. A local or global variable is visible only
after its declaration has been checked and installed; a later assignment does
not create a name. Reading one before declaration produces `ARC324`, while a
self-read during its own initializer is the Task 49 `ARC353` case.

Function signatures are collected before function bodies are checked. A
function may therefore be called before its textual declaration and may call
itself recursively. Duplicate function names remain `ARC302`. This deliberate
two-namespace distinction makes function forward references compatible with
sequential value initialization.

### Name-resolution precedence

For value expressions, lexical bindings resolve nearest-first through the
current block, function parameters, and module-level values. A bare function
name is not a value and reports `ARC323`; it must be called. For calls, the
built-in `print`/`input` names are recognized first, then the module function
namespace is consulted. A value binding and a function may share a spelling:
the value wins in a value expression, while the function namespace resolves a
call. Unknown names/callees report the existing `ARC324`/`ARC340` diagnostics.

The implementation evidence is `Scope.lookup` and the checker’s first pass
over `FunctionDecl` signatures in `compiler/stage0/arc0/semantics.py`, with
matching `Environment` and function-map lookup in `evaluator.py`. This is the
temporary Python Stage 0 reference path; the reference evaluator remains
separate from compiler/native compilation, and this policy is not native
compilation, evaluator/native equivalence, or self-hosting.
