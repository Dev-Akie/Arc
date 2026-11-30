# Global Task 55 — function and return policy

Status: `verified`

## Exact authoritative definition

Arc.md defines Task 55 as:

> Freeze function declaration syntax, parameter order, return types, calls, and `return` behavior.

This record preserves the exact definition. The frozen implementation boundary
uses Arc's latest normative type-first syntax from the revision 1.6 rules and
the Arc 0.1 Stage 0 grammar. It does not revive older `function`-keyword
examples or broaden the Stage 0 subset. The reference evaluator remains
separate from compiler/native compilation; this record is not native
compilation and does not describe interpretation as native compilation.

## Frozen function contract

### Declaration syntax and parameter order

The canonical declaration is:

```arc
[visibility] ReturnType name(Type parameter, ...) {
    statements;
};
```

The supported visibility words are `public`, `private`, `protected`, and
`internal`; no visibility means `internal`. The return type comes before the
function name. Every parameter is written as `Type name`, in source order, and
the declaration ends with `};`. A duplicate function name is rejected
(`ARC302`), and a duplicate parameter in one function is rejected (`ARC307`).
The required entry point remains exactly `public int main()` with no
parameters, as frozen by Task 38.

The Stage 0 subset intentionally rejects the obsolete `function` declaration
keyword (`ARC200`), declaration-level `->` return syntax, default/named
parameters, variadic parameters, methods, overloads, and anonymous callable
forms. Those broader Arc features remain separate roadmap work; this policy
does not redefine them as implemented.

### Return types and return behavior

Return types are explicit in the Stage 0 function declaration; explicit return
types are part of the frozen syntax. A non-`void`
function must return a compatible value on every path accepted by the checker
(`ARC308`); a bare `return;` is invalid in such a function (`ARC310`). A
`void` function may omit a return or use bare `return;`, but it may not return a
value (`ARC311`). A returned expression whose type does not exactly match the
declared result is rejected (`ARC312`). Executing `return` immediately exits
the current function and supplies its value to the caller. The evaluator's
entry-point result must be an `int` (`ARC404` at the runtime boundary, with
`public int main()` enforced statically).

Branch paths are checked conservatively: an `if` without a guaranteed final
path does not satisfy a non-void return requirement, while an `if`/`else` whose
branches all return does. Calls and returns retain the caller/callee type
contract; function signature registration occurs before body checking so
forward calls are deterministic.

### Calls

Calls use a named function followed by a positional argument list:

```arc
var answer = add(20, 22);
```

The callee must be a known named function (`ARC340` for an unknown function;
`ARC323` for using a function name as a value). The argument count must match
the parameter count (`ARC341`), and each argument must exactly match its
corresponding parameter type (`ARC342`). Built-in `print` and `input` retain
their separately frozen signatures. The Stage 0 evaluator and typed IR both
preserve declaration order, argument order, and returned values.

## Evidence matrix

| Requirement | Evidence | Verification |
| --- | --- | --- |
| Type-first declaration and parameter order | `parser.py`, `ast.py`, `spec/Arc.ebnf`, `spec/type-system.md` | `test_type_first_declarations_parameter_order_calls_and_returns_execute` and syntax-negative test |
| Explicit return types and return-path rules | `semantics.py`, `spec/type-annotation-policy.md` | `test_forward_calls_and_complete_return_paths_are_checked` and return diagnostic matrix |
| Calls, arity, and argument types | `semantics.py`, `evaluator.py`, `lowering.py` | `test_return_type_arity_and_duplicate_diagnostics_are_stable` |
| Immediate return behavior and void functions | `evaluator.py`, typed IR return terminators | valid execution and evaluator/IR differential tests |
| Complete declaration boundary | parser `ARC208`, formatter | `test_type_first_and_complete_function_semicolon_are_the_only_frozen_form` and formatter test |
| Compiler-side signatures and calls | `lowering.py`, `ir.py` | `test_formatter_and_typed_ir_preserve_function_signatures_and_calls` |
| Stage boundary | Python Stage 0 and separate reference evaluator only | this record and explicit non-native wording |

## Verification boundary

The focused tests exercise the frozen syntax, semantic diagnostics, reference
evaluator behavior, formatter round trips, function signatures, typed-IR calls,
and evaluator/IR agreement for the supported subset. Python remains a
temporary Stage 0 bootstrap; the evaluator is not the compiler and no native
compilation, permanent-Python, evaluator/native-equivalence, or self-hosting
claim is made. Native code generation and eventual Arc self-hosting remain
later roadmap work.

## Verification record

The Task 55 focused suite passed 7/7 tests. The compiler/IR regression slice
(`tests.test_task_55_functions`, `tests.test_compiler`, and `tests.test_ir`)
passed 29/29 tests in 0.412 seconds. The complete repository suite passed
281 tests with `OK` in 158.218 seconds, and `tests.test_roadmap_audit` passed
4/4 tests in 71.341 seconds.

Repository gates also passed: documentation links reported
`checked=131 local_links=53 errors=0`; the Stage 0 check reported
`native_output=false`; toolchain validation reported `lock_valid=true` with
native status `blocked`; the unmodified audit generator passed its clean-clone
gate and emitted 770 individual records; the project-board generator emitted
64 phases and 860 task cards; and `git diff --check` passed.

This verification covers the exact Task 55 subset through the temporary
Python Stage 0 front end and the separate reference evaluator. It does not
claim native compilation, permanent Python, evaluator/native equivalence, or
self-hosting. Function overloading is explicitly deferred by Task 56 until a
deterministic 0.1 resolution policy is specified.

Implementation commit: `b464e0f985e74092594916a1cb0f95d7b94c5985`
(`feat: verify task 55 function policy`).
Synchronized evidence commit: `e98425cecc1679ca65684d99782b7c1e1d7e74ca`
(`docs: record task 55 verification evidence`).
