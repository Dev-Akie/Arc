# Arc global implementation task tracker

This tracker continues the global task sequence in `Arc.md`. The source specification defines Tasks 1–770 and says the next task is 771. Task numbers are never restarted for a new implementation phase.

## Status vocabulary

`not_started` means no implementation evidence exists. `in_progress` means source work is underway. `implemented` means source or an artifact exists but the acceptance evidence is incomplete. `verified` means the required tests and review evidence pass. `blocked` and `deferred` must include a reason. `superseded` must link to the replacement task.

## Historical and prior Arc 2.0 coverage

- Tasks **1–710** remain authoritative in `Arc.md`. This repository does not infer completion from the earlier documentation; any task without an evidence row below remains unverified.
- Tasks **711–770** remain authoritative in Part XXXIX of `Arc.md`. They are preserved and are not silently marked complete by the Stage 0 implementation. Their optimization-engine prerequisites remain `not_started` or `deferred` until compiler-owned IR, native lowering, safety facts, and target evidence exist.

## Continuation tasks

| Task | Title | Phase / subsystem | Prerequisites | Status | Evidence |
|---:|---|---|---|---|---|
| 771 | Verify the existing Stage 0 baseline and create the continuation tracker | AX / project tracking and Stage 0 baseline | Existing Stage 0 source and tests | verified | `python -m unittest discover -s tests -v` passed 13 tests; CLI `version`, `tokens`, `ast`, `check`, and `run` passed; valid examples passed `check` and `fmt --check`; five invalid fixtures were rejected on 2026-11-29. |
| 772 | Add a compiler-owned typed IR v1, verifier, and straight-line AST lowering seam | J / compiler IR foundation | 771; semantic checker remains separate from evaluator | verified | `compiler/stage0/arc0/ir.py`, `compiler/stage0/arc0/lowering.py`, `spec/ir-v1.md`, and `arc-seed ir`; six IR tests plus the full 19-test suite pass on 2026-11-29. Control-flow lowering is rejected explicitly with `ARC500` and remains Task 773. |
| 773 | Lower Arc control-flow statements into verified basic blocks | J / CFG lowering | 772 | not_started | None |
| 774 | Add IR snapshots, verifier negative corpus, and deterministic IR CLI regression coverage | J / IR verification | 772, 773 | not_started | None |
| 775 | Define the first native target lowering boundary and assembly/object emission contract | K / native backend | 773, 774; target toolchain | blocked | Windows host currently lacks the x86-64 Linux/ELF assembler-linker path. |
| 776 | Emit and run the first native `Hello.Arc` executable | K / native backend | 775 | blocked | Cannot begin until Task 775 has a reproducible target environment. |
| 777 | Integrate native output with the reference evaluator differential suite | K / compiler verification | 776 | not_started | None |

## Evidence rule

Never set a task to `implemented` or `verified` because a design note exists. Each status change must name the source artifact, tests, target, and limitations. Unsupported lowering must produce a diagnostic or explicit blocked status; it must not be counted as native compilation.
