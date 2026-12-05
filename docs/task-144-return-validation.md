<!-- SPDX-License-Identifier: Apache-2.0 -->

# Global Task 144 — function return validation

**Exact authoritative requirement:** “Validate `return` only inside function bodies and match the declared return type.” (`Arc.md:8135`)

**Status:** `verified`. Task143 is verified; Task144 was the earliest incomplete global task. Stage0 already provides the implementation: parser statements occur inside function bodies, the checker uses `current_function` to reject a return without function context (`ARC309`), and return values are checked against the active function's declared type (`ARC310`–`ARC312`). This task adds independent acceptance tests and evidence gates; it does not rewrite the working semantics or alter the frozen function/type specifications.

## Required behavior and evidence

- The compilation-unit parser accepts declarations, not executable statements; a source-level top-level `return` is rejected (`ARC252`). The checker also keeps an explicit defensive guard for an AST return checked without an active function (`ARC309`), directly exercised by the acceptance tests.
- A bare return in a non-`void` function reports `ARC310`.
- Returning a value from a `void` function reports `ARC311`.
- Returning a value whose type differs from the declared function result reports `ARC312`.
- Matching `int` and `string` values, a bare `void` return, and returns nested in function-body conditionals are accepted and checked with the reference evaluator for expected behavior.
- Task55's frozen `spec/function-policy.md` remains authoritative. Task140's complete-return-path analysis (`ARC308`) and Task143's loop transfer validation remain separate requirements.

`tests/test_task_144_return_validation.py` contains nine tests covering the exact definition and manifest, no-function context, top-level source rejection, matching integer/string/void returns, the three stable type diagnostics, nested returns, and generated audit/board synchronization. Existing Task115 parser tests continue to cover malformed return expressions and semicolon rules.

The reference evaluator is used only to check behavior for accepted source; it is not native compilation. Python remains temporary Stage0. Native code generation and genuine Arc compiler self-hosting remain incomplete.

## Verification record

Test-first run: all seven behavioral tests passed against the existing implementation; the evidence/manifest tests failed because Task144's evidence files had not yet been created. An initial unsanitized audit-generator attempt exited 1 in the nested Task30 clean-clone gate while this process inherited `GIT_CONFIG_COUNT` and ten `GIT_CONFIG_KEY/VALUE` pairs. The sanitized full suite then passed 801 tests in 1173.096s (`OK`) with no skips and included Task30 clean-clone/reproducibility checks. A final canonical generation with the contributor recursion guard passed, emitting 770 task rows and a 64-phase/860-card board; the promoted Task144 row regression passes 1/1. Focused Task144 tests pass 9/9; related Tasks144/55/115/140/142/143 tests pass 54/54 in 0.338s. Documentation links pass 284/55/0; Stage0 is Python 3.13.17 with `native_output=false`; toolchain lock is valid with zero errors and native Linux/ELF remains blocked on Windows; compileall, Task73 edition-freeze, and `git diff --check` pass. The generated audit keeps Task145 `implemented_not_verified`; Task812 remains `completed_out_of_sequence`.
