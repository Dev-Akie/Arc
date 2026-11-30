# Arc 0.1 identifier and keyword policy

This document is the normative implementation extract for Global Task 35. The
authoritative task definition remains in `Arc.md:7972`:

Freeze identifier start/continuation rules, Unicode identifier policy, reserved words, contextual keywords, and naming conventions.

> Freeze identifier start/continuation rules, Unicode identifier policy,
> reserved words, contextual keywords, and naming conventions.

The policy is an Arc 0.1 first-stable-release profile of the broader syntax
inventory in `Arc.md`. It does not silently claim that unsupported Arc 1.6
features have been implemented by the temporary Stage 0 compiler.

## Identifier boundaries

- Identifiers are case-sensitive. `userName`, `UserName`, and `USERNAME` are
  three different names.
- Arc 0.1 chooses the ASCII-only option explicitly permitted by `Arc.md:4775–4776`.
  UTF-8 source files and UTF-8 string/character values remain supported, but
  non-ASCII identifier characters are not accepted in this edition.
- The first character is one ASCII letter (`A-Z` or `a-z`) or `_`.
- Identifier continuation characters are one ASCII letter, an ASCII digit (`0-9`), or
  `_`.
- An identifier cannot contain whitespace. Whitespace separates tokens and is
  never part of a name.
- A digit cannot start an identifier. For example, `item2` is one identifier,
  while `2items` is an integer token followed by an identifier and is not a
  valid name.
- Backtick-quoted or otherwise escaped identifiers are not part of the stable
  Arc 0.1 grammar.
- The lexer reports a non-ASCII or otherwise unsupported identifier character
  with the existing `ARC100` unexpected-character diagnostic. There is no NFC
  normalization step because this edition does not admit Unicode identifiers.

The implementation is centralized in `compiler/stage0/arc0/lexer.py` with the
ASCII regular expressions `IDENT_START_RE` and `IDENT_CONT_RE`. `parse_type`
also rejects a future/reserved keyword where a type name is required; ordinary
user-defined type names remain ASCII identifiers.

## Reserved words

The following words are reserved, case-sensitive, and cannot be used as
unescaped identifiers in Arc 0.1. Some are reserved ahead of their Stage 0
implementation so that later grammar additions do not silently change the
meaning of existing source:

```text
var const type record struct class enum interface trait property
public private protected internal static virtual abstract final
extends implements new this super as is
if else switch repeat while do break continue return
throw try catch finally defer guard using assert
async await spawn yield move borrow mut unsafe throws extern
import export namespace package
true false null void and or not function
```

`function` is an obsolete reserved spelling. It is not an Arc 1.6 declaration
keyword, but retaining it in the reserved set allows the parser to provide the
stable migration diagnostic telling the author to put the return type before
the function name. `method` and `constructor` are deliberately absent: they
are descriptive names, not declaration keywords, as required by `Arc.md:2918–
2920` and `Arc.md:10314–10317`.

The inventory is represented by `RESERVED_WORDS` in the Stage 0 lexer and is
tested as an exact set. Keyword matching is case-sensitive: `if` is reserved,
but `If` is an identifier.

## Contextual keywords

The following words are recognized lexically as keywords but have grammar
meaning only in the indicated constructs:

| Word | Context |
| --- | --- |
| `option`, `default` | `switch` clauses |
| `each`, `in` | `repeat each` iteration |
| `from`, `to`, `step` | `repeat` range iteration |

They remain reserved in Arc 0.1, so the Stage 0 grammar does not permit them
as arbitrary binding names. Their contextual classification describes where
the parser assigns their meaning; it does not make them safe general-purpose
identifiers.

Web-domain words such as `web`, `app`, `page`, `component`, `style`, `server`,
`route`, `view`, `state`, `responsive`, and `on` are not global keywords.
`Arc.md:9707–9712` requires them to be recognized only inside a future,
documented web grammar context, so the current lexer leaves them as ordinary
identifiers. Likewise, `case`, `match`, `for`, `loop`, and `fallthrough` are
not Arc 1.x branch/declaration keywords.

Attributes such as `@override` are a separate future attribute form. Bare
`override` is not reserved, and the current Stage 0 lexer does not claim to
parse attributes.

## Naming conventions

Naming conventions improve readability and API consistency; they are not
lexical validity rules and violating one is not a compiler error in Arc 0.1.

| Entity | Convention | Example |
| --- | --- | --- |
| Variables, constants, functions, properties, parameters | `camelCase` | `itemCount`, `maxAttempts`, `readFile` |
| Types, classes, modules, packages | `PascalCase` | `FileReader`, `HttpServer`, `Arc.Core` |

Constants do not require an all-uppercase spelling. `maxAttempts` is the
canonical style in the authoritative examples; a constant is semantically
constant because of `const`, not because its name is uppercase. Acronyms are
treated as part of the word (`httpServer`, `HttpServer`) rather than creating a
second keyword or identifier rule.

## Boundaries and compatibility

This policy freezes the source/lexer/parser contract for the current Arc 0.1
slice. It does not implement Unicode identifier normalization, spoofing
analysis, web DSL parsing, attributes, modules, classes, or the permanent Arc
compiler. Python remains only the Stage 0 bootstrap language, and the separate
reference evaluator remains a semantic oracle rather than a native compiler.
