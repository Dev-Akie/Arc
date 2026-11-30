# Global Task 57 — recursion and stack-exhaustion policy

Status: `verification_in_progress`

## Exact authoritative definition

Arc.md defines Task 57 as:

> Freeze recursion behavior and define a predictable stack-exhaustion outcome.

## Frozen Stage 0 behavior

Arc 0.1 permits direct self-recursion and mutual recursion between named
functions. Function signatures are registered before body checking, so a
recursive call can be type-checked like any other named positional call.
Each call receives a fresh child environment containing its parameter values;
returning unwinds that call and restores the caller's active depth. Recursive
calls therefore preserve the Task 55 exact-arity/exact-type call contract and
do not share local bindings accidentally.

The temporary Python Stage 0 evaluator uses a deterministic recursion guard:

- `run_source` defaults to `recursion_limit=256`.
- The entry call to `main` counts as one active function frame.
- Before entering a callee, the evaluator rejects an attempted call when
  `depth >= recursion_limit`.
- The failure is `ARC417` (`recursion limit exceeded`) at the call span; the
  callee body is not entered.
- Completed calls decrement the depth in a `finally` block, so sequential
  calls reuse the available depth after earlier recursion returns.

This is the predictable Stage 0 stack-exhaustion outcome. It is intentionally
not described as a native machine-stack guarantee: native stack size, ABI
frame layout, guard pages, operating-system signals, and a future Arc runtime
error ABI remain later native/runtime work. The recursion guard prevents the
reference evaluator from reaching an uncontrolled Python `RecursionError` for
the supported boundary.

## Worked behavior

```arc
public int factorial(int n) {
    if (n <= 1) {
        return 1;
    } else {
        return n * factorial(n - 1);
    };
};
```

`factorial(5)` creates nested frames for `5, 4, 3, 2, 1`, returns `1` at the
base case, and unwinds to `120`. A mutually recursive even/odd pair follows
the same rule: signatures are known before bodies are checked, each call gets
its own parameters, and the return value travels to the caller.

An unbounded program such as `return loop();` in `loop` does not run until the
host stack happens to fail. With the default Stage 0 guard it stops at the
documented recursion boundary with `ARC417`. A small explicit limit in tests
makes the boundary reproducible without relying on a platform's native stack
size.

## Evidence matrix

| Requirement | Evidence | Verification |
| --- | --- | --- |
| Freeze direct recursion | `evaluator.py`, this policy | terminating factorial test |
| Freeze mutual recursion | `semantics.py` signature pre-pass, `evaluator.py`, this policy | even/odd test |
| Preserve frame isolation and return unwinding | `Environment` creation and `finally` depth decrement | sequential recursive-call test |
| Predictable stack-exhaustion outcome | `recursion_limit`, `ARC417`, call-site guard | bounded-limit negative test |
| Keep the native boundary honest | this record and `spec/runtime-semantics.md` | explicit no-native-stack claim |

## Verification boundary

The verified implementation is the temporary Python Stage 0 front end and
separate reference evaluator. It does not claim native compilation, a native
machine-stack limit, permanent Python, evaluator/native equivalence, or Arc
self-hosting.
