# Arc 0.1 runtime semantics

## Program entry and process status

The exact Arc 0.1 entry point is:

```arc
public int main() {
    return 0;
};
```

`main` must be public, must have the exact return type `int`, and must declare
no parameters. The returned `int` value becomes the process exit code. `0`
conventionally indicates success; nonzero values are available to communicate
failure or another caller-defined status. The compiler rejects a missing,
non-public, parameterized, or non-`int` `main` with the stable `ARC303`–`ARC306`
diagnostics.

The Stage 0 reference evaluator calls this entry point with no arguments and
exposes the returned value as `EvaluationResult.exit_code`. The Stage 0 CLI's
`run` command returns that value to the host process. This is a semantic
reference boundary, not a claim that Stage 0 produces a native executable.

## Other runtime rules

- `main` is called with no arguments. Its `int` result becomes the process exit code.
- `print` writes one value followed by a newline. `input` reads one line after writing its prompt without an extra newline.
- Runtime errors are reported with a stable Arc error code and a source location when available. The development CLI exits nonzero.
- The Stage 0 evaluator enforces a step limit and recursion limit so malformed or intentionally infinite test programs cannot hang the compiler process.
- This evaluator is a semantic oracle for the future native backend. It is not the final Arc runtime contract for allocation, concurrency, or platform integration.

## Global Task 57 — recursion and stack exhaustion

Freeze recursion behavior and define a predictable stack-exhaustion outcome.

The Stage 0 subset permits direct self-recursion and mutual recursion. Function
signatures are registered before body checking, and every call receives a
fresh child environment for its parameters. Returning unwinds the call and
restores the evaluator's active depth.

The temporary evaluator defaults to `recursion_limit=256`, counts the `main`
entry frame, and checks `depth >= recursion_limit` before entering a callee.
The attempted call fails deterministically with `ARC417` (`recursion limit
exceeded`) at the call span; the callee body is not entered. Completed calls
decrement depth in a `finally` block, so sequential recursive calls can reuse
depth after unwinding. `ARC440` remains the separate evaluation-step limit.

This freezes the Stage 0/reference-evaluator outcome, not a native machine
stack guarantee. Native stack size, ABI frames, guard pages, operating-system
signals, and a future native runtime error ABI remain later work. The
reference evaluator is separate from compiler/native compilation, Python is
only the temporary Stage 0 bootstrap, and no self-hosting claim follows.
