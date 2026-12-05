# Global Task134 — declaration registration

**Exact authoritative requirement:** “Implement module-level and
function-level declaration registration.” (`Arc.md:8125`)

**Status:** `verified`. Focused, related, complete-suite, generated-audit,
documentation, Stage0/toolchain, compileall, and integrity checks pass.

## Arc 0.1 scope and existing implementation

Arc 0.1 has one source file and a single compilation unit per invocation, as frozen
by Task60 in `spec/source-module-policy.md`. Task134 does not add module
identities, imports, exports, multiple source files, or cross-module lookup.
Those are later module/package work and are explicitly outside this task's
current language boundary.

The existing temporary Stage0 checker has three relevant registration
locations in `compiler/stage0/arc0/semantics.py`:

- `Checker.functions` is the module's function namespace. A first pass records
  each function signature before any function body is checked, which permits
  forward calls and recursion.
- `Checker.global_scope` is the module-level value scope. Global values are
  checked and installed in source order; a later global value is not visible
  before its declaration, matching the verified Task50 policy.
- Each function gets a child scope for its parameters, and its body and nested
  blocks get lexical child scopes for local declarations. Function-local names
  do not enter the module-level value table or another function's scope.

Function and value names use separate namespaces under the verified Task50
policy. A module value and a function may share a spelling: value expressions
resolve the value while a call resolves the function signature. This task
records and tests that behavior without changing syntax or the frozen binding
policy. Duplicate declarations remain Task135; unknown names/functions remain
Task136.

## Verification boundaries

Tests call the public Stage0 `compile_source` and `run_source` APIs. The
reference evaluator confirms execution results only for accepted examples; it
is not compiler or native-code evidence. Python remains the temporary Stage0
bootstrap, and native code generation and Arc self-hosting remain incomplete.

## Test-first evidence

The first five-test run passed the four behavior tests against the existing
checker and failed the record-presence test because this Task134 artifact had
not yet been created. One assertion phrase was then aligned to the exact
Task60 source-module policy wording without changing that policy. The tests
cover a module global used by a function, a forward function call, isolated
parameter/local scopes across functions, and distinct value/function
namespaces.

## Requirement evidence

| Requirement | Evidence | Verification |
| --- | --- | --- |
| Preserve one-module Arc 0.1 boundary | `spec/source-module-policy.md` and Task60 | Evidence test checks one source file and no multi-file paths |
| Register module-level values | `Checker.global_scope`; module-value test | Compile and reference-evaluator result |
| Preserve sequential module-value visibility | `spec/binding-policy.md`; Task50 policy test | Existing positive and negative declaration-order cases |
| Register function signatures before checking bodies | `Checker.functions`; forward-call test | Compile and reference-evaluator result |
| Register parameters and locals in function scopes | `Scope(self.global_scope)` and block child scopes | Independent functions reuse local/parameter names |
| Keep function/value namespaces distinct | Task50 policy; same-spelling module value/function test | Both value lookup and call resolve successfully |
| Keep Task135/136 separate | Roadmap definitions and tracker | No duplicate or unknown-name requirement is promoted here |

## Verification record

The focused Task134 suite passes 5/5 tests in 0.020 seconds. The related
Task41/49/50/55/109/110/133/134 scope and function regression slice passes
43/43 tests in 0.057 seconds. The preliminary generated audit emits 770 task
records and a 64-phase/860-card board, retaining Task134 as
`implemented_not_verified` and recognizing Task60's single-unit boundary.
Documentation links pass 275 checked / 54 local / 0 errors. Stage0 validates
as Python 3.13.17 with `native_output=false`; the toolchain lock is valid with
zero errors; compileall and `git diff --check` pass.

The sanitized complete `python -m unittest discover -s tests -q` suite passes
739 tests in 694.657 seconds (`OK`), with inherited `GIT_CONFIG_*` variables
removed only from the test process. The final verified-state generator exits 0;
the roadmap-audit acceptance test passes 1/1 in 319.525 seconds (`OK`) and
confirms Task134 `verified` while keeping Tasks135/136 separate. Commit and
clean-tree results are recorded in the Obsidian project note.
