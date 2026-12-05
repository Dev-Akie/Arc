# Global Task133 — symbol tables and lexical scopes

**Exact authoritative requirement:** “Implement symbol tables and lexical
scope stacks.” (`Arc.md:8124`)

**Status:** `verified`. The corrected verified-state audit and complete
verification pass.

## Existing implementation

`compiler/stage0/arc0/semantics.py` already implements `Symbol` entries and
`Scope` objects. Each scope owns a name-to-symbol map and a parent link;
`lookup` walks from the current scope outward so the nearest binding wins.
Function parameters live in a parent scope of the function body. `check_block`
creates a child for every block, including nested blocks, branches, switch
options, and loop bodies. Repeat-range and repeat-each loop-scoped bindings
live in their own loop scope.

The normative Arc 0.1 behavior remains in the verified Task41 and Task50
records and `spec/binding-policy.md`. This task adds direct acceptance tests
for nested/sibling scopes, parameter shadowing, and loop binding lifetime; it
does not rewrite the existing semantic analyzer.

## Verification boundaries

Module/function declaration registration is verified separately under Task134.
Duplicate-declaration diagnostics remain separately tracked by Task135, and
unknown-name diagnostics remain Task136. Their requirements are not redefined
or attributed to Task133 here.

The tests exercise the compiler front end through `compile_source`; the
separate reference evaluator is used only to confirm execution of valid
examples. This verifies temporary Python Stage0 behavior, not native
compilation. Python remains temporary Stage0, and native code generation and
Arc self-hosting remain incomplete.

## Verification record

Test-first red: the initial artifact test failed because the Task133 evidence
record did not yet exist. Two follow-up assertion runs exposed wording
mismatches between the test and the already-frozen Task41/50 policy; assertions
were aligned to the policy without changing it. The three behavioral tests
passed against the existing implementation: nested/sibling shadowing,
parameter shadow initialization, and repeat-each binding lifetime. The
focused suite passes 4/4; the related Task41/49/50/53/54/55, compiler, and
Task133 regression slice passes 48/48.

The first logged complete-suite rerun ran 734 tests and exposed three
failures: the Task132 roadmap-audit assertion omitted its test file path, and
the clean-copy and Task30 gate failures were downstream of that assertion.
The audit generator's Task132 evidence string was corrected to name the
existing `tests/test_task_132_diagnostic_regressions.py` file. The exact
roadmap-audit acceptance test then passed 1/1 in 318.994 seconds. With
inherited `GIT_CONFIG_*` variables removed only from the test process, the
complete `python -m unittest discover -s tests -q` suite passes 734 tests in
694.776 seconds (`OK`).

The audit generator emitted 770 individual task records and a 64-phase/860-card
board while retaining Task133 as `implemented_not_verified` before promotion.
The first verified-state audit test then failed because the generated Task133
evidence sentence omitted this test file's path. The evidence sentence now names
`tests/test_task_133_symbol_tables.py`. After this correction, the complete
suite passes 734 tests in 692.351 seconds (`OK`), with inherited
`GIT_CONFIG_*` variables removed only from the test process. The corrected verified-state audit acceptance test passes 1/1 in 318.116
seconds (`OK`). The final audit generator exits 0, emits 770 individual task
records and a 64-phase/860-card board, and classifies Task133 as `verified`.
Documentation links pass 274 checked / 54 local / 0 errors. Stage0 validation
reports Python 3.13.17, `bootstrap_compiler`, and `native_output=false`. The
toolchain lock is valid with zero errors; native x86-64 Linux/ELF assembler and
linker tools remain unavailable on Windows. Compileall and `git diff --check`
pass. Final verified-state audit generation and its acceptance test pass. The
commit hash and clean-tree state are recorded in the Obsidian project note.
