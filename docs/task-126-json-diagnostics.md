# Global Task 126 - JSON diagnostics

**Exact authoritative requirement:** "Support JSON diagnostics with file,
range, code, severity, and message." (`Arc.md:8108`)

**Status:** `verified` after the complete Task 126 acceptance and repository
verification gates passed.

## Implementation

`compiler/stage0/arc0/diagnostics.py` serializes `file`, `range`, `code`,
`severity`, and `message` for each diagnostic. Spanful diagnostics carry the
source path and one-based half-open range coordinates. A diagnostic without a
source span uses explicit JSON `null` values for `file` and `range`, unless a
source-loader failure identifies the requested file; that failure reports the
file and a null range because the source could not be mapped. The CLI passes
the requested path into those loader diagnostics.

Both the legacy `--json` array and the existing
`--diagnostics-format json` editor envelope retain the same per-diagnostic
fields. Terminal colors are not added to JSON. The Task 59 runtime stream
separation remains intact.

## Evidence

- Normative reporting shape: `spec/diagnostics-json.md`.
- Acceptance tests: `tests/test_task_126_json_diagnostics.py`.
- Audit generation: `scripts/generate_task_audit.py` requires the Task 126
  focused suite and a complete evidence manifest before emitting `verified`.
- Implementation: `compiler/stage0/arc0/diagnostics.py` and
  `compiler/stage0/arc0/cli.py`.

## Verification evidence

The test-first baseline failed three checks: the Task 126 evidence artifact
was missing, source-loader JSON lacked the required location keys, and
spanless JSON omitted those keys. After implementation, the focused Task 126
suite passes 6/6 and the related Task 126/59/84/125/source-loader/CLI slice
passes 36/36. The standard unguarded command `python -m unittest discover -s
tests -q` passes 702/702 tests in 673.423 seconds (`OK`), with no skipped
tests. `tests.test_roadmap_audit` passes 5/5; its generator wrote all 770 task
records and the 64-phase/860-card board. Final audit generation also exits 0
and classifies Task126 `verified`. Documentation links pass 261 checked / 53
local / 0 errors; Stage 0 reports Python 3.13.17, `bootstrap_compiler`, and
`native_output=false`; the toolchain lock is valid with native x86-64
Linux/ELF tools unavailable on this Windows host; `compileall` and
`git diff --check` pass. The diff check emits only Git line-ending conversion
warnings. Arc syntax and type-system specifications are unchanged. Python
remains temporary Stage0, the reference evaluator remains separate, and no
native compilation or self-hosting is claimed.
