# Global Task 119 — negative parser tests

**Authoritative definition:** “Add negative parser tests for missing semicolons, missing braces, malformed declarations, malformed calls, and malformed control flow.” (`Arc.md:8092`)

**Current status:** `verified`

## Coverage matrix

`tests/test_task_119_negative_parser.py` calls the Arc lexer and parser directly. Its 15 malformed source cases cover all five required categories and assert stable parser diagnostic codes. Every diagnostic is checked to remain within the parser's `ARC2xx` family, to retain the originating `SourceFile`, and to match the exact offending-token or EOF offsets, line, and column.

| Required category | Cases | Expected diagnostics |
|---|---:|---|
| Missing semicolons | 3 | `ARC205`, `ARC216`, `ARC220` |
| Missing braces | 3 | `ARC221`, `ARC222` |
| Malformed declarations | 3 | `ARC209`, `ARC260`, `ARC206` |
| Malformed calls | 3 | `ARC260`, `ARC255`, `ARC260` |
| Malformed control flow | 3 | `ARC225`, `ARC246`, `ARC248` |

The initial focused matrix passes without parser source changes: the current parser already rejects these malformed forms with the expected diagnostics. This task adds regression coverage; it does not change Arc syntax or diagnostics.

## Verification plan

The acceptance gates are the focused Task119 suite, related Task108–116 parser regressions, the complete unittest suite, audit and project-board generation, documentation links, Stage 0/toolchain/compileall checks, and `git diff --check`.

## Verification record

Focused matrix: 5 tests passed, covering 15/15 negative source cases across all five required categories. Expected diagnostic spans match offending tokens or zero-width EOF positions. The complete suite, generated audit, and final commit are pending. Python remains temporary Stage 0 (`native_output=false`); the reference evaluator remains separate from compilation; native compilation and self-hosting are not claimed.
## Verification checkpoint — 2026-12-04

The focused contract passes 5/5 tests and 15/15 malformed inputs, including exact diagnostic offsets and source spans. Related Task108–116 parser regressions pass 85/85. Audit generation emits 770 tasks and a 64-phase/860-task board with Task119 `implemented_not_verified`. The complete suite and final repository gates are still pending, so Task119 is not verified.

## Final verification — 2026-12-04

- Focused Task119 tests: `python -m unittest tests.test_task_119_negative_parser -q` — 5 tests, `OK`.
- Related Task108–116 parser regression tests: 85/85 passed.
- Full suite: `python -m unittest discover -s tests -q` — 643 tests in 618.395 seconds, `OK`.
- Audit generator: `python scripts/generate_task_audit.py` with `ARC_CONTRIBUTOR_GATE=1` — emitted 770 task records and a 64-phase/860-task board. The final generated record classifies Task119 `verified`.
- Documentation links: checked=243, local_links=53, errors=0.
- Stage 0 manifest check: passed; entry point remains `python -m compiler.stage0.arc0`, `native_output=false`.
- Toolchain lock: `lock_valid=true`, errors=0; native x86-64 Linux/ELF assembler/linker remains blocked on this Windows host.
- `python -m compileall -q compiler`: passed.
- `git diff --check`: passed.
- No production parser code changed. Python remains the temporary Stage 0 bootstrap; the reference evaluator is separate from native compilation; native code generation and Arc self-hosting are not claimed complete.

**Verified-state commit:** `02b36320309bd168b43b23b5acbfaa70568d0808` (`test(parser): verify negative syntax categories`).
**Next global task:** Task 120 — “Add parser fuzzing and enforce recursion/depth limits for hostile source input.”
