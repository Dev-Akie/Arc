# Global Task 129 — formatter idempotence tests

**Exact authoritative requirement:** “Add formatter idempotence tests:
formatting an already formatted file changes nothing.” (`Arc.md:8111`)

**Status:** `verified` after the complete suite, verified audit generation,
documentation, toolchain, and final integrity checks passed.

## Scope and evidence

The acceptance policy is `spec/formatter-idempotence.md`. The test discovers
all current runnable Arc examples under `examples/` recursively; the current
corpus contains `control_flow/Main.Arc`, `functions/Main.Arc`, and
`hello/Main.Arc`. Each file is loaded through `load_source_file`, which
normalizes permitted CRLF input to Arc's canonical LF source before
`format_source` is called. The formatted result is formatted again and the two
UTF-8 byte strings must match exactly.

Additional test inputs exercise nested blocks, if/else, switch, counting and
while/do-while loops, normal/raw strings, interpolation, Unicode escapes, and
escaped character values. These support the same idempotence contract without
combining Task 129 with Task 130 AST equality or Task 131 CLI behavior.

## Test-first record

The first test run failed because this Task129 evidence did not yet exist and
because the initial test harness passed raw CRLF bytes directly to the
lower-level `format_source` API, producing `ARC100`. Arc's frozen Task32
source policy requires CRLF normalization at the canonical loader boundary;
the example test now calls `load_source_file` before formatting. This was a
test-harness correction, not a formatter-source change.

The first evidence assertions also exposed wording mismatches (`idempotent`
versus `idempotence`, and `second pass` versus `second time`). The assertions
were aligned to the policy wording. After those test-only corrections, the
four focused tests pass 4/4, and the Task127–129/compiler/source-loader/CI/
Task36–37 regression slice passes 54/54.

## Verification

- Focused Task129 tests: 4/4 passed.
- Related Tasks127–129, compiler, source-loader/Task32, Task26 CI, and
  Tasks36–37 regressions: 54/54 passed.
- Complete unguarded suite: 714 tests in 667.073 seconds, `OK`, no skips.
- The preliminary audit correctly retained Task129 as
  `implemented_not_verified` while the full suite was pending. After all
  verification evidence passed, the verified-state roadmap-audit regression
  passed 1/1 in 54.364 seconds; its generator emitted 770 individual task
  records plus the 64-phase/860-task board with Task129 `verified` and
  Task130 `implemented_not_verified`.
- Documentation links: 267 checked, 54 local, 0 errors.
- Stage0: Python 3.13.17, `status=bootstrap_compiler`, `native_output=false`.
- Toolchain lock: valid with zero errors; native x86-64 Linux/ELF assembler
  and linker remain unavailable on this Windows host.
- `python -m compileall -q compiler scripts tests` passed.
- Final `git diff --check` and staged `git diff --cached --check` passed.

No formatter/compiler source implementation changed for Task129; the task
adds a dedicated automated regression corpus. The generated audit and task
manifest both classify it as `verified`.

Python remains temporary Stage 0, and native compilation and Arc
self-hosting are not claimed complete.
