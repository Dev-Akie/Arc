<!-- SPDX-License-Identifier: Apache-2.0 -->

# ADR 0023: Global Task 80 source identity and mapping

Status: Accepted; Global Task 80 verified

Authority: Global Task 80 at `Arc.md:8035`:

> Implement source file identity, line/column tracking, byte offsets, and
> source-span data structures.

## Decision

Keep source coordinates in two explicit domains. The existing `SourceFile`
character indices remain the safe slicing coordinates used by the Python
Stage 0 lexer/parser, while a canonical UTF-8 map provides byte offsets for
editor/toolchain diagnostics. Record line starts in both domains, expose
one-based line/column lookup, preserve a stable source identity, and store
both character and byte endpoints on every `SourceSpan`.

Reject byte offsets that fall inside a multibyte UTF-8 code point or outside
the source buffer. This prevents a byte offset from being silently interpreted
as a Python character index and keeps diagnostics deterministic.

## Evidence

The implementation is in `compiler/stage0/arc0/source.py`; lexer spans use it
through `compiler/stage0/arc0/lexer.py`. The dedicated acceptance coverage is
`tests/test_task_80_source_mapping.py`, which passes 5/5. The implementation
commit is `4b57171d630a971a544ee4fe7ba75d277534618c`; the complete suite passes
390 tests, the roadmap/board gate passes 9/9, documentation links pass
`167/53/0`, toolchain lock validation is valid with native status `blocked`,
and the public clean-clone reproduction at that commit passes all recorded
checks with a clean clone/tree. The later Task 792 source-buffer milestone
remains a separate Part XL classification.
