# Arc 0.1 runtime semantics

## Global Task 66 — startup, output, exit status, and runtime failure

Arc.md defines Global Task 66 exactly as:

> Write `spec/runtime-semantics.md` with startup, output, exit status, and runtime failure behavior.

This section is the consolidated Arc 0.1 runtime contract for that task. The
Task 38, 57, 58, and 59 sections below remain historical, more specialized
records and are not replaced by this consolidation.

### Startup sequence

The Stage 0 invocation boundary has the following observable sequence:

```text
host command
    -> load exactly one Arc source file
    -> lex, parse, and type-check
    -> initialize top-level declarations in source order
    -> call public int main() with no arguments exactly once
    -> capture output and return the main result as process status
```

The source-loading and compile-time stages must complete successfully before
the reference evaluator starts. The exact Arc 0.1 entry point is
`public int main()`, with no parameters and an `int` result. The temporary
Stage 0 evaluator invokes it without arguments; it does not expose host
`argc`/`argv` or silently synthesize an alternative entry point. Top-level
initializers run before `main` in declaration order, and a runtime failure
prevents any later statement or call from being treated as completed.

This startup sequence describes the current supported semantic boundary. It is
not a native executable startup ABI, operating-system loader contract, or
claim that Python is Arc's permanent compiler implementation.

### Output behavior

`print(value)` formats one supported value using Arc's canonical display rules,
writes that text followed by exactly one newline, and returns `void`. The
reference evaluator always appends the emitted text to
`EvaluationResult.output` on a successful run. When the caller provides an
output stream, Stage 0 writes and flushes the same text there as well; the CLI
uses this stream to expose program output on standard output. A configured
output sink failure is the stable runtime failure `ARC442`.

Output is separate from diagnostics. Text printed before a later runtime
failure remains on standard output or the configured output stream; it is not
rewritten as a successful `EvaluationResult`, and the runtime diagnostic is
reported separately on standard error by the CLI. The smallest input API and
prompt behavior are frozen by the Task 58 section below.

### Exit-status behavior

The structured reference boundary and the CLI map outcomes as follows:

| Outcome | Structured Stage 0 result | CLI status/channel |
| --- | --- | --- |
| Successful `check` | compilation succeeds | exit `0` |
| Successful `run` | `EvaluationResult.exit_code` is the integer returned by `main` | that integer; program output is stdout |
| Source loading/invocation failure | loader diagnostic; evaluation does not start | exit `2`; text stderr or JSON stdout |
| Compile-time diagnostic | `CompileResult.ok == False`; no evaluation | exit `1`; text stderr or JSON stdout |
| Runtime failure | `CompileResult.ok == True`, no `EvaluationResult`, and a `RuntimeFailure` | exit `1`; runtime text/JSON stderr |
| Stage 0 `build` | native backend unavailable | exit `2`; host capability message |

Returning `0` conventionally communicates success, but nonzero values returned
by a valid `main` are program-defined status values, not compiler or runtime
diagnostic codes. The CLI is the only layer that maps structured results to a
host process status; `run_source` never calls `sys.exit`.

### Runtime-failure behavior

Defined runtime failures are represented by `RuntimeFailure` with a stable
Arc code, message, and source span when one is available. `run_source` keeps
the compiler and evaluator outcomes separate:

```text
compile failure -> (CompileResult, None, None)
runtime failure -> (CompileResult(ok=True), None, RuntimeFailure)
success         -> (CompileResult(ok=True), EvaluationResult, None)
```

Representative Stage 0 failures include `ARC403` for a missing runtime entry,
`ARC417` for the bounded recursion limit, `ARC423` for division by zero,
`ARC440` for the evaluator step limit, `ARC441` for an input-provider failure,
and `ARC442` for an output-sink failure. The exact specialized rules and
diagnostic text remain in the Task 57–59 sections below. The CLI renders a
runtime failure with its source location where available, returns exit `1`,
and keeps prior program output on stdout. With `--json`, runtime diagnostics
are JSON on stderr; the representation changes, but the stable code and exit
category do not.

Worked example:

```arc
public int main() {
    print("before");
    return 1 / 0;
};
```

Compilation succeeds. The separate reference evaluator writes `before\n`,
returns a structured `ARC423` failure at the division expression, and does
not produce an `EvaluationResult`. The CLI exits `1`, leaves `before\n` on
stdout, and writes the runtime diagnostic to stderr. This is reference-
evaluator evidence, not native compilation or evaluator/native equivalence.

### Implementation boundary and evidence obligations

The contract is authoritative for Arc 0.1, while the current implementation
is deliberately bounded: Python is only the temporary Stage 0 bootstrap, the
reference evaluator is separate from the compiler and native code generation,
and native startup, runtime ABI, permanent Python removal, Arc compiler
implementation, and self-hosting remain later roadmap work. Future native
backends must preserve the observable contract without retroactively changing
the syntax or type-system specifications.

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
