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
- Identifiers use the frozen ASCII-only Arc 0.1 policy in
  `spec/identifier-policy.md`: they begin with `[A-Za-z_]`, continue with
  `[A-Za-z0-9_]`, and are case-sensitive. Non-ASCII identifier characters and
  backtick-quoted identifiers are rejected with `ARC100`; UTF-8 remains valid
  for source and string/character values.
- The exact reserved and contextual keyword inventories are frozen in
  `spec/identifier-policy.md` and implemented by `RESERVED_WORDS`,
  `CONTEXTUAL_KEYWORDS`, and `KEYWORDS` in the Stage 0 lexer.
- Numeric literals follow the frozen rules in `spec/numeric-literal-policy.md`:
  decimal, `0b`/`0B` binary, `0o`/`0O` octal, and `0x`/`0X` hexadecimal
  integers; decimal floating forms with optional `e`/`E` exponents; and
  separators only between digits in one run. The fixed-width suffix inventory
  is `i8`/`i16`/`i32`/`i64`/`i128`, `u8`/`u16`/`u32`/`u64`/`u128`, `f32`, and
  `f64`. A leading sign is a unary operator, not part of the token. The
  Stage 0 checker defaults unsuffixed values to signed-64-bit `int` or
  double-precision `float`, preserves the other suffixes for future type
  stages, and reports the stable malformed-literal/range diagnostics.
- Normal strings use double quotes and support exactly `\n`, `\r`, `\t`, `\\`, `\"`, and `\u{HEX}` escapes. A single `{expression}` is balanced and interpolated; `{{` and `}}` produce literal braces. `r"..."` raw strings preserve backslashes and braces, do not process escapes, and do not interpolate.
- Character literals use single quotes and contain exactly one Unicode scalar after escape processing. A string index returns a Unicode scalar as `char`, never a partial UTF-8 byte; grapheme and byte operations remain explicit APIs.
- Simple statements end with `;`. A complete block statement/declaration ends with `};`, except `do { ... } while (...);` where the semicolon follows the condition. Switch options do not have individual semicolons.

The token stream retains file, byte offset, line, and column information for every token so diagnostics can point to source text.
