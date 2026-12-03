# Global Task 109 — variable and constant declarations

**Authoritative definition:** “Implement variable and constant declarations.” (`Arc.md:8082`)

Status: verified

## Scope and authoritative syntax

Task 109 verifies parsing and AST construction for the variable declarations
defined by the normative `spec/Arc.ebnf` grammar:

```ebnf
VariableDeclaration = InferredVariableDeclaration
                    | TypeFirstVariableDeclaration ;
InferredVariableDeclaration
                    = ( "var" | "const" ) Identifier [ ":" Type ]
                      "=" Expression ";" ;
TypeFirstVariableDeclaration
                    = Type Identifier "=" Expression ";" ;
```

The grammar permits `var` and `const`, optional type annotations on those
forms, and initialized type-first mutable declarations. Every form requires
one initializer and a semicolon. Global declarations and local declaration
statements use this syntax.

Task 41's frozen binding policy remains authoritative for binding semantics:
mutability, type inference/compatibility, initialization timing, shadowing,
same-scope duplicates, and reassignment. Task 109 does not move these checks
into the parser or change `spec/binding-policy.md` or the type system.

## Existing implementation verified

`compiler/stage0/arc0/parser.py` parses keyword-led declarations through
`Parser.parse_variable_declaration`; top-level type-first declarations are
handled in `parse_declaration`, and local type-first declarations in
`parse_statement`. The existing `VarDecl` AST in
`compiler/stage0/arc0/ast.py` preserves the name, optional `TypeRef`,
initializer, `is_const` flag, and source span. These implementations satisfy
the grammar, so no compiler source edit was needed.

Parser diagnostics remain specific to syntax: `ARC209` for a missing
keyword-led name, `ARC210` for a missing initializer marker, `ARC211` for a
missing keyword-led semicolon, `ARC204`/`ARC205` for corresponding top-level
type-first errors, `ARC213`/`ARC214`/`ARC215` for local type-first errors, and
`ARC252` for a malformed type annotation.

## Verification contract

`tests/test_task_109_variable_declarations.py` covers the exact task and EBNF
productions; all four keyword-led forms; global and local type-first forms;
mutable/constant AST flags and optional annotations; full-expression and
array initializers; source spans, ownership, and serialization; and negative
cases for names, types, initializers, and terminators.

## Verification evidence before the public clone gate

- Focused Task 109 contract: 7/7 passed.
- Task 41 binding-policy + Task 108 call-parser + Task 109 declaration
  regressions: 19/19 passed.
- Roadmap-audit tests: 4/4 passed; the generated individual audit contains
  all 770 tasks and records Task 109 as `verified`.
- Complete guarded local suite: 548 tests in 64.798 seconds, `OK`
  (`skipped=2`). `ARC_CONTRIBUTOR_GATE=1` and
  `ARC_REPRODUCIBLE_CHECK=1` prevent recursively running the two independent
  clean-clone gates inside the full suite; those gates remain separately
  required before verification.
- After recording the promoted-state public clone result, the Task 109 focused
  contract passed 7/7 again and the guarded full suite passed 548 tests in
  61.872 seconds (`OK`, two nested gates skipped).
- Project board generation: 64 phases and 860 task cards; Task 109 is
  `verified` and Task 110 remains `implemented_not_verified`.
- Documentation links: `checked=223 local_links=53 errors=0`.
- Edition-freeze check: 16 frozen files; no unreviewed syntax/spec changes.
- Stage 0 build manifest check and Python byte-compilation passed; the
  manifest remains `bootstrap_compiler` with `native_output=false`.
- Toolchain lock validation: `lock_valid=true`; native x86-64 Linux/ELF stays
  blocked on this Windows host.
- `git diff --check` passed.

No compiler implementation or normative syntax/type-system file was changed.
Implementation/evidence commit
`f671311997c774d7576eae3edd183a135ccbba50` and synchronized evidence commit
`1aaf93b35ee76c03f273625f6c9dce18ed32d8cc` are pushed to `origin/main`. Both
independent public-clone gates passed 150/150 checks with clean clone and
post-check trees, zero hidden files, Task 109 focused 7/7, full suite 548
tests with two expected skips, audit 770, and docs `223/53/0`. Task 109 is
`verified` for its parser syntax and `VarDecl` AST requirements. The public
remote clone of promotion commit `d20b723b15e159e357a3634be1bfe9e07ef50c5e`
passed with `clean_git_clone=true`, `all_checks_passed=true`,
`clean_tree_after_checks=true`, and `hidden_local_files=[]`. The clone gate
independently observed Task 109 `verified` and Task 110
`implemented_not_verified` on `main`. GitHub reported direct-push bypasses
for PR-only and required `stage0` rules; this is not represented as hosted CI
success. This does not claim native compilation or evaluator/compiler
equivalence.

## Sequence status

Task 56 remains the earliest globally incomplete task, status `deferred`,
under its exact `Arc.md:7999` instruction to defer overloading when
deterministic resolution is not specified. Tasks 57–109 are verified, so Task
110 is the earliest active, prerequisite-satisfied global task. This follows
Task 56's explicit deferral clause and does not reclassify Task 56 as
verified. Task 110 remains `implemented_not_verified`; no Task 110 requirements
were changed or verified during this Task 109 cycle.

## Boundaries

Python remains the temporary Stage 0 bootstrap only. The reference evaluator
remains separate from compiler/native compilation. This task verifies syntax
and AST construction, not binding semantics, runtime behavior, native output,
or Arc self-hosting.
