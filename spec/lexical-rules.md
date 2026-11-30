# Arc 0.1 lexical rules

- Source is strict UTF-8 and `.Arc` is the canonical case-sensitive extension;
  the source boundary accepts LF/CRLF, normalizes CRLF to LF, and rejects bare
  CR with `ARC005` (see `spec/source-policy.md`).
- Whitespace and newlines separate tokens but do not define blocks. Spaces,
  tabs, and canonical LF are ignored; indentation is not significant and
  braces define blocks (see `spec/comment-policy.md`).
- `//` comments run to LF or EOF. `///` documentation comments are retained
  and may attach to the next declaration. `/* ... */` comments may span lines,
  close at the first `*/`, do not nest, and must terminate; `/** ... */` is
  ordinary block-comment text in Arc 0.1.
- Identifiers begin with an ASCII letter or `_` and continue with letters, digits, or `_` in this first slice. Unicode identifiers remain a later decision.
- Keywords are case-sensitive. `if` is a keyword; `If` is an identifier.
- Integer literals are decimal signed-64-bit values. Float literals contain a decimal point or exponent and use host IEEE-754 double behavior.
- Strings use double quotes and support `\n`, `\r`, `\t`, `\\`, `\"`, and `\u{...}` escapes. `{expression}` interpolation is retained inside string tokens and evaluated by the reference runtime.
- Character literals use single quotes and contain exactly one character after escape processing.
- Simple statements end with `;`. A complete block statement/declaration ends with `};`, except `do { ... } while (...);` where the semicolon follows the condition. Switch options do not have individual semicolons.

The token stream retains file, byte offset, line, and column information for every token so diagnostics can point to source text.
