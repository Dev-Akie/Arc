# Global Task 110 — function declarations, parameters, and return annotations

**Authoritative definition:** “Implement function declarations, parameters, and return annotations.” (`Arc.md:8083`)

Status: `implemented_not_verified`

## Normative syntax

The authoritative source is `spec/Arc.ebnf`:

```ebnf
FunctionDeclaration = [ Visibility ] Type Identifier "(" [ ParameterList ] ")" Block ";" ;
ParameterList       = Parameter { "," Parameter } ;
Parameter           = Type Identifier ;
Visibility          = "public" | "private" | "protected" | "internal" ;
```

`Type` and `TypeName` are defined in the same EBNF. A function's return type
and every parameter type are explicit. Global Task 55 freezes that syntax's
policy details: omitted visibility means `internal`, parameter order is source
order, and the complete function declaration ends with `};`. The obsolete
`function` keyword and declaration-level arrow-return form remain rejected.
Task 42 separately requires explicit parameter and return annotations.

## Implementation boundary

`Parser.parse_declaration` recognizes the optional visibility and return type;
`Parser.parse_function_after_header` parses the ordered typed parameter list,
body block, and required declaration semicolon. `FunctionDecl` stores the name,
return `TypeRef`, `Parameter` list, body, visibility, source span, and
documentation. Each `Parameter` stores its name, explicit `TypeRef`, and span.

Task 110 verifies parsing and AST construction. Function signature resolution,
return-path/type checking, calls, execution, formatting, and typed-IR behavior
remain covered by their own Task 42/55 and later compiler/runtime tasks. This
record does not describe the reference evaluator as native compilation.

## Test-first evidence

`tests/test_task_110_function_declarations.py` uses the lexer/parser-to-AST
boundary and checks the exact roadmap definition and EBNF. Its positive
coverage includes every builtin scalar type in both return and parameter
positions, array annotations, all visibility forms and the default, empty and
ordered parameter lists, AST serialization, source-span ownership, and the
complete `};` declaration boundary. Negative cases require stable syntax
diagnostics for missing names/types, malformed parameter lists, missing
parentheses or blocks, a missing closing brace or declaration semicolon, and
the obsolete `function` keyword.

The first test run exposed two span omissions in already existing parser code:
the `FunctionDecl` span started at the return type rather than at an explicit
visibility modifier, and an array `TypeRef` span omitted `[]`. The failing
assertions were added before the minimal parser fixes. The declaration span now
starts at the first token and includes the trailing semicolon; array type spans
include both brackets. These changes preserve the EBNF and Task 103 ownership
rules.

## Verification matrix

| Requirement | Evidence | Current result |
| --- | --- | --- |
| Exact Task 110 definition and grammar | this record; `spec/Arc.ebnf`; focused test | focused test passes |
| Explicit return annotations and builtin types | parser, `TypeRef`, focused type matrix | focused test passes |
| Empty and ordered typed parameters | `Parameter`; focused AST assertions | focused test passes |
| Optional visibility and default | parser; Task 55 policy; focused matrix | focused test passes |
| Complete declaration/source spans | `Parser.parse_declaration`, `parse_type`; Task 110 span assertions | focused test passes |
| Malformed declaration diagnostics | Task 110 negative matrix | focused test passes |
| Complete suite, generated audit/board | contributor/roadmap reproduction and recorded full-suite checks | passed |
| Independent public-clone evidence | implementation commit `56b525d14f939fdd605126e1f5ccc5768e63929e` | first public gate passed; synchronized-record gate pending |

## Verification results

- Task 110 focused contract: 7/7 passed after both test-first span fixes.
- Task 42/55 and Task 102/103/108/109/110 regressions: 45/45 passed.
- Roadmap audit: 4/4 passed; its Task 30 clean-copy contributor-reproduction
  check completed successfully. The generated audit contains 770 individual
  records and keeps Task 110 `implemented_not_verified`.
- Project board: 64 phases and 860 tasks; Task 109 is `verified`, Task 110 is
  `implemented_not_verified`, and Task 111 remains `implemented_not_verified`.
- Complete guarded suite: 555 tests in 62.077 seconds, `OK (skipped=2)`.
- Documentation links: `checked=225 local_links=53 errors=0`. Stage 0 build
  check passed with `native_output=false`; the toolchain lock is valid while
  native Linux/ELF remains blocked on the Windows host. `compileall` and
  `git diff --check` passed.
- Implementation/evidence commit `56b525d14f939fdd605126e1f5ccc5768e63929e`
  is pushed to public `main`; its independent public clone reports
  `clean_git_clone=true`, `all_checks_passed=true`,
  `clean_tree_after_checks=true`, and 555 tests passed with two expected
  skips. The synchronized-record clone gate and verified-state promotion
  remain pending, so Task 110 stays `implemented_not_verified`.

## Sequence and project boundaries

Task 56 remains globally earliest incomplete (`deferred`) under its exact
`Arc.md:7999` clause. Tasks 57–109 are verified, so Task 110 is the earliest
active prerequisite-satisfied task. Task 111 remains the next task and is not
being advanced in this record.

Python is temporary Stage 0 only. The reference evaluator remains separate
from compiler/native compilation. Native code generation and a compiler
implemented in Arc with genuine self-hosting remain long-term objectives.
