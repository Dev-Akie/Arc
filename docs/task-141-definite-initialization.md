<!-- SPDX-License-Identifier: Apache-2.0 -->

# Global Task 141 — definite initialization analysis

**Exact authoritative requirement:** “Implement definite initialization analysis for local variables.” (`Arc.md:8132`)

**Status:** `verified`. Task140 was verified, so Task141 was the next global task. The existing Task49 policy is authoritative: Arc 0.1 has no uninitialized local declaration form; each declaration must provide one initializer, and that initializer is checked before the binding is installed. Task141 verifies this invariant at the public parse/check/evaluate seams and makes the existing Stage0 analysis independently auditable without changing the frozen syntax or binding policy.

## Definite-initialization invariant

```text
parse declaration and initializer
             │
             ▼
check initializer while new binding is absent
             │
       ┌─────┴─────┐
       │           │
 self-read?    valid expression
       │           │
 ARC353          type-check
                   │
                   ▼
          install initialized binding
                   │
                   ▼
          later reads and updates
```

The parser requires an initializer for `var`, `const`, and type-first locals (`ARC210` or `ARC214`). There is no zero-filled, null, empty-string, or otherwise uninitialized local slot in the Arc 0.1 model. `Checker.check_variable` evaluates and type-checks the initializer before `scope.declare` installs the new `Symbol`. Thus a successful declaration introduces an initialized value; a later assignment updates an existing mutable binding and cannot act as a delayed declaration.

During initializer checking, `semantics.py` tracks the binding under initialization. If the initializer reads that name and no initialized enclosing binding resolves first, the checker emits `ARC353`. A nested declaration may read an initialized outer binding with the same spelling, preserving Task41 shadowing. A reference to a later local declaration remains the distinct Task50/137 `ARC324` declaration-before-use error.

Parameters and loop bindings enter their respective scopes with values supplied by the call or iteration; they do not create uninitialized local slots. Task49/138 mutability remains unchanged: `var` locals can be updated, while `const` locals cannot. This check does not add declarations without initializers or alter authoritative syntax.

## Acceptance evidence

`tests/test_task_141_definite_initialization.py` exercises the public Stage0 pipeline and covers:

- missing initializers for `var`, `const`, and type-first locals;
- initialized values flowing into later declarations and a legal `var` update;
- self-read-before-initialization for `var`, `const`, and type-first declarations, including a nested function-call argument;
- valid shadow initialization from an initialized outer binding, confirmed by the reference evaluator's result;
- later-declaration reads producing `ARC324`, not `ARC353`;
- a function parameter initializing a local before its first read;
- the exact Task141 definition and the evidence manifest.

`run_source` is used only to compare the tested Arc program's result against the separate reference evaluator. This is not native compilation.

## Scope boundaries

Task49 already freezes definite initialization for Arc 0.1 declaration forms and contains the implementation boundary. Task141 does not revise that contract or add a new local declaration form. Task137's sequential visibility and Task41's initialized-outer shadowing remain authoritative. Task142 unreachable-code warnings and control-flow errors remain separate. Python remains temporary Stage0; native code generation and Arc self-hosting remain future requirements.

## Verification record

Test-first evidence: all six behavioral cases passed against the existing Stage0 checker; the seventh test failed as expected because the Task141 record and manifest did not yet exist. Focused tests pass 7/7; the Task141 plus Tasks41/49/50/137/138/139/140 regression slice passes 49/49 in 0.059s. The sanitized complete suite passes 776 tests in 1073.470s (`OK`) with no failures or skips, including the Task30 clean-clone/reproducibility gates. Promoted-state canonical audit generation emits 770 task rows and a 64-phase/860-task board with Task141 `verified` and Task142 `not_started`; the promoted row regression passes 1/1. Documentation links pass 280 checked / 55 local / 0 errors; the Stage0 manifest check passes with Python 3.13.17 and `native_output=false`; toolchain validation reports a valid lock with zero errors and native Linux/ELF honestly blocked on this Windows host; compileall and final `git diff --check` pass. Existing `parser.py` initializer requirements and `semantics.py` initialize-before-install/`ARC353` behavior satisfy the frozen Task49 policy, so no semantic source rewrite was necessary. This verifies the Stage0 front end and reference evaluator behavior, not native compilation or self-hosting.
