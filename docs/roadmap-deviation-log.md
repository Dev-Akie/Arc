<!-- SPDX-License-Identifier: Apache-2.0 -->

# Arc roadmap deviation decision log

## Authority and scope

> 29. Create a decision log explaining every deliberate deviation from this
> roadmap.

This is the canonical repository decision log for Global Task 29. It does not
replace the authoritative task definitions in `Arc.md`, change task numbers,
or convert a preserved implementation into a completed prerequisite. Each
entry identifies the deliberate choice, its rationale, impact, evidence, and
exit or correction rule. New deliberate deviations must be appended here
before they are treated as project policy.

Status after verification: `verified`. The log is a project-record deliverable;
it does not claim native compilation or self-hosting.

The log distinguishes an actual deviation from a blocker or an architecture
boundary required by the roadmap. The native toolchain limitation, the
separate reference evaluator, and the temporary Python boundary are not
silently reclassified as native/self-hosting completion.

## Deliberate deviations

### D-001: Initial implementation preceded the authoritative global sequence

**Decision:** The first Arc implementation commit, `604d118`, delivered a
partial Python Stage 0 compiler before the authoritative learning and
repository tasks had been completed. The implementation therefore did not
start from global Task 1 in a roadmap-traceable sequence.

**Rationale:** A testable front-end/evaluator bootstrap slice was built while
the project had no complete learning records, audit, or usable native target
toolchain. This was an engineering choice, not evidence that Tasks 1–770 had
been completed.

**Impact:** The existing source and Git history are preserved, but the task
audit must not infer completion from source overlap. Tasks are reconciled
individually, and later verification follows the authoritative global order.

**Evidence:** `604d118`, `docs/task-audit-1-770.md`,
`docs/task-audit-1-770.json`, and the first-implementation chronology in the
project record.

**Exit or correction:** Preserve the history; keep the individual statuses;
use the current global next-task calculation. No task is retroactively marked
complete because an early source artifact happens to overlap its topic.

### D-002: Historical Part XL work was treated as an earlier active sequence

**Decision:** An earlier local tracker treated later Part XL work as the next
implementation phase and selected later tasks before the global prerequisite
sequence was reconciled. The current project treats Part XL as a continuation,
not an exclusion from Tasks 1–770.

**Rationale:** The previous tracker and implementation context were built
against an older interpretation of the roadmap. The latest `Arc.md` was later
audited and made authoritative.

**Impact:** Task 777 remains `implemented_not_verified`; Task 784 is later and
partially blocked; Task 812 does not justify skipping Tasks 791–811. The global
sequence now correctly reaches Task 29 after verified Tasks 1–28.

**Evidence:** `Arc.md` Part XL, Section 415, the explicit “single global task
sequence” rule, Section 417, `docs/task-tracker.md`, and
`docs/task-audit-771-812.md`.

**Exit or correction:** Do not use an active-phase choice as a global
exception. Every future task selection reports the global, active-phase, and
prerequisite-satisfied answers separately.

### D-003: Python was selected as a temporary Stage 0 implementation language

**Decision:** Python 3.13.17 hosts the current Stage 0 compiler only. It is
not Arc's permanent compiler implementation, application runtime, or a
high-level translation target.

**Rationale:** Python was available and made the front-end, diagnostics,
evaluator, and test seams reproducible while the project established its
language contracts.

**Impact:** Native code generation, Arc-written compiler replacement, and
self-hosting remain incomplete. Python must remain in the bootstrap dependency
register with a removal criterion.

**Evidence:** `decisions/0001-bootstrap-strategy.md`,
`decisions/0007-self-hosting-policy.md`,
`decisions/0011-compiler-architecture.md`, and
`docs/bootstrap-dependency-register.json`.

**Exit or correction:** Replace the host-language compiler components with
Arc-written equivalents only after the self-hosting stages, shared tests,
clean-build checks, and release evidence pass. No Python implementation may
silently become permanent.

### D-004: Windows is the bootstrap host while Linux/ELF is the first target

**Decision:** The selected host for current bootstrap work is Windows x86-64;
the first intended native target is x86-64 Linux/ELF/System V AMD64.

**Rationale:** The roadmap keeps the first target to x86-64 Linux unless a
documented constraint requires another choice, while the available working
environment is Windows.

**Impact:** The host and target are deliberately distinct. The current host
does not provide a verified Linux/ELF assembler-linker path, so native tasks
remain blocked or incomplete. Windows PE inspection is not relabelled as Arc
Linux/ELF output.

**Evidence:** `decisions/0002-first-target.md`, `docs/target-config.json`,
`docs/toolchain-lock.json`, `scripts/validate_toolchain_lock.py`, and the
native status `blocked` report.

**Exit or correction:** Install and independently verify the declared target
toolchain/sysroot/runtime before claiming native lowering or executable
results. Until then, preserve the blocker and the host/target boundary.

### D-005: The implementation is intentionally bounded to the Arc 0.1 subset

**Decision:** The Stage 0 implementation covers a documented initial subset;
modules/imports, classes, ownership, async, macros, package tooling, editor
integration, and later SDK features remain deferred or future roadmap work.

**Rationale:** The roadmap requires a frozen, implementable first language
edition before expanding into the complete Arc language and SDK ecosystem.

