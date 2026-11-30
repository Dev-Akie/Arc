# Global Task 56 — function overloading policy

Status: `deferred`

## Exact authoritative definition

Arc.md defines Task 56 as:

> Freeze function overloading policy for 0.1; defer it if deterministic resolution is not yet fully specified.

This record preserves the exact definition and records the explicit deferral
path permitted by that definition. It does not mark overloading as
implemented or verified.

## Decision

Function overloading is deferred for Arc 0.1. The current Stage 0 boundary
uses one unique function name per source unit; a second declaration with the
same name is rejected as `ARC302`, even when its parameter list differs. No
overload-resolution rule is frozen for 0.1, so the compiler does not accept
or select between same-name candidates.

The deferral is intentional and narrow. It preserves the already-frozen
Task 55 contract for named positional calls, exact arity, and exact argument
types. It does not add implicit conversions, ranking, generic specialization,
method dispatch, default arguments, variadics, or any other mechanism that
could silently become an overload rule. Those choices require a later
deterministic language decision before overloads can enter the 0.1 subset.

## Evidence

| Requirement | Evidence | Result |
| --- | --- | --- |
| Preserve the exact Task 56 definition | `Arc.md:7999` and this record | Exact wording copied; status is `deferred` |
| Establish the current implementation boundary | `spec/function-policy.md`, `parser.py`, `semantics.py` | Unique function names; duplicate declarations report `ARC302` |
| Demonstrate that overloads are not silently accepted | `tests/test_task_56_overloading_policy.py` | Different-signature same-name declarations are rejected |
| Preserve Task 55 call behavior | `docs/task-055-function-policy.md`, `tests/test_task_55_functions.py` | Named positional calls remain exact-arity/exact-type calls |
| Keep the compiler/evaluator boundary honest | Stage 0 compiler path and separate reference evaluator | No native-compilation or permanent-Python claim |

## Resolution condition and sequencing

Task 56 remains `deferred`, not `verified`: deterministic 0.1 overload
resolution is not fully specified. The explicit “defer it” clause permits the
global sequence to proceed to Task 57 while retaining Task 56 as the earliest
globally incomplete task. This is a documented prerequisite exception, not a
silent skip or a reclassification as complete.

## Boundaries

Python remains a temporary Stage 0 bootstrap only. The reference evaluator is
separate from compiler/native compilation. Native code generation and eventual
Arc self-hosting remain later roadmap work.

## Verification record

The focused Task 56 suite passed 3/3 tests. The roadmap-audit suite passed
4/4 tests in 69.641 seconds, and the complete repository suite passed 284
tests with `OK` in 147.518 seconds. The unmodified audit generator passed its
clean-clone contributor gate and emitted 770 individual records with Task 56
`deferred`.

Repository gates passed: documentation links reported
`checked=132 local_links=53 errors=0`; the Stage 0 check reported
`native_output=false`; toolchain validation reported `lock_valid=true` with
native status `blocked`; the project-board generator emitted 64 phases and
860 task cards; and `git diff --check` passed.

The decision/spec/test/tracker commit is
`674f4cf11dd2fdca252f0f34c6dfdf8f64c8758a`
(`docs: record task 56 overload deferral`). The generated-audit commit is
`7e394ac8d47e36df0115ad77b11d0aacb5588f09`
(`docs: regenerate task 56 audit`). The sequencing-assertion correction is
`3aaeac0266c48e73efbc3881689a7d0fb61d66e2`
(`test: relax task 56 sequencing assertion`).
