<!-- SPDX-License-Identifier: Apache-2.0 -->

# Global Task 146 — semantic positive and negative fixtures

**Exact authoritative requirement:** “Add semantic positive and negative fixtures for every rule.” (`Arc.md:8137`)

**Status:** `verified` in the manifest-backed global audit and synchronized project board.

## Scope and evidence

Task146 closes Phase G by creating a runnable fixture for the rules introduced by Tasks133–145. The official task definitions are copied verbatim into `docs/task-146-semantic-fixtures.json`; the test checks each definition against `Arc.md`. The rule inventory contains 17 distinct coverage rows because Tasks134, 142, and 145 each have separately testable rule groups. Every row has at least one positive and one negative fixture. The corpus contains 47 unique `.Arc` files: 14 positive and 33 negative.

| Rule group | Coverage |
| --- | --- |
| Task133 lexical scopes | Nested/sibling shadowing accepted; scope leak rejected. |
| Task134 registration and namespaces | Forward function registration and shared value/function spelling accepted; duplicate function and unknown call rejected. |
| Task135 same-scope duplicates | Nested shadowing accepted; duplicate local binding rejected. |
| Task136 unknown references | Known references accepted; unknown value, function, and assignment target rejected. |
| Task137 declaration order | Earlier value use accepted; later local use rejected. |
| Task138 mutability | `var` is exercised with simple assignment and all five frozen compound assignments; every reassignment form is negative for `const`. |
| Task139 parameters and calls | Parameter binding, correct calls, duplicate parameters, too few/many arguments, and argument type mismatch. |
| Task140 return paths | Complete conditional return accepted; a non-unit function with a fallthrough path rejected. |
| Task141 initialization | Initialized outer-binding shadow read accepted; self-read during initialization rejected. |
| Task142 warnings and control flow | `ARC360` warning is asserted; invalid transfer remains `ARC316`, including after a return. |
| Task143 loop-only transfers | Nested switch transfers inside a loop are evaluated; break/continue outside loops and transfers inside a switch without a loop are rejected. |
| Task144 return context and types | Valid `void` and `int` returns execute; bare non-void return, value from `void`, and mismatched type are rejected. |
| Task145 switch rules | Correct clause order and compatible integer/string patterns with boolean guards pass; duplicate/default/order/type/guard failures assert their diagnostics. |

The manifest records each fixture path, expected evaluator exit code or exact error and warning codes, and whether a failure occurs at parsing or semantic analysis. Parser recovery may emit additional diagnostics for malformed switch clause order; those actual codes are listed and tested. Unknown assignment can also produce `ARC332` after its primary `ARC344`; both are preserved in the expectation.

The main stable diagnostics represented by the corpus include `ARC230` and `ARC262` for switch default/order parsing, `ARC309` for the checker-only missing-return-context guard, `ARC316` for invalid transfers, `ARC324` for unknown/out-of-scope values and declaration-before-use, `ARC353` for self-read during initialization, and `ARC360` for unreachable statements. The matrix also asserts the more specific parameter, mutability, return, switch-type, and guard diagnostics stored in the fixture manifest.

## Boundaries

- `ARC309` (“return without active function context”) cannot be reached from Arc source because the parser rejects module-level `return` first with `ARC252`. The manifest identifies this as checker-only, and the test directly invokes `Checker.check_statement` to assert `ARC309`.
- Duplicate defaults (`ARC230`) and an option after default (`ARC262`) are parser-stage rules. Their fixtures are labeled `parse`; other `.Arc` semantic fixtures are required to fail with semantic `ARC3xx` codes.
- Accepted programs are run only by the existing reference evaluator to compare semantic outcomes. That evaluator is not the native compiler or runtime.
- No compiler source or authoritative syntax/type specification changed. Python remains temporary Stage0; native code generation and the Arc-written self-hosted compiler remain future roadmap work. Task812 stays `completed_out_of_sequence`.

## Verification record

- Test-first: `tests/test_task_146_semantic_fixtures.py` was added before the fixture manifest and correctly failed because the manifest and corpus were absent.
- Focused: Task146 acceptance tests pass 6/6; Task21 SPDX/license regression tests pass 6/6.
- Related: the Phase G, switch, loop, function, initialization, licensing, and audit regression slice passes 143/143 in 59.981 seconds.
- Complete suite: sanitized, unguarded `python -m unittest discover -s tests -q` passes 817/817 in 734.045 seconds (`OK`) with no skips. This run includes the Task30 clean-clone and reproducibility checks.
- Audit: canonical generation emits 770 individual task records and a synchronized 64-phase/860-task board. Task146 is `verified` in both; the promoted-state Task146/audit test passes 1/1 as part of the 6-test focused suite.
- Repository gates: documentation links pass 286 checked / 55 local / 0 errors; the Stage0 manifest reports temporary Python 3.13.17, 19 files, and `native_output=false`; the toolchain lock is valid with zero errors and native x86-64 Linux/ELF remains unavailable on this Windows host; compileall passes; the Arc 0.1 edition freeze verifies 18 frozen files while conformance remains `not_yet_passed`; `git diff --check` returns 0.
- No compiler source or authoritative syntax/type specification changed. Python remains temporary Stage0, the reference evaluator is separate from compilation, native code generation and Arc self-hosting remain incomplete, and Task812 remains `completed_out_of_sequence`.
- Next global task: Task147, “Add property-based tests for scope and symbol-table invariants.”
