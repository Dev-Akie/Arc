<!-- SPDX-License-Identifier: Apache-2.0 -->

# Global Task 80 — source identity and mapping

Status: verified

## Exact authoritative definition

`Arc.md:8035` defines Global Task 80 as:

> Implement source file identity, line/column tracking, byte offsets, and
> source-span data structures.

The exact requirement is: Implement source file identity, line/column tracking, byte offsets, and source-span data structures.

## Implementation

`compiler/stage0/arc0/source.py` now provides the source-map boundary used by
the lexer, parser, diagnostics, and AST:

- `SourceFile.identity`/`source_id` preserve the stable requested source
  identity while retaining the existing `path` field.
- `SourceFile.line_starts` and `byte_line_starts` map one-based diagnostic
  lines to character and UTF-8 byte boundaries.
- `SourceFile.byte_offset_at` and `char_offset_at_byte` convert only exact
  UTF-8 boundaries and reject out-of-range or interior-code-point offsets.
- `SourceFile.line_column_at` provides one-based line/column tracking for
  character boundaries.
- `SourceSpan` retains character-index `start`/`end` for existing source
  slicing and exposes `start_byte`/`end_byte` plus explicit byte-offset
  aliases. `make_span` populates both coordinate systems.

The implementation supports multibyte UTF-8 text without treating a Python
character index as a byte offset. Existing lexer/parser behavior remains
compatible because their text slicing continues to use character indices.

## Sequencing boundary

The later Part XL Task 792 source-buffer/span work remains independently
classified as `partially_implemented`; this Task 80 record verifies only the
official global Task 80 requirement at its proper sequence point. No later
Part XL task is being used to justify a global sequence skip.

Python remains only the temporary Stage 0 bootstrap. Source mapping is a
compiler front-end data boundary, not native compilation; the reference
evaluator remains separate; and the long-term Arc-written self-hosting
requirement remains unchanged.

## Verification evidence

Implementation commit: `4b57171d630a971a544ee4fe7ba75d277534618c`.

- `python -m unittest tests.test_task_80_source_mapping -q`: 5/5 passed.
- Source/loader/policy/CLI/compiler compatibility gate: 37/37 passed.
- Roadmap and project-board gate: 9/9 passed.
- Complete local suite: 390 tests passed in 393.379 seconds (`OK`).
- Documentation links: `checked=167 local_links=53 errors=0`.
- Toolchain lock validation: `lock_valid=true`; native status is honestly
  `blocked` because this Windows host has no verified x86-64 Linux/ELF
  assembler/linker path.
- `python -m compileall -q compiler scripts tests` and `git diff --check`
  passed.
- Public clean-clone reproduction of `https://github.com/Dev-Akie/Arc.git`
  at `4b57171d630a971a544ee4fe7ba75d277534618c` reported
  `all_checks_passed=true`, `clean_git_clone=true`,
  `clean_tree_after_checks=true`, 390 tests with two expected skips, a
  passing 770-record audit, and documentation links
  `checked=167 local_links=53 errors=0`.

The authoritative audit, task tracker, roadmap note, generated board, ADR,
CI gate, and this record are synchronized. Task 81 is now the next global
task. The later Part XL Task 792 source-buffer/span work remains separately
classified and is not used as a sequence skip.
