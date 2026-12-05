<!-- SPDX-License-Identifier: Apache-2.0 -->

# Global Task 137 — declaration before use

**Exact authoritative requirement:** “Enforce declaration-before-use if that
is the frozen language rule.” (`Arc.md:8128`)

**Status:** `verified`. The current Stage 0 checker already
enforces the Task 50 rule; this task adds direct Task137 evidence and audit
gates without changing the language policy or rewriting the checker.

## Authoritative rule

Verified Task 50 freezes declaration-before-use in
[`spec/binding-policy.md`](../spec/binding-policy.md): value declarations are
sequential. A local or module-level value becomes visible after its
initializer has been checked and the symbol installed. Reading such a value
before its declaration reports `ARC324`.

A read of a binding from inside that same binding's initializer is the
separate Task49 error `ARC353`, not a generic unknown-name `ARC324`.
Function signatures use a separate namespace and are collected before
function bodies; calls to a function declared later in the file, and
recursion, remain valid. Task137 therefore enforces the frozen rule for
values without applying it to function declarations.

## Existing Stage 0 behavior

`compiler/stage0/arc0/semantics.py` checks top-level declarations in source
order. It checks a variable initializer before calling `Scope.declare`, and
name expressions resolve through the currently visible lexical scopes. A
missing value name reports `ARC324`; the checker tracks the binding currently
being initialized to emit `ARC353` for self-read. Before source-order body
checking, a first pass registers function signatures, preserving forward
calls and recursion.

Task50 already covered representative cases. The new
`tests/test_task_137_declaration_before_use.py` makes the Task137 contract
explicit with dedicated local/global negative tests, a self-initializer
diagnostic distinction, a forward-function positive execution test, and a
policy/evidence test.

## Requirement evidence

| Requirement | Evidence | Direct check |
| --- | --- | --- |
| Use the exact Task137 definition | `Arc.md:8128`, this record, and the Task137 manifest | Evidence test checks exact text |
| Enforce sequential local values | Stage 0 `check_variable` checks the initializer before installing the symbol | A local read before declaration fails with `ARC324` |
| Enforce sequential module values | `Checker.check` visits module declarations in source order | A function reading a later global fails with `ARC324` |
| Preserve the special self-initializer error | Task49 rule in `spec/binding-policy.md`; checker tracks initializing bindings | Self-read reports `ARC353`, without `ARC324` |
| Keep function signatures pre-registered | Function-signature pass in `Checker.check`; separate Task50 namespace rule | Later function call compiles and the reference evaluator returns 42 |
| Preserve authoritative syntax and binding policy | Verified Task50 policy; no policy or syntax edit in Task137 | Evidence test checks the frozen policy statements |

## Verification boundaries

Behavior tests invoke the public Stage 0 `compile_source` and
`run_source` interfaces. The reference evaluator result demonstrates accepted
program behavior only; it is not native compilation and is not used as the
compiler implementation. Python remains the temporary Stage 0 bootstrap.
Native code generation and a compiler implemented in Arc with self-hosting
remain future requirements.

## Verification record

The first test-first run executed five tests: four behavior tests passed and
the evidence test failed because the Task137 record did not yet exist. This
confirmed the existing Stage 0 behavior while requiring task-specific
evidence before promotion. The focused suite passes 5/5 in 0.023 seconds.
Related Tasks49/50/133/134 regressions pass 23/23 in 0.050 seconds. After
removing inherited `GIT_CONFIG_*` variables only from the test process, the
complete suite passes 744 tests in 703.702 seconds (`OK`). The first
unsanitized audit-generation attempt failed its Task30 nested clean-clone
gate because that environment inherited Git configuration overrides; the
sanitized retry passes and emits 770 records plus a 64-phase/860-task board.
Documentation links pass 276 checked / 55 local / 0 errors. Stage0 validates
as Python 3.13.17 with `native_output=false`; the toolchain lock is valid with
zero errors while native x86-64 Linux/ELF tools remain unavailable on Windows.
The promoted-state roadmap-audit acceptance test passes 1/1 and confirms the
Task137 `verified` record includes its test file, `ARC324`, `ARC353`, and
forward-call evidence. Compileall and `git diff --check` pass. Commit and
final clean-tree evidence are recorded in the Obsidian project note.
