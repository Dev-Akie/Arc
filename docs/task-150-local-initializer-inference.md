<!-- SPDX-License-Identifier: Apache-2.0 -->

# Global Task 150 — local initializer type inference

**Exact authoritative requirement:** “Implement type inference for local initializers only where specified.” (`Arc.md:8150`)

**Status:** `verified` after the complete suite, final audit generation, post-generation tests, and integrity checks passed.

## Normative boundary

The authoritative behavior is frozen by `spec/type-annotation-policy.md` and
`spec/type-system.md` (Global Task 42). Inference is initializer-driven and
local; it is not whole-program inference:

- An unannotated local `var` or `const` receives the exact type of its required
  initializer. `const` changes mutability, not inference.
- Integer, floating, boolean, string, and character literals use the Stage 0
  defaults `int`, `float`, `bool`, `string`, and `char`.
- A non-empty array infers the type of its first element; every other element
  must have that exact type. An empty array has no element evidence and needs
  an explicit array annotation.
- An explicit annotation is checked against the initializer. It does not
  change the initializer's type or allow widening, narrowing, or conversion.
- Later assignments, call sites, returns, and control-flow joins do not
  re-infer or widen an established local binding. Function parameters,
  function return types, and type-first declarations remain explicit.
- Task 42 also froze the same front-end inference rule for existing top-level
  `var`/`const` syntax. Task 150 preserves that earlier decision; it does not
  add whole-program inference or new inference sites.

Examples: `var count = 7;` infers `int`; `const ratio = 1.5;` infers `float`;
`var values = [1, 2, 3];` infers `int[]`; `var values: int[] = [];` is valid;
`var values = [];` reports `ARC325`; and `var count = 1; count = 2.0;` is
rejected rather than widening `count`.

## Existing implementation evidence

`compiler/stage0/arc0/semantics.py:Checker.check_variable` resolves an optional
annotation, checks the initializer with that expected type (which is needed for
an annotated empty array), then selects the initializer's actual type when no
annotation exists. It checks annotated values with exact type equality before
declaring the binding. The same established checker boundary handles local and
existing top-level declarations. Array expression checking rejects an
uncontextualized empty array with `ARC325` and heterogeneous items with
`ARC326`. Function signature syntax remains explicit in the parser.

The Task 150 behavior was implemented as part of the earlier Task 42 policy
work. This task adds independent, task-numbered acceptance coverage and audit
evidence rather than duplicating or rewriting working semantics code. Stage 0
remains the temporary Python bootstrap; the reference evaluator is a separate
semantic oracle and is not native compilation. Arc-written compiler
self-hosting remains a future objective.

## Verification evidence

`tests/test_task_150_local_initializer_inference.py` exercises the public
`compile_source` and `run_source` interfaces. It covers scalar defaults,
mutable and immutable local bindings, homogeneous arrays, explicit empty-array
context, heterogeneous/empty-array errors, fixed inferred types across later
assignments/calls/returns/control-flow, explicit annotation and signature
boundaries, Task 42's top-level compatibility rule, and generated task status.

The test-first red run passed all executable behavior cases and failed only on
the not-yet-created Task 150 record and manifest. Focused Task150 tests pass
9/9 in 0.025 seconds; the combined Task150/Task42/Task149 regression suite
passes 20/20 in 0.049 seconds.

The first unguarded complete-suite attempt ran 843 tests and had four failures
in clean-checkout subprocesses because inherited `GIT_CONFIG_VALUE_0` and
`GIT_CONFIG_VALUE_5` were empty despite `GIT_CONFIG_COUNT=10`. Removing only
the malformed `GIT_CONFIG_*` environment variables from the test process and
rerunning the complete suite passed 843/843 in 999.895 seconds (`OK`, no
skips). No repository or system Git configuration was changed.

Preflight `python scripts/generate_task_audit.py` exited 0, emitted 770 task
records and a synchronized 64-phase/860-task board, and retained Task150 as
`implemented_not_verified` as expected. Final verified-state audit generation
also exited 0 and emitted 770 records plus the synchronized 64-phase/860-task
board with Task150 `verified`; the post-generation Task150 focused suite passes
9/9 in 0.021 seconds. One earlier generator retry stopped at the Task126
focused gate because its runtime-JSON command transiently returned 2 instead
of 1; the direct Task126 suite and verifier wrapper then passed 6/6, and the
final generator completed successfully.

Documentation links pass 290 checked / 56 local / 0 errors; Stage0 validation
confirms temporary Python 3.13.17, 19 source files, and `native_output=false`;
the toolchain lock is valid with zero errors; compileall and the Arc 0.1
edition-freeze check pass (18 frozen files, conformance remains
`not_yet_passed`). Final `git diff --check` is recorded with the committed
Task150 state.
