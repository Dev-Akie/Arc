<!-- SPDX-License-Identifier: Apache-2.0 -->

# Global Task 139 — parameter binding and argument counts

**Exact authoritative requirement:** “Implement parameter binding and argument-count checking.” (`Arc.md:8130`)

**Status:** `verified` after acceptance tests and the complete suite passed; the promoted-state audit regeneration and its row regression pass before Task140 begins. Task138 is verified, so Task139 was the next global task. Stage0 already contained the required semantic path; this task adds a direct acceptance corpus and auditable evidence without rewriting working code.

## Existing implementation

`Checker.check` in `compiler/stage0/arc0/semantics.py` collects function signatures, including their ordered parameter types, before checking function bodies. `Checker.check_function` creates a function-local scope, binds each parameter as a typed mutable symbol, and reports `ARC307` when a parameter name duplicates another parameter in that scope. The block scope is nested under the parameter scope, and the next function receives a separate scope.

`Checker.check_call` resolves the function signature and compares the supplied argument count with the parameter count. A mismatch reports `ARC341` with expected and actual counts. Paired arguments are checked in positional order against parameter types and produce `ARC342` on mismatch. Extra arguments are still semantically checked. Zero-parameter functions follow the same exact-count rule. Value lookup outside the declaring function's parameter scope reports `ARC324` under the frozen Task50 policy.

## Acceptance coverage

The Task139 tests exercise:

- Ordered positional argument-to-parameter binding through an observable function result.
- Parameter scope isolation between functions.
- Mutable parameters, as frozen by Task49.
- Too few and too many arguments with `ARC341` and exact count diagnostics.
- Correct zero-argument calls and rejection of a supplied argument to a zero-parameter function.
- Duplicate parameter names with `ARC307`.
- Argument/parameter type mismatch with `ARC342`.
- The exact Task139 definition and the task evidence manifest.

## Verification boundaries

Focused Task139 tests pass 8/8 in 0.015 seconds; related Tasks49/50/108/110/137/138 regressions pass 41/41 in 0.135 seconds. The sanitized full suite passes 757 tests in 1052.806 seconds (`OK`). Documentation links pass 278 checked / 55 local / 0 errors; Stage0 is Python 3.13.17 with `native_output=false`; the toolchain lock is valid with zero errors; compileall and `git diff --check` pass. The tests use the public Stage0 `compile_source` and `run_source` APIs. A successful `run_source` result demonstrates reference evaluator behavior for the tested program; it is not native compilation. Function parameter scope remains governed by verified Task50, and parameter mutability remains governed by Task49. Task139 does not alter grammar, type rules, Task138 `var`/`const` behavior, or function-call syntax from Task108. Python remains temporary Stage0; native code generation and Arc compiler self-hosting remain future requirements.

## Verification record

Test-first run: seven behavior tests passed against the existing implementation; the evidence-presence test failed as expected because this Task139 record and manifest did not yet exist. Final focused tests pass 8/8 in 0.015 seconds. Related Tasks49/50/108/110/137/138 regressions pass 41/41 in 0.080 seconds. Documentation links pass 278 checked / 55 local / 0 errors; Stage0 is Python 3.13.17 with `native_output=false`; the toolchain lock is valid with zero errors; compileall and `git diff --check` pass. The sanitized full suite passes 757 tests in 1052.806 seconds (`OK`). Preliminary canonical audit generation passes with 770 task rows and a 64-phase/860-task board, preserving Task140 separately. The promoted-state canonical generator passes with 770 task rows and a 64-phase/860-task board; the verified-row regression passes 1/1. Task140 remains `implemented_not_verified` and is the next global task.
