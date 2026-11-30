# Global Task 35 — identifier and keyword policy

Status: `verified`

Authoritative definition: `Arc.md:7972`

Freeze identifier start/continuation rules, Unicode identifier policy, reserved words, contextual keywords, and naming conventions.

> Freeze identifier start/continuation rules, Unicode identifier policy,
> reserved words, contextual keywords, and naming conventions.

## Decision

Arc 0.1 freezes the ASCII-only first-stable-release option allowed by
`Arc.md:4775–4776`. Source and string values remain strict UTF-8, but names
are deliberately restricted to predictable ASCII spelling until a later task
can provide Unicode normalization and spoofing rules.

- Start: `[A-Za-z_]`.
- Identifier continuation characters: `[A-Za-z0-9_]`.
- Names are case-sensitive; whitespace and digits cannot start a name.
- Non-ASCII identifier characters and backtick escapes are rejected. The
  existing `ARC100` unexpected-character diagnostic is the stable diagnostic
  boundary.
- The exact reserved inventory is centralized in
  `compiler/stage0/arc0/lexer.py:RESERVED_WORDS` and includes the full
  Arc 1.6 core inventory plus obsolete `function` for its migration error.
- `option`, `default`, `each`, `from`, `to`, `step`, and `in` are contextual
  grammar words in switch/repeat positions, but remain reserved in Arc 0.1.
- `method` and `constructor` are ordinary identifiers. `@override` is an
  attribute form, not a bare keyword; web words remain ordinary identifiers
  until a web grammar context is implemented.
- `camelCase` is the convention for variables, constants, functions,
  properties, and parameters. `PascalCase` is the convention for types,
  classes, modules, and packages. Naming style is not a compiler error, and
  constants do not require uppercase names.

## Relationships and examples

`userName`, `UserName`, and `USERNAME` occupy three distinct symbol-table
entries because case sensitivity is part of identity. `_cache2` is valid, while
`2cache` cannot be a single identifier because a digit is not a valid start.
`éclair` and a decomposed `a` + combining accent are rejected rather than
silently normalized. `method` can be a function name, but `if` and `option`
cannot be declaration names. The following names are style examples, not
additional grammar:

```arc
const maxAttempts = 3;
int itemCount = 0;
public int readFile(int retryCount) { return retryCount; };
```

`maxAttempts` is intentionally not `MAX_ATTEMPTS`: const-ness is a type/checker
property, not an uppercase naming rule. `web`, `component`, and `on` remain
identifiers so the future web grammar can assign context-specific meaning
without globally reserving ordinary library/API names.

## Implementation evidence

| Requirement | Evidence |
| --- | --- |
| Start/continuation and case rules | `compiler/stage0/arc0/lexer.py` ASCII regexes; `tests/test_task_35_identifier_policy.py::test_frozen_ascii_identifier_boundaries_and_case_sensitivity` |
| Unicode policy and diagnostic | lexer `ARC100` path; `tests/test_task_35_identifier_policy.py::test_unicode_identifiers_are_rejected_without_normalization` |
| Exact reserved inventory | `RESERVED_WORDS`, `KEYWORDS`; `tests/test_task_35_identifier_policy.py::test_reserved_and_contextual_keyword_inventories_are_exact` |
| Contextual classification | `CONTEXTUAL_KEYWORDS`; repeat/switch grammar in `parser.py`; contextual/future-word test |
| Reserved-name rejection | `parser.py::expect_identifier` and `parse_type`; reserved-name test |
| Naming conventions | This record and `spec/identifier-policy.md`; naming-convention test |
| No backtick escape | lexer `ARC100` path; backtick test |

## Verification record

The Task 35 test file was written before the implementation change. Its first
run failed at the missing lexer policy exports, which was the intended red
state. After the lexer inventory, parser type-name guard, and these records
were added, the focused suite passed. The final task close additionally
requires the compiler suite, generated audit/board checks, complete unittest
suite, documentation links, Stage 0/toolchain gates, and `git diff --check`.

This task freezes the current language boundary only. It does not claim native
code generation, a permanent Python compiler, evaluator/native equivalence, or
self-hosting.
