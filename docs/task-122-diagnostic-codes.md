<!-- SPDX-License-Identifier: Apache-2.0 -->

# Global Task 122 — stable lexer and parser diagnostic codes

**Authoritative definition (`Arc.md:8104`):** “Define stable diagnostic codes for lexer and parser errors.”

**Status:** `verified`

## Decision and scope

The Arc 0.1 Stage 0 front end already assigns numeric diagnostic codes, but the
complete lexer/parser inventory and reuse rules were not recorded as one
verifiable policy. `spec/diagnostic-codes.md` now defines the meaning and phase
for every literal code-emission site found in the lexer and parser. Its
machine-readable inventory is `docs/task-122-diagnostic-codes.json`.

The inventory includes 11 lexer codes (`ARC100–ARC110`) and 64 parser codes
(`ARC200–ARC262` and `ARC264`). All are unique except that `ARC224` is
intentionally used at two parser sites for the same missing-`if`-after-`else`
condition. `ARC263` remains an unassigned gap. Numeric ranges preserve the
Task81 classification: lexical codes are `ARC100–ARC199`; syntax codes are
`ARC200–ARC299`.

## Test-first evidence

`tests/test_task_122_diagnostic_codes.py` was added before the catalogue. Its
first run was red because the record, policy, and manifest did not exist, and
the new runtime probes exposed three fixture problems plus a dormant parser
code path. The fixtures were moved into function bodies where required by Arc
syntax and corrected to assert the codes actually associated with each
malformation.

The test verifies the complete 75-code inventory against literal code
arguments in the actual lexer and parser source. It also adds public-seam
runtime regressions for the 14 existing lexer/parser codes not previously
named by tests, while existing tests retain coverage of the other active
diagnostics.

The preliminary audit generation passed with 770 individual task records and a
64-phase/860-card project board. The complete suite passes 660 tests in
602.585 seconds (`OK`). Documentation links pass 250 checked / 53 local / 0
errors; the Stage0 manifest passes with `native_output=false`; the toolchain
lock reports `lock_valid=true` while the native Linux/ELF assembler/linker
remains unavailable on this Windows host; compileall and `git diff --check`
pass. The final audit generator wrote 770 individual task records and the
64-phase/860-task project board; both independently classify Task122 as
`verified`.

### Preserved source limitation: ARC213

`ARC213` exists at the local typed-declaration `expect_identifier` call, but
the parser reaches that call only after `looks_like_type_declaration()` has
already required an identifier token in that position. The code site is
therefore currently unreachable. The catalog preserves the existing source
assignment and records the limitation explicitly; this task does not change
the syntax dispatch or claim that an Arc input emits `ARC213`. Changing that
lookahead would alter parse behavior for contextual type-name identifiers and
requires a separately reviewed syntax decision.

## Boundaries

Python remains the temporary Stage 0 bootstrap and does not become Arc's
permanent compiler. This catalog covers lexer/parser diagnostics only. The
reference evaluator remains separate from the compiler. There is no native
compilation claim here and no evaluator-as-compiler claim. The authoritative Arc grammar
and type-system specifications are unchanged. The Arc-written compiler and
genuine self-hosting remain mandatory future goals.

## Verification results

The focused Task122 suite passes 5/5. The related diagnostic/lexer/parser
regression slice passes 57/57, including the existing Task81 formatting and
JSON diagnostic contract, identifier/numeric/string diagnostics, positive and
negative lexical matrices, Task119 malformed syntax tests, and Task120/121
parser checks. All 14 newly added runtime code probes pass. The complete suite
passes 660 tests in 602.585 seconds (`OK`). Final audit generation confirms
Task122 `verified` in both the 770-record audit and 64-phase/860-task board.
Documentation links, Stage 0 manifest, toolchain lock, compileall, and
`git diff --check` pass.

**Next global task:** Task123, only after Task122 is verified and committed.

Verified-state commit: `14d0302adc21e930e33e927cb3db601b6ad42b4a` (`test(frontend): catalog stable lexer and parser diagnostics`).
