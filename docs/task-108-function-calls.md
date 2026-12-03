# Global Task 108 — function calls and argument lists

**Authoritative definition:** “Implement function calls and argument lists.” (`Arc.md:8081`)

Status: verified

## Scope and authoritative syntax

Task 108 verifies Arc 0.1 call-expression syntax and the `Call` AST. The
normative `spec/Arc.ebnf` defines calls as a postfix operation:

```ebnf
PostfixExpression = PrimaryExpression { PostfixOperation } ;
PostfixOperation  = Call | Index | Member | Conversion ;
Call              = "(" [ ArgumentList ] ")" ;
ArgumentList      = Expression { "," Expression } ;
```

Thus zero arguments are allowed, while a non-empty list contains one or more
full expressions separated by commas. The grammar does not allow a trailing
comma. Calls can be composed with other postfix operations according to that
same production.

Task 55's `docs/task-055-function-policy.md` remains authoritative for the
Stage 0 semantic boundary: arguments are positional and retain source order;
the supported semantic callee is a known named function; arity and argument
types are checked there. This parser task does not move semantic checks into
the parser or broaden function overloading, methods, named arguments, or
anonymous callables.

## Existing implementation verified

`compiler/stage0/arc0/parser.py::Parser.parse_postfix` consumes `(`, parses
each argument with `parse_expression`, preserves list order, requires `)`, and
constructs `Call(callee, arguments, span)`. The existing AST node is in
`compiler/stage0/arc0/ast.py`; `ast_to_data` preserves its callee and ordered
argument list, and `validate_ast` checks source ownership and span containment.
The focused tests found no implementation gap, so compiler source was left
unchanged.

Malformed argument expressions report `ARC260`; a missing closing `)` reports
`ARC255`. The parser rejects leading, doubled, and trailing commas, consistent
with the normative grammar.

## Verification contract

`tests/test_task_108_function_calls.py` covers the exact roadmap/grammar
definition; empty and ordered positional lists; full assignment/binary
expressions as arguments; nested calls and argument boundaries; composition
with index/member postfix operations; AST spans, source ownership, and
serialization; and malformed separators and delimiters.

Focused Task 108 contract: 8/8 passed. Task 55 and Task 107 regressions plus
Task 108 pass 26/26. The complete local suite passes 541 tests in 569.226
seconds, `OK`. Edition-freeze validation passes for 16 authority files with no
unreviewed additions; generated audit contains 770 individual task records
and classifies Task 108 as `verified`; documentation links pass
`checked=221 local_links=53 errors=0`; Stage 0 and toolchain validation pass
with native output still blocked; compileall and `git diff --check` pass. The
generated project board contains 64 phases and 860 tasks and selects Task 109
next. The
independent public clone of evidence commit
`2f67170f5ea4a9f57303e4a421d3be3f2c779ec4` passed 148/148 checks with a clean
clone and post-check tree, zero hidden files, 541 tests in 66.233 seconds with
two expected skips, Task 108 focused 8/8, generated audit 770, and docs
`221/53/0`. Verified-state commit `0b14d7be71cc2129b9681958fc973bd6ea4292d8`
also passed its independent final public-clone gate 149/149, with a clean clone
and post-check tree, zero hidden files, 541 tests in 63.230 seconds with two
expected skips, Task 108 focused 8/8, audit 770, board 64/860 with Task 109
next, and docs `221/53/0`. No claim is made here about native compilation or
evaluator/compiler equivalence.

## Boundaries

Python remains the temporary Stage 0 bootstrap only. The reference evaluator
remains separate from compiler/native compilation. This task verifies parser
syntax and AST construction; Task 55 owns the separate function semantic and
runtime policy. Native code generation and Arc self-hosting remain later
roadmap requirements.
