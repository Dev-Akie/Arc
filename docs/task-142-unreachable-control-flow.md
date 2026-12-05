<!-- SPDX-License-Identifier: Apache-2.0 -->

# Global Task 142 — unreachable-code warnings and control-flow errors

**Exact authoritative requirement:** “Implement unreachable-code warnings and invalid control-flow errors.” (`Arc.md:8133`)

**Status:** `verified`. Task141 is verified, so Task142 was the next task in the global sequence. The implementation reuses Task140's `ReturnFlow` summary in the Stage0 semantic checker and emits a non-fatal `ARC360` warning for each statement reached after a block's control flow cannot fall through. Existing `ARC316` errors continue to reject `break` and `continue` outside a loop.

## Warning and error behavior

`ARC360` is a semantic-category warning with the source span of the unreachable statement. It does not make `CompileResult.ok` false. The checker still type-checks and validates unreachable statements, so a bad statement can produce both an `ARC360` warning and its independent semantic error.

The checker uses the already verified Task140 flow summary. It warns after a direct `return`, `break`, or `continue`; after an `if` whose every branch terminates; and after a literal-`true` `while` whose body has no reachable `break`. A partial conditional remains fallthrough-capable, so a later statement is not incorrectly warned. This is conservative flow analysis, not a general proof of loop termination or arbitrary constant-expression evaluation.

`ARC316` remains an error for `break` or `continue` outside a loop. Task142 verifies this existing invalid-transfer behavior and checks that unreachable statements are still diagnosed. The later Tasks143–145 retain their own full requirements for switch/loop transfer context, return context/type, and switch option validation; Task142 does not claim those tasks complete.

The policy is recorded in `spec/unreachable-code-policy.md`; frozen `spec/control-flow-policy.md` remains unchanged. No syntax or type-system rule was changed.

## Acceptance coverage

`tests/test_task_142_unreachable_control_flow.py` checks:

- the exact roadmap definition and evidence manifest;
- warning code, semantic category, warning severity, and source span after return;
- warning behavior after fully terminating `if`/`else` branches;
- no warning after a conditional that can fall through;
- warning behavior after loop-local `break` and `continue`;
- a literal-true non-exiting loop making the following statement unreachable;
- `ARC316` errors for break/continue outside a loop; and
- continued error checking of an unreachable invalid transfer.

The return example also uses `run_source` to confirm the separate reference evaluator still returns exit code 4 without printing the unreachable output. This is evaluator evidence, not native compilation.

## Scope boundaries

Task140's `ReturnFlow` behavior and Task141's definite-initialization contract remain authoritative. The warning pass does not stop semantic checking after a warning, change return-path acceptance, add constant folding, or prove arbitrary loops terminate. Task143's switch/loop transfer-context rules, Task144's return-context and return-type rules, and Task145's switch-option validation remain separate and unclaimed. Python remains the temporary Stage0 bootstrap; the reference evaluator is separate from compiler/native compilation; native code generation and a genuinely self-hosted Arc compiler remain incomplete.

## Verification record

Test-first run: the initial run failed because `ARC360` and the evidence record did not exist. After implementation, a seven-test run found the evidence gate as expected; the eighth test was added to prove an unreachable invalid transfer still emits `ARC316`. The first full-suite attempt exposed extra warnings after invalid outside-loop transfers and a Task73 edition-hash mismatch from editing the frozen loop-policy file. The checker now treats an invalid outside-loop transfer as fallthrough for warning analysis, while still reporting its error, and the Task142 policy was moved to a separate document. Task142-focused tests pass 8/8 in 0.015s; related Task140/141/54/55/53/81 semantic and diagnostic tests pass 45/45 in 0.100s. Task142, Task68, Task132, and Task73 regressions pass 21/21 in 2.058s. The sanitized complete suite passes 784 tests in 1002.910s (`OK`) with no skips, including clean-clone/reproducibility checks. Final canonical audit generation emits 770 task records and a 64-phase/860-card board with Task142 `verified` and Task143 `implemented_not_verified`; the exact promoted 1–770 audit-row regression passes 1/1 in 0.006s. Documentation links pass 282/55/0; Stage0 reports Python 3.13.17 and `native_output=false`; toolchain lock is valid with zero errors and native Linux/ELF remains blocked on this Windows host; compileall and `git diff --check` pass. This verifies Stage0 control-flow diagnostics and separate evaluator behavior, not native compilation or self-hosting.
