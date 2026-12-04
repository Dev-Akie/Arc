<!-- SPDX-License-Identifier: Apache-2.0 -->

# Arc lexer and parser diagnostic code policy

## Scope

This catalogue defines the stable diagnostic identifiers assigned to the Arc 0.1 Stage 0 lexer and parser. The complete source inventory contains 11 lexer codes and 64 parser codes. The numeric ranges follow Global Task 81 diagnostic category policy: lexer `ARC100–ARC199` is lexical, parser `ARC200–ARC299` is syntax. The actual currently assigned list is maintained in `docs/task-122-diagnostic-codes.json` and tested against every literal code call site in the lexer and parser.

This policy makes no Arc grammar or type-system change.

## Stability rules

- A code identifies one stable diagnostic condition and must never be reused for a different condition.
- Existing code assignments remain stable when message wording can be clarified without changing the condition being diagnosed.
- A newly discovered distinct condition receives a new code in the correct phase range and is added to the machine-readable inventory and regression tests in the same change.
- Repeated use is allowed only where the condition is the same: `ARC224` has two `else` parser call sites, both meaning that `if` is expected after `else`.
- `ARC263` is an unassigned gap, not a currently defined error code.
- `ARC213` remains listed because its existing source call site assigns that code, but the current `looks_like_type_declaration` lookahead requires an identifier in that position. Thus the code site is presently unreachable and this record does not claim that the parser emits `ARC213`. Reclassifying that syntax path requires a separately reviewed parser decision.
- Error categories continue to be resolved by the numeric ranges centralized in `compiler/stage0/arc0/diagnostics.py`.

## Current code inventory

