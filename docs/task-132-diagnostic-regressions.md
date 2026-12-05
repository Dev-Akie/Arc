# Global Task132 — diagnostic regression corpus

**Exact authoritative requirement:** “Add a diagnostic regression corpus and
prevent message changes from hiding diagnostic categories.” (`Arc.md:8114`)

**Status:** `verified`. The verified-state audit generator and both generated
task status records agree.

## Scope

The machine-readable manifest freezes all 100 Task68 invalid source fixtures'
expected `ARCnnn` code, category, severity, and source range. Category is a
separate expected value, never inferred from a diagnostic's human-readable
message. CLI JSON cases cover source, lexical, syntax, semantic, runtime, and
compiler diagnostics. A serialization probe covers the internal category,
which currently has no Stage0 user-facing emission path.

The `run` command exercises the separate reference evaluator. The `build`
case verifies that Stage0 reports its unavailable native backend as a
compiler-category diagnostic; it is not evidence of native compilation.

## Verification

Test-first red: the first focused test failed because the Task132 corpus
manifest did not exist. The audit gate later caught a policy-assertion wording
mismatch; the assertion was corrected to match the specification.

The focused suite passes 5/5 tests (final run 1.016 seconds), verifying all
100 fixture outcomes, independent category classification under message-only
wording changes, JSON output for six emitted categories, and the internal
category at the serialization-model seam. The related diagnostic regression
slice passes 45/45 tests in 3.763 seconds across Tasks 59, 68, 79, 81, 122,
123, 126, and 132.

The first unguarded complete suite ran 730 tests and failed four
clean-clone/reproducibility checks. Git reported `missing config value
GIT_CONFIG_VALUE_0` from inherited environment configuration. After removing
`GIT_CONFIG_*` variables only from the test process, the complete command
`python -m unittest discover -s tests -q` passes 730 tests in 694.266 seconds
(`OK`). The successful rerun includes the clean-clone gates.

Documentation links pass 273 checked / 54 local / 0 errors. Stage0 validation
passes with Python 3.13.17 and `native_output=false`; the toolchain lock is
valid with zero errors while native x86-64 Linux/ELF assembler/linker tools
remain unavailable on Windows. Compileall and `git diff --check` pass. The
preliminary audit correctly retained `implemented_not_verified`. The final
`ARC_CONTRIBUTOR_GATE=1 python scripts/generate_task_audit.py` run exits 0,
writes 770 individual records and a 64-phase/860-card board, and classifies
Task132 `verified` and Task133 `implemented_not_verified`.

Python remains the temporary Stage0 bootstrap. The reference evaluator stays
separate from compilation. Native code generation and Arc self-hosting remain
incomplete. Task133 is next globally: “Implement symbol tables and lexical
scope stacks.”
