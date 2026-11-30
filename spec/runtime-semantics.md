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

## Global Task 58 — output and smallest input API

Freeze output and the smallest supported input API, including their error
behavior.

`print(value)` accepts exactly one supported value, formats it using the
canonical display rules, emits the value followed by one newline, and returns
`void`. `input()` accepts no arguments; `input(string prompt)` accepts one
string prompt, passes that prompt to the host provider without an implicit
newline, and returns the provider's string result. The Stage 0 evaluator
captures print output and the CLI can additionally write it to an output sink.

The checker reports `ARC337` for invalid `print` arity, `ARC338` for more than
one `input` argument, and `ARC339` for a non-string prompt. The reference
evaluator reports `ARC441` when the input provider raises or returns a
non-string value, and `ARC442` when the configured output sink fails during
write/flush. `ARC410` remains the defensive runtime print-arity guard. These
are Stage 0/reference-evaluator errors; Task 59 separately freezes the full
compile-time versus runtime reporting convention.

Python remains only the temporary Stage 0 bootstrap, the evaluator remains
separate from compiler/native compilation, and no native I/O or self-hosting
claim follows.

## Global Task 59 — compile-time and runtime error reporting

Freeze compile-time errors versus runtime errors and their exit/reporting
conventions.

The Stage 0 boundary distinguishes source-loading/invocation failures,
compile-time diagnostics, and runtime failures. A source-loading failure
(`ARC001`–`ARC005`) returns CLI exit `2`; text is written to `stderr`, while
`--json` writes the diagnostic array to `stdout`. A compile-time lexer,
parser, semantic, or IR/lowering diagnostic returns exit `1`; text is written
to `stderr`, while JSON compile diagnostics are written to `stdout`.

When compilation succeeds but the separate reference evaluator encounters a
`RuntimeFailure`, `run_source` returns a successful `CompileResult`, no
`EvaluationResult`, and the structured runtime failure. The CLI maps it to
exit `1`; text and JSON runtime diagnostics are written to `stderr`. Program
output already emitted by `print` remains on `stdout` and is not mixed with
the runtime diagnostic. A successful `check` returns `0`, and a successful
`run` returns the integer from the exact `public int main()` contract.

The structured API does not call `sys.exit`; only the CLI maps structured
results to process status and channels. Stage 0 `build` remains an unavailable
native-backend operation with exit `2`, not a compile-time or runtime Arc
diagnostic. Argument-parser usage errors remain host-parser exit `2` behavior.

The full policy, text/JSON examples, diagnostic fields, and evidence matrix
are recorded in `docs/task-059-error-reporting-policy.md`. Python remains only
the temporary Stage 0 bootstrap, the reference evaluator remains separate
from compiler/native compilation, and no native compilation or self-hosting
claim follows.