| Code | Phase | Category | Stable diagnostic condition |
|---|---|---|---|
| `ARC100` | lexer | lexical | Unexpected character cannot begin any Arc token. |
| `ARC101` | lexer | lexical | Block comment reaches end of input before its closing delimiter. |
| `ARC102` | lexer | lexical | Physical newline occurs before a normal or raw string terminates. |
| `ARC103` | lexer | lexical | Unicode escape is malformed or does not denote a Unicode scalar. |
| `ARC104` | lexer | lexical | String or character literal contains an unsupported escape sequence. |
| `ARC105` | lexer | lexical | Normal or raw string literal reaches end of input without a closing quote. |
| `ARC106` | lexer | lexical | Character literal reaches end of input without a closing quote. |
| `ARC107` | lexer | lexical | Character literal does not contain exactly one Unicode scalar. |
| `ARC108` | lexer | lexical | String interpolation has unbalanced braces or an empty expression. |
| `ARC109` | lexer | lexical | Numeric literal has invalid digits, separators, exponent, or numeric form. |
| `ARC110` | lexer | lexical | Numeric literal uses an unknown or incompatible suffix. |
| `ARC200` | parser | syntax | Obsolete function keyword is used for a top-level declaration. |
| `ARC201` | parser | syntax | Import or export syntax is outside the Arc 0.1 Stage 0 subset. |
| `ARC202` | parser | syntax | Top-level declaration has no name after its type. |
| `ARC203` | parser | syntax | Visibility modifier is applied to a non-function declaration. |
| `ARC204` | parser | syntax | Type-first variable declaration has no initializer. |
| `ARC205` | parser | syntax | Type-first declaration is missing its terminating semicolon. |
| `ARC206` | parser | syntax | Function parameter is missing its name after the parameter type. |
| `ARC207` | parser | syntax | Function parameter list is missing its closing parenthesis. |
| `ARC208` | parser | syntax | Function declaration is missing its terminating semicolon. |
| `ARC209` | parser | syntax | Variable or constant declaration is missing its name. |
| `ARC210` | parser | syntax | Variable or constant declaration is missing its initializer operator. |
| `ARC211` | parser | syntax | Variable or constant declaration is missing its terminating semicolon. |
| `ARC212` | parser | syntax | Empty statement is not part of the Arc 0.1 subset. |
| `ARC213` | parser | syntax | Type-first local declaration is missing its variable name. |
| `ARC214` | parser | syntax | Type-first local declaration is missing its initializer operator. |
| `ARC215` | parser | syntax | Type-first local declaration is missing its terminating semicolon. |
| `ARC216` | parser | syntax | Return statement is missing its terminating semicolon. |
| `ARC217` | parser | syntax | Break statement is missing its terminating semicolon. |
| `ARC218` | parser | syntax | Continue statement is missing its terminating semicolon. |
| `ARC219` | parser | syntax | Obsolete function keyword is used as a statement. |
| `ARC220` | parser | syntax | Expression statement is missing its terminating semicolon. |
| `ARC221` | parser | syntax | Block is missing its opening brace. |
| `ARC222` | parser | syntax | Block is missing its closing brace. |
| `ARC223` | parser | syntax | Complete conditional statement is missing its terminating semicolon. |
| `ARC224` | parser | syntax | Else clause is not followed by the required if keyword. |
| `ARC225` | parser | syntax | Conditional branch is missing the opening parenthesis before its condition. |
| `ARC226` | parser | syntax | Conditional branch is missing the closing parenthesis after its condition. |
| `ARC227` | parser | syntax | Switch statement is missing the opening parenthesis. |
| `ARC228` | parser | syntax | Switch expression is missing its closing parenthesis. |
| `ARC229` | parser | syntax | Switch statement is missing its opening brace. |
| `ARC230` | parser | syntax | Switch statement contains more than one default clause. |
| `ARC231` | parser | syntax | Switch body contains a token other than option, default, or its closing brace. |
| `ARC232` | parser | syntax | Switch statement is missing its closing brace. |
| `ARC233` | parser | syntax | Complete switch statement is missing its terminating semicolon. |
| `ARC234` | parser | syntax | Indexed repeat-each binding is missing its index name. |
| `ARC235` | parser | syntax | Indexed repeat-each binding is missing the comma between names. |
| `ARC236` | parser | syntax | Indexed repeat-each binding is missing its item name. |
| `ARC237` | parser | syntax | Indexed repeat-each binding is missing its closing parenthesis. |
| `ARC238` | parser | syntax | Repeat-each loop is missing its item binding. |
| `ARC239` | parser | syntax | Repeat-each loop is missing the in keyword. |
| `ARC240` | parser | syntax | Repeat-each loop is missing its terminating semicolon. |
| `ARC241` | parser | syntax | Repeat-range loop is missing its loop variable name. |
| `ARC242` | parser | syntax | Repeat-range loop is missing the from keyword. |
| `ARC243` | parser | syntax | Repeat-range loop is missing the to keyword. |
| `ARC244` | parser | syntax | Repeat-range loop is missing its terminating semicolon. |
| `ARC245` | parser | syntax | While loop is missing the opening parenthesis before its condition. |
| `ARC246` | parser | syntax | While loop is missing the closing parenthesis after its condition. |
| `ARC247` | parser | syntax | While loop is missing its terminating semicolon. |
| `ARC248` | parser | syntax | Do-while loop is not followed by the while keyword. |
| `ARC249` | parser | syntax | Do-while condition is missing its opening parenthesis. |
| `ARC250` | parser | syntax | Do-while condition is missing its closing parenthesis. |
| `ARC251` | parser | syntax | Do-while statement is missing its terminating semicolon. |
| `ARC252` | parser | syntax | Type position does not contain a recognized type name. |
| `ARC253` | parser | syntax | Array type is missing its closing bracket. |
| `ARC254` | parser | syntax | Assignment target is not a variable, index expression, or member expression. |
| `ARC255` | parser | syntax | Function call argument list is missing its closing parenthesis. |
| `ARC256` | parser | syntax | Index expression is missing its closing bracket. |
| `ARC257` | parser | syntax | Member access operator is missing the member name. |
| `ARC258` | parser | syntax | Parenthesized expression is missing its closing parenthesis. |
| `ARC259` | parser | syntax | Array literal is missing its closing bracket. |
| `ARC260` | parser | syntax | Token cannot begin an Arc expression. |
| `ARC261` | parser | syntax | Nested block statement is missing its terminating semicolon. |
| `ARC262` | parser | syntax | Switch option clause appears after a default clause. |
| `ARC264` | parser | syntax | Recursive parser nesting exceeds the configured safety limit. |

## Compatibility boundary

This is a diagnostic identifier policy for the temporary Python Stage 0 front end. The reference evaluator remains separate from the compiler; a diagnostic inventory does not describe interpretation as native compilation. No Arc grammar or type-system change is made here. Native code generation and a compiler written in Arc, followed by genuine self-hosting, remain required project goals.

## Verification

`tests/test_task_122_diagnostic_codes.py` checks the authoritative Task 122 wording, inventory cardinality, uniqueness, categories, coverage of every literal code-emission site, previously untested diagnostic emissions, the unassigned `ARC263` gap, and the documented `ARC213` reachability limitation. See `docs/task-122-diagnostic-codes.md` and `decisions/0064-task-122-diagnostic-codes.md` for task evidence.
