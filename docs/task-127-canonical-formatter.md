# Global Task 127 — canonical formatter

**Exact authoritative requirement:** “Implement a canonical formatter for
whitespace, indentation, braces, and semicolon placement.” (`Arc.md:8109`)

**Status:** `verified` after the exact-output tests, complete suite, generated
audit, documentation, Stage 0/toolchain, compileall, and diff checks passed.
The formatter source already met the inspected layout contract, so existing
working formatting code was preserved.

## Implementation inspected

The existing compiler-owned Stage 0 formatter is
`compiler/stage0/arc0/formatter.py`. `format_source` parses/checks source
through the compiler pipeline and renders the resulting AST; `format_program`
separates top-level declarations; `format_statement` renders block indentation,
braces, and the semicolon conventions for declarations, statements,
conditionals, switch arms, repeat, while, do-while, and nested blocks.
Formatting is currently limited to the syntax accepted by this temporary
Stage 0 front end.

The canonical output rules are frozen in `spec/formatter-style.md`. The exact
golden-output tests cover irregularly spaced source, top-level declarations,
four-space nesting, braces, and the compound-statement semicolon forms across
conditionals, switches, and loops.

## Evidence and scope boundary

- Implementation: `compiler/stage0/arc0/formatter.py`.
- Output policy: `spec/formatter-style.md`.
- Acceptance tests: `tests/test_task_127_canonical_formatter.py`.
- Machine-readable evidence and status: `docs/task-127-canonical-formatter.json`.
- Audit gate: `scripts/generate_task_audit.py` requires the focused acceptance
  suite and the complete Task 127 verification manifest before classifying
  this task as `verified`.

This task covers canonical layout of AST-supported source. It does not claim
the Task 128 semantic/string-content requirement, Task 129's dedicated
idempotence requirement, Task 130's AST round-trip requirement, or Task 131's
CLI acceptance. The formatter remains part of temporary Python Stage 0; the
reference evaluator remains separate from compiler/native behavior. Native
compilation and Arc self-hosting are not claimed complete.

## Test-first result

Before this record and its style specification existed, the new focused suite
first failed its evidence assertion because the Task 127 record was missing;
both golden-output behavior tests passed against the existing formatter. After
the record was added, one run exposed that the definition wraps across
Markdown lines, so the test now compares normalized document whitespace. The
final focused run passes 3/3. The formatter source was retained; no formatting
behavior or unrelated compiler code was rewritten.

## Verification evidence

- Focused Task127 acceptance: `python -m unittest
  tests.test_task_127_canonical_formatter -v` — 3/3 passed.
- Formatter/compiler/syntax regression slice (Task127, compiler, Task26,
  Tasks36–37, Tasks51–55, Task111): 79/79 passed.
- Complete unguarded suite: final `python -m unittest discover -s tests -q` —
  705 tests in 719.956 seconds, `OK`, no skips. An earlier run with inherited
  malformed `GIT_CONFIG_*` variables failed four clean-checkout/reproducibility
  checks; rerunning the same suite after removing those process-local
  overrides passed. No project code was changed to mask that environment issue.
- Documentation links: 263 files checked, 54 local links, 0 errors.
- Stage0 build check: passed with Python 3.13.17, `status=bootstrap_compiler`,
  `native_output=false`.
- Toolchain lock validation: passed, `lock_valid=true`, zero errors; native
  x86-64 Linux/ELF assembler/linker remains unavailable on this Windows host.
- Byte compilation: `python -m compileall -q compiler scripts tests` passed.
- Final audit generation exits 0 and writes all 770 task records plus the
  64-phase/860-task board; Task127 is `verified` and Task128 remains
  `implemented_not_verified`. `git diff --cached --check` reports no
  whitespace errors. Git's line-ending conversion notices are informational.

Python remains the temporary Stage0 bootstrap, the reference evaluator remains
separate from compiler/native execution, and native compilation and Arc
self-hosting are not claimed complete. Task128 is the next globally eligible
task; no Task128 requirements were used to promote Task127.
