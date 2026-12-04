<!-- SPDX-License-Identifier: Apache-2.0 -->

# Arc text diagnostic snippet policy

## Scope

This policy describes source excerpts in the temporary Python Stage 0
compiler's human-readable diagnostics. It does not change the structured JSON
diagnostic format, diagnostic identifiers, source-span ownership, Arc syntax,
or the type system.

## Text layout

A diagnostic with a source span keeps the stable location header:

```text
path.Arc:line:column: error ARCnnn: message
```

Every source line touched by the span is printed with a one-based line number
and a gutter. A matching gutter row places `^` under the relevant source
columns:

```text
sample.Arc:2:7: error ARC324: bad value
    2 | const value = 42;
      |       ^^^^^^^^^^
```

Spans use half-open source offsets `[start, end)`. A single-line span marks
its covered characters; a multi-line span marks the covered portion of each
line from the start column through the end column. Empty/point ranges and
line-boundary-only portions still receive one caret so the reported boundary
is visible. The gutter width grows to fit the largest displayed line number.

Source columns in the location header follow `SourceFile`'s one-based Unicode
scalar indexing. For terminal alignment, tabs are expanded to eight-column
stops, combining/enclosing marks and format controls contribute zero display
cells, and East Asian wide/full-width characters contribute two cells.

Diagnostics without a source span retain `<unknown>` and do not fabricate a
source excerpt. A hint, when present, remains after the excerpt. JSON output
continues to carry structured file/range/code/severity/message fields and does
not include text gutters or carets.

## Compatibility boundary

The renderer is part of the temporary Stage 0 compiler. It is not the
reference evaluator and does not claim native compilation. Python remains a
temporary bootstrap only; native code generation and an Arc-written,
self-hosted compiler remain required goals.

