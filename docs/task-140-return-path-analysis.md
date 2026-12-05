<!-- SPDX-License-Identifier: Apache-2.0 -->

# Global Task 140 — return-path analysis

**Exact authoritative requirement:** “Implement return-path analysis for non-unit functions.” (`Arc.md:8131`)

**Status:** `verified`. Task139 is verified, so Task140 was the next global task. The verified Task55 function policy requires a compatible return value on every checker-accepted path of a non-`void` function (`ARC308`); `void` functions may fall through. This task adds path-sensitive acceptance evidence and a structured flow summary for Stage0.

## Flow model

`Checker.return_flow_block` tracks whether the statement sequence can fall through, return, break, or continue. Sequential statements only contribute to paths that reach them normally; already-terminated paths stay recorded and do not become ordinary fallthrough. Branch summaries combine all possible branches.

- `if` and `else if` require a returning `else` path to rule out fallthrough. A later unconditional return can complete paths that leave a partial conditional normally.
- A `switch` without `default` can select no option, so it may fall through. With a `default`, every option and the default path must terminate with return (or otherwise not reach the function end). A false option guard is covered by subsequent matching/default paths.
- A pre-test `while` may execute zero times unless its condition is the literal `true`. A literal-true loop reaches its end only through `break`; a return-only body satisfies the non-fallthrough requirement.
- `repeat each` may see an empty collection, so its body cannot by itself guarantee a return.
- `do while` and inclusive `repeat` ranges execute their bodies at least once. A body that returns on every path establishes the return. A `break`, normal loop-body completion, or `continue` on a finite range can still reach the function end without a return.
- `break` and `continue` remain distinct flow outcomes; neither is counted as a return. Loop-local transfers are consumed by the loop summary. Task142 unreachable-code warnings remain separate.

When a non-`void` function can reach its end, the checker emits `ARC308`. Existing `ARC310`, `ARC311`, and `ARC312` still diagnose missing values on explicit returns, values returned from `void`, and type mismatches.

## Acceptance coverage

`tests/test_task_140_return_paths.py` covers direct returns, `void` fallthrough, complete and incomplete conditionals, nested branches, returns after partial conditionals, switch/default coverage, guarded switch fallback, loops that may skip, `do while` first execution, break/continue paths, inclusive repeat-range execution, finite-range continuation, and literal-true loop reachability. Valid examples use the reference evaluator only to confirm their observable result; evaluation is not native compilation.

## Boundaries

This task does not change function declarations/calls (Tasks55/139), frozen conditional/switch/loop syntax (Tasks52–54), or Task141 definite-initialization and Task142 unreachable-code requirements. No new type inference, pattern exhaustiveness, general loop termination proof, or compiler/native backend is claimed. Python remains temporary Stage0; the reference evaluator remains separate; Arc self-hosting remains future work.

## Verification record

Test-first run: the initial corpus passed eight behavioral cases and failed the evidence check because this Task140 record and manifest were absent; it also exposed valid return-only `do while` and inclusive `repeat` bodies rejected with `ARC308`. A subsequently added literal-true `while` case failed before its flow-analysis rule was implemented. Final focused tests pass 12/12; related Task140/49/50/53/54/55/112/113/114/115/137/138/139 tests pass 103/103. The sanitized complete suite passes 769 tests in 973.729s (`OK`), including Task30's clean-clone/reproducibility gate; a previous nested attempt reported one suite failure, and the complete rerun passed. Promoted-state canonical audit generation emits 770 task records and a 64-phase/860-task board; the Task140 verified-row regression passes 1/1. Documentation links pass 279 checked / 55 local / 0 errors; `scripts/build_stage0.py --check` reproduces the Stage0 manifest with Python 3.13.17 and `native_output=false`; toolchain lock validation passes with zero errors and honestly reports native Linux/ELF blocked on this Windows host; compileall and final `git diff --check` pass. The manifest-backed audit gate re-runs the focused acceptance corpus and requires every verification field before emitting `verified`.
