<!-- SPDX-License-Identifier: Apache-2.0 -->

# Global Task 143 — loop-only control transfers

**Exact authoritative requirement:** “Validate `break` and `continue` only inside loop contexts; reject them when used merely to terminate a switch or switch option.” (`Arc.md:8134`)

**Status:** `verified`. Task142 is verified, so Task143 is next globally. The Stage0 semantic checker already validates loop context with `loop_depth` and reports `ARC316` when either transfer appears without an enclosing loop. A switch does not increment loop depth, so a transfer inside a switch with no enclosing loop is rejected. No source semantic change was needed for this task-specific behavior.

## Targeting rule

The frozen Task54 policy in `spec/control-flow-policy.md` says `break` exits the nearest loop and `continue` reaches that loop's next-iteration boundary. A switch is not a loop and has no `break`-based fall-through. Thus an option containing `break` or `continue` with no enclosing loop is invalid (`ARC316`). If a switch is nested in a loop, the control signal propagates through the switch to the nearest enclosing loop; it does not terminate the switch. The evaluator implements this by executing the selected option without catching `BreakSignal` or `ContinueSignal`, while each loop catches its own nearest transfer.

## Acceptance evidence

`tests/test_task_143_loop_only_transfers.py` contains eight tests for:

- the exact Task143 definition and evidence manifest;
- `ARC316` error severity/category outside every loop;
- rejecting switch-option `break` and `continue` when no loop encloses the switch;
- accepting a loop-local `break` and returning the expected reference-evaluator result;
- accepting `continue` and reaching the next inclusive-repeat iteration;
- preserving nearest-loop behavior for nested loops; and
- proving a switch nested in a loop propagates `break` and `continue` to that loop, with evaluator result 2.

The reference evaluator is only the semantic oracle for tested behavior; it is not native compilation.

## Boundaries

Task54's frozen grammar and nearest-loop policy remain unchanged. Task142's `ARC360` unreachable warning behavior remains intact. Task144 return-context/type checks and Task145 switch-option validation remain separate and unclaimed. Python remains temporary Stage0; native code generation and genuine Arc compiler self-hosting remain incomplete.

## Verification record

Test-first run: the first draft exposed an incorrect expected result and switch-option separators inconsistent with the frozen grammar. After correcting the cases, all seven behavior assertions passed against the existing Stage0 checker and reference evaluator; the metadata test failed because the Task143 record and manifest were absent. Focused tests pass 8/8 in 0.034s; the Task143 plus Tasks54/53/115/142/140 related slice passes 53/53 in 0.080s. The complete sanitized suite passes 792 tests in 1036.523s (`OK`) with no skips, including clean-clone/reproducibility checks. Final audit generation emits 770 task records and a 64-phase/860-card board with Task143 `verified` and Task144/145 `implemented_not_verified`; the promoted audit-row regression passes 1/1 in 0.009s. Documentation links pass 283/55/0; Stage0 is Python 3.13.17 with `native_output=false`; toolchain lock is valid with zero errors and native Linux/ELF remains blocked on Windows; compileall, Task73 edition-freeze, and `git diff --check` pass.
