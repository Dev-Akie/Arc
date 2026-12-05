# Global Task 128 — formatter semantic and string preservation

**Exact authoritative requirement:** “Ensure formatting preserves program
semantics and does not silently alter string contents.” (`Arc.md:8110`)

**Status:** `verified` after the original/formatted semantic tests, complete
suite, generated audit, documentation, Stage 0/toolchain, compileall, and diff
checks passed.

## Implementation

`compiler/stage0/arc0/formatter.py` renders normal and raw string literals
from their parsed values and interpolation mode. The formatter now re-escapes
character literal values for backslash, quote, LF, CR, and tab. This fixes a
reproduced defect in which a character such as ` '\n' ` was emitted with an
actual line break inside the character literal, so the formatted program
could not be parsed.

The preservation contract is in `spec/formatter-preservation.md`. The
acceptance tests compare original and formatted Arc programs through the
separate reference evaluator, asserting exact output and exit values. Coverage
includes normal escape sequences, raw path-like strings and braces, text
interpolation, Unicode scalar escapes, escaped literal braces, control flow,
and escaped character values.

## Evidence

- Implementation: `compiler/stage0/arc0/formatter.py`.
- Preservation policy: `spec/formatter-preservation.md`.
- Acceptance tests: `tests/test_task_128_formatter_semantics.py`.
- Machine-readable evidence/status: `docs/task-128-formatter-preservation.json`.
- Generated audit gate: `scripts/generate_task_audit.py` requires the focused
  tests and the complete Task128 evidence manifest before emitting `verified`.

## Test-first result

The initial five-test run failed the evidence assertion because Task128's
record/spec/manifest were absent, and the character-literal preservation test
reproduced invalid formatted source with `ARC107` and parser diagnostics. The
normal/raw string, interpolation/Unicode/braces, and control-flow semantic
comparisons passed before the implementation fix. After re-escaping
character values, all four behavior tests pass and the full Task128 focused
suite passes 5/5.

## Verification evidence

- Focused Task128 acceptance: `python -m unittest
  tests.test_task_128_formatter_semantics -v` — 5/5 passed.
- Related Task128/Task127/compiler/Tasks36–37/55/92 formatter and string
  regressions — 49/49 passed.
- Complete unguarded suite: `python -m unittest discover -s tests -q` — 710
  tests in 683.104 seconds, `OK`, no skips. The Git `GIT_CONFIG_*` overrides
  were cleared for clean-clone setup.
- Audit regression: the Task127/128 per-task generator check passed 1/1 while
  Task128 remained `implemented_not_verified`.
- Documentation links: 265 files checked, 54 local links, 0 errors.
- Stage0 build check: Python 3.13.17, `status=bootstrap_compiler`,
  `native_output=false`.
- Toolchain lock: `lock_valid=true`, zero errors; the native x86-64 Linux/ELF
  assembler/linker remains unavailable on this Windows host.
- `python -m compileall -q compiler scripts tests` passed.
- Verified-state audit regression passes 1/1 in 64.175 seconds. It invokes
  `scripts/generate_task_audit.py`, which exits 0 and writes 770 individual
  task records plus the 64-phase/860-task board; Task128 is `verified` and
  Task129 remains `implemented_not_verified`. The final direct audit and
  post-record diff-check results are recorded in the current task tracker and
  generated audit.

Python remains the temporary Stage 0 bootstrap. The reference evaluator is
used only as an explicitly separate semantic test oracle, not as native
compilation. Native compilation and Arc self-hosting are not claimed complete.
