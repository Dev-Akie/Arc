# Arc canonical formatter style

This document specifies formatter output for syntax accepted by the current
Stage 0 front end. It defines presentation only and does not change Arc's
authoritative grammar, type system, or runtime semantics.

## Whitespace and indentation

- Use LF line endings and exactly one final newline.
- Emit no trailing spaces or tabs.
- Separate adjacent top-level declarations with exactly one blank line; do not
  add blank lines inside a block unless a later explicit style rule requires
  one.
- Indent each nested block by four spaces. Never use tabs for indentation.
- Put one statement on each line.
- Put one space around infix operators and after commas. Keep a single space
  between a control keyword and its condition parentheses.

## Braces

- Put an opening brace on the same line as the declaration or control header,
  preceded by one space.
- Put each closing brace on its own line, aligned with the matching header.
- Indent switch options and `default` one block level beneath `switch`; indent
  their bodies one additional level.
- Put `else` on its own line aligned with its `if` chain.

## Semicolons

- End variable declarations, expression statements, returns, `break`, and
  `continue` with one semicolon.
- End function declarations and completed compound statements with the
  grammar-required semicolon after the closing brace.
- An `if`/`else if`/`else` chain receives one semicolon after the final branch,
  never between connected branches.
- A `switch` receives one semicolon after its closing brace; individual
  `option` and `default` arm braces have no semicolon.
- `repeat` and `while` statements receive a semicolon after their closing
  brace. A `do while` statement receives its semicolon after the condition.

The formatter in `compiler/stage0/arc0/formatter.py` emits this style by
walking the parsed AST. Task 127 verifies exact canonical layout. Task 128
separately owns semantic and string-content preservation; Tasks 129 and 130
own the dedicated idempotence and AST round-trip contracts; Task 131 owns the
`fmt` CLI acceptance. This style record does not imply those later tasks are
complete.
