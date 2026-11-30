# Arc 0.1 comment and whitespace policy

This document is the normative implementation extract for Global Task 33.
The authoritative task definition remains in `Arc.md:7970`:

> Freeze whitespace, indentation significance (not significant), comments,
> documentation comments, and block-comment behavior.

## Whitespace and indentation

- The Task 32 source boundary accepts strict UTF-8, accepts LF and CRLF, and
  presents canonical LF text to the lexer.
- The lexer ignores ASCII space (`U+0020`), horizontal tab (`U+0009`), and
  LF (`U+000A`) between tokens.
- Indentation is not significant. Arc has no indentation tokens, indentation
  stack, or off-side rule; braces define blocks.
- A bare CR is rejected by the source boundary as `ARC005`, rather than being
  treated as another lexer whitespace spelling.

## Ordinary line and block comments

- A line comment beginning with `//` consumes through, but not including, the
  next LF or through EOF.
- `/* ... */` may span lines and closes at the first later `*/`.
- Block comments do not nest. An inner `/*` is comment text.
- `/** ... */` is an ordinary block comment in Arc 0.1; only `///` is the
  documentation-comment form.
- An unterminated block comment reports `ARC101` at its opening delimiter.
- Comment markers in string and character literals are literal text because
  the literal scanner owns the contents after the opening quote.

## Documentation comments

- `///` retains the remainder of its physical line as a `DOC_COMMENT` token,
  removing one optional leading ASCII space from the content.
- Consecutive documentation comments attach in source order to the next
  function or variable declaration when there is no blank physical line.
- A blank line is a blank physical line: LF, optional spaces/tabs, then LF. It leaves the
  token visible but prevents AST attachment.
- A normal nonblank comment line between documentation and a declaration does
  not break attachment.
- This task freezes the source/AST boundary only. Documentation generation,
  link checking, and comment-preserving formatting remain later tooling work.

## Processing order

```text
UTF-8 bytes -> Task 32 source boundary -> canonical LF text
    -> whitespace ignored
    -> /// retained as DOC_COMMENT
    -> // discarded through LF/EOF
    -> /* ... */ discarded through first */
    -> literals and ordinary tokens
    -> braces define parser blocks
```

The behavior is deliberately independent of indentation and is separate from
the reference evaluator. Retaining documentation in the AST does not claim
native compilation or self-hosting.