**Impact:** Subset source and tests are not full Arc 1.6 conformance. Deferred
features retain their individual task statuses and cannot be inferred from the
working evaluator or front end.

**Evidence:** `decisions/0003-arc-0.1-language-subset.md`,
`decisions/0012-language-edition.md`,
`decisions/0010-initial-subset-target-and-stage-plan.md`, `spec/`, and the
individual task audit.

**Exit or correction:** Add each deferred feature only through its official
task, with authoritative syntax/type rules, source implementation, focused
tests, and a status update. Do not broaden the subset silently.

### D-006: The Task 791 source-loader slice was implemented ahead of global order

**Decision:** The canonical source-file loader and encoding-validation slice
for Task 791 was implemented before the global sequence reached Task 791. It
remains `implemented_not_verified`.

**Rationale:** The loader was a useful isolated bootstrap seam and was added
to improve source identity and UTF-8/CRLF handling while the broader audit was
being reconciled.

**Impact:** The implementation and tests are preserved, but the slice does
not complete earlier global tasks, Task 777, or the rest of the Part XL front
end. It must not be used to justify a sequence skip.

**Evidence:** `compiler/stage0/arc0/source.py`,
`tests/test_source_loader.py`, `docs/task-audit-771-812.md`, and
`docs/task-tracker.md` Task 791.

**Exit or correction:** Complete the official prerequisites and acceptance
evidence before changing the status. Keep the source-loader code intact while
the global sequence advances normally.

### D-007: Task 812 CFG/MIR lowering was completed out of sequence

**Decision:** The initial CFG/MIR lowering milestone was completed before
Tasks 791–811 and is explicitly classified `completed_out_of_sequence`.

**Rationale:** The control-flow lowering work was needed to establish a tested
IR seam and was carried out under the earlier local interpretation of the
roadmap.

**Impact:** `compiler/stage0/arc0/lowering.py`, `ir.py`, and their tests remain
valid evidence for that scoped milestone, but they do not satisfy, supersede,
or justify skipping Tasks 791–811 or the native/self-hosting requirements.

**Evidence:** Commit `40d2537`, `compiler/stage0/arc0/lowering.py`,
`compiler/stage0/arc0/ir.py`, `tests/test_ir.py`, and
`docs/task-audit-771-812.md` Task 812.

**Exit or correction:** Preserve the implementation and its classification;
complete HIR, full verifier, native, runtime, and self-hosting tasks in their
official order. Interpretation remains separate from compiler/native work.

### D-008: Arc 1.6 syntax authority controls historical syntax conflicts

**Decision:** When historical Arc 1.4/1.5 examples or drafts conflict with
the later Arc 1.6 standardization, Part XXXV controls. The implementation
does not silently accept both forms as if they were one grammar.

**Rationale:** A single authoritative syntax and type-system specification is
required for deterministic parsing, diagnostics, and future self-hosting.

**Impact:** Historical examples are migration material, not automatic current
syntax. The Stage 0 subset is not claimed to implement all Arc 1.6 features.

**Evidence:** `Arc.md` Part XXXV, `decisions/0003-arc-0.1-language-subset.md`,
`decisions/0012-language-edition.md`, `spec/Arc.ebnf`, and the parser/formatter
tests.

**Exit or correction:** Update syntax only through the authoritative edition
and language-decision process. Never resolve a conflict by silently widening
the accepted grammar.

### D-009: The project board is repository-controlled, not an invented hosted board

**Decision:** Task 28 is satisfied by a reproducible repository-controlled
board containing all 64 roadmap phases and 860 task cards. No external GitHub Projects board is claimed or fabricated.

**Rationale:** The requirement is to create a project board, and a versioned
board generated from `Arc.md` is independently reproducible without inventing
hosting permissions, a board URL, or credentials.

**Impact:** `docs/project-board.json` and `docs/project-board.md` are the
current board of record. Hosted repository governance is separate. The
unrelated `Dev-Akie/CITE-Track` project was not used or modified.

**Evidence:** `docs/task-028-project-board.md`,
`docs/project-board.json`, `docs/project-board.md`,
`scripts/generate_project_board.py`, and
`tests/test_task_28_project_board.py`.

**Exit or correction:** If the project later authorizes an external board,
record its owner, URL, permissions, and independent inspection before claiming
hosted state; retain the repository board as the reproducible source.

## Required boundaries and constraints that are not deviations

- The reference evaluator is a separate semantic oracle, not a native
  compiler or runtime. This is an architecture boundary, not a shortcut.
- The no-high-level-language-transpilation rule remains active. Arc source is
  compiled by Arc-owned compiler contracts; Python only hosts the temporary
  Stage 0 implementation.
- The missing Linux/ELF native toolchain is a blocker, not a deliberate
  completion claim. It prevents native evidence; it does not change the target
  decision.
- Apache License 2.0 is an approved Task 21 decision, not a roadmap deviation;
  third-party licenses remain separate.
- `Dev-Akie/CITE-Track` is a separate project and was not used or modified.

## Maintenance rule

This log is reviewed whenever a task is deliberately split, deferred,
completed out of sequence, reinterpreted because of historical specification
conflict, or constrained by a documented environment decision. The log records
the decision and its evidence; the task tracker independently records whether
the related task is verified, partial, blocked, deferred, or out of sequence.

