<!-- SPDX-License-Identifier: Apache-2.0 -->

# Global Task 147 — property-based scope and symbol-table tests

**Exact authoritative requirement:** “Add property-based tests for scope and symbol-table invariants.” (`Arc.md:8138`)

**Status:** `verified` in the manifest-backed individual audit and synchronized project board.

## Scope

Task147 adds reproducible generated tests for the existing Stage0 scope and symbol-table behavior. It does not change the language, checker, evaluator, or binding policy. The test module is `tests/test_task_147_scope_properties.py`; generated cases and required invariants are listed in `docs/task-147-scope-properties.json`.

The generator uses Python's standard-library `random.Random` with fixed seeds. Each test run produces the same cases, and no third-party property-testing dependency is added. An independent list-of-dictionaries model computes expected scope lookup and visible-symbol results.

## Properties and generated coverage

1. **Declaration uniqueness and stability:** 48 seeds each generate 96 declaration, lookup, scope-entry, and scope-exit operations. A name can be declared once in one scope; a duplicate is rejected and leaves the original `Symbol` object intact.
2. **Nearest-binding lookup:** generated nested scopes verify that the closest declaration wins over ancestors. Unbound names return `None`. `_visible_symbols` must equal the model's nearest-binding projection.
3. **Parent and sibling isolation:** 64 more seeds generate chains of depth 2–10 with 1–8 declarations at each level. A sibling sees its parent chain but cannot see symbols declared only in another sibling or a descendant.
4. **Separate value/function namespaces:** 48 generated Arc programs give a value and function the same identifier. Each program must pass semantic checking and the separate reference evaluator must return the expected sum.

Across generated runs this is 4,608 stateful scope operations, 64 independently generated nested-scope chains, and 48 namespace-collision Arc programs. Seeds and ranges are fixed in the manifest so failures can be reproduced.

## Boundaries

- The property tests exercise Stage0's current `Scope` and checker tables; they do not claim the compiler is implemented permanently in Python.
- Python remains the temporary Stage0 bootstrap. The reference evaluator is a semantic oracle and is not native compilation.
- No binding semantics or authoritative syntax/type policy changed, and no new runtime or test dependency was added.
- Native code generation and a genuinely self-hosted Arc compiler remain incomplete. Task812 remains `completed_out_of_sequence`.

## Verification record

- Test-first: three generated behavior tests passed before the evidence artifacts existed; the evidence-presence test failed as expected because the Task147 record was missing. Audit/board synchronization coverage was added with the manifest.
- Focused tests: `tests.test_task_147_scope_properties` passes 5/5 in 0.163 seconds. The cases exercise 4,608 generated stateful operations across 48 fixed seeds, 64 generated scope chains, and 48 generated Arc namespace-collision programs.
- Related regressions: Tasks133/134/137/138/139/146, Task50 scope visibility, Task54 loop scopes, and Task41 binding policy pass 55/55 in 0.260 seconds.
- Complete test suite: the final sanitized unguarded `python -m unittest discover -s tests -q` run passes 822/822 in 731.935 seconds (`OK`, no skips), including clean-clone contributor and Stage0 reproducibility checks after the audit-gate correction.
- Canonical generation after promotion emits 770 individual task rows and a synchronized 64-phase/860-task project board; both classify Task147 as `verified`. The post-generation focused Task147 suite passes 5/5 and checks status synchronization.
- Documentation links: 287 checked / 55 local / 0 errors. Stage0: Python 3.13.17, 19 files, `native_output=false`. Toolchain lock valid with zero errors; native x86-64 Linux/ELF remains unavailable on this Windows host. Compileall and Arc 0.1 edition-freeze pass.
- `git diff --check` passed with exit code 0; Git emitted only an autocrlf notice for `docs/task-audit-1-770.md`.
- Next global task after verified commit: Task148 — read its exact definition from `Arc.md` before starting.
