# Global Task 61 — complete Arc 0.1 grammar

Status: `verified`

## Exact authoritative definition

Arc.md defines Task 61 as:

> Write `spec/Arc.ebnf` for the complete Arc 0.1 grammar.

## Grammar decision and scope

`spec/Arc.ebnf` is the normative machine-readable grammar for the frozen Arc
0.1 language edition. It starts at `CompilationUnit` and covers every syntax
surface selected by the preceding 0.1 policy tasks:

- a single source file containing type-first functions and variable
  declarations;
- parameters, visibility, blocks, nested blocks, and required compound
  statement semicolons;
- `if`/`else if`/`else`, `switch`/`option`/`default`, counting and each-form
  `repeat`, `while`, `do while`, `break`, `continue`, and `return`;
- all selected expression precedence levels and associativity boundaries;
- calls, indexing, member access, explicit `-> Type` conversion, literals,
  arrays, assignments, and compound assignments;
- the complete Arc 0.1 primitive type and array spelling inventory;
- decimal/binary/octal/hexadecimal integers, decimal floating point,
  exponents, fixed-width suffixes, strings, raw strings, interpolation,
  characters, escapes, ASCII identifiers, whitespace, and comments.

Task 60's one-source policy is part of this grammar boundary. There are no
`import`, `export`, module, package, class, record, trait, interface, generic,
attribute, reference, lifetime, or async productions in Arc 0.1. Those are
later edition/roadmap features and cannot be inferred from this file.

## Precedence and selected-but-later implementation

The expression grammar is factored from lowest to highest precedence:

```text
assignment → logical-or → logical-and → bitwise-or → bitwise-xor
→ bitwise-and → equality → relational → shift → additive
→ multiplicative → unary → postfix → primary
```

Assignment and compound assignment recurse on the right. The repeated binary
levels are left-associative. Prefix operators nest from right to left, and
postfix operations chain from left to right. This agrees with
`spec/evaluation-order.md` and `compiler/stage0/arc0/operator_policy.py`.

Bitwise and shift operators are selected Arc 0.1 syntax under Task 43 even
though the current temporary Stage 0 parser/evaluator has not implemented
their typing, execution, or lowering. The grammar records the language
contract; it does not turn a policy-only operator into a claim that the
bootstrap compiler or reference evaluator already supports it.

## Lexical relationship

The grammar deliberately delegates source decoding and token formation to the
authoritative policies:

- Task 32 and `compiler/stage0/arc0/source.py` define UTF-8, BOM, and newline
  loading before parsing.
- Task 33 defines whitespace, ordinary comments, documentation comments, and
  formatter preservation.
- Task 35 defines ASCII, case-sensitive identifiers and reserved-word
  behavior.
- Task 36 defines normal/raw strings, escapes, interpolation, and Unicode
  scalar characters.
- Task 37 defines numeric bases, separators, exponents, suffixes, and invalid
  literal categories.
- Tasks 39–42 define the type, membership, binding, and annotation meaning of
  the grammar's type and declaration forms.

The EBNF therefore describes lexical forms without pretending that an EBNF
file alone validates Unicode scalar ranges, source spans, numeric overflow,
or semantic typing. Those checks remain owned by the loader, lexer, semantic
checker, and their policy records.

## Evidence matrix

| Requirement | Grammar evidence | Verification evidence |
| --- | --- | --- |
| Exact Task 61 definition and entry point | `CompilationUnit` in `spec/Arc.ebnf` | Exact-definition assertion in `tests/test_task_61_grammar.py` |
| Declarations and statements | Declaration, function, variable, block, control-flow, and return productions | Representative Stage 0 parse/check programs |
| Complete expression structure | Assignment through primary levels, all selected Task 43 operators, calls/index/member/conversion | Operator inventory and precedence assertions |
| Types and literals | TypeName/ArraySuffix plus integer, float, string, char, escape, and interpolation productions | Required-production and policy-alignment tests |
| Comments and identifiers | Trivia, documentation comments, ASCII identifier, digit, and suffix productions | Lexical-policy references and source-parser tests |
| Honest 0.1 scope | Explicit absence of module/advanced productions and Task 60 single-source boundary | Exclusion assertions; no native/self-hosting claim |

## Verification boundary

This grammar is an Arc-owned specification artifact. The tests exercise the
temporary Python Stage 0 parser and the separate reference evaluator only;
they do not interpret a successful parse as native compilation. Python remains
temporary, and the long-term path remains native code generation followed by an
Arc-written compiler and self-hosting.

## Verification record

Task 61 verification evidence: the focused grammar suite passed 4/4 in
0.003 seconds; the grammar/compiler/IR integration slice passed 26/26 in
0.312 seconds; the complete suite passed 307 tests with `OK` in 194.774
seconds; the standalone roadmap audit passed 4/4 in 91.447 seconds; and the
audit generator emitted 770 records. Documentation links passed with
`checked=138 local_links=53 errors=0`; the Stage 0 manifest reported
`native_output=false`; toolchain validation reported `lock_valid=true` with
native status `blocked`; the project board emitted 64 phases and 860 tasks;
and `git diff --check` passed. The independent clean-clone gate against
implementation revision `2a2591a` passed all 26 checks with
`clean_git_clone=true`, `all_checks_passed=true`, and
`clean_tree_after_checks=true`; its nested suite passed 307 tests with 2
expected skips in 23.185 seconds and audit generation emitted 770 records.
This record still does not claim native compilation, permanent Python,
evaluator/native equivalence, or Arc self-hosting.

## Reviewed correction to `RepeatEachStatement` — 2026-12-04

The Task 61 EBNF originally required a third identifier in the indexed
`repeat each` form. This contradicted the verified Task 54 syntax and the
preceding-policy alignment described in this Task 61 record. Decision 0061
records the correction: the binding is one identifier or the indexed
two-identifier pair, followed by `in`. The parser's accepted behavior is
unchanged.

`tests/test_task_61_grammar.py` now checks both accepted forms and the frozen
`ARC239` rejection for the extra-identifier spelling. The conformance examples
are `tests/compile-pass/repeat_each_binding.Arc` and
`tests/compile-fail/repeat_each_extra_identifier.Arc`, with the diagnostic
sidecar `tests/compile-fail/repeat_each_extra_identifier.json`. Task 73's
reviewed manifest now hashes the Task 54 policy and Decision 0061 as well as
the EBNF. The focused correction tests pass; the final complete-suite,
generated-audit, edition-freeze, repository, and commit gates were pending at
the time of this interim note and are recorded below.

## Final reviewed-correction verification — 2026-12-04

The Task 61 correction is verified against its exact Arc.md definition. The
focused Task 54/61/72/73 slice passed 26/26 tests in 0.262 seconds, and the
Task 114 loop-parser regression contract passed 10/10 tests in 0.024 seconds.
The complete repository suite passed 633 tests in 611.501 seconds (`OK`).
`scripts/check_edition_freeze.py` verified all 18 manifest files; Stage 0
reported `bootstrap_compiler` with `native_output=false`; toolchain validation
reported `lock_valid=true` and the native assembler/linker path remains
blocked on this Windows host. The Task 72 grammar-determinism report was
regenerated for the corrected grammar and retains 88 productions and 14
determinism cases. The complete suite includes the clean-copy and contributor
reproduction gates. No parser or evaluator implementation changed.

This verifies an Arc-owned grammar artifact and the existing temporary Python
Stage 0 parser boundary. It does not claim native compilation, permanent
Python, evaluator/native equivalence, or Arc self-hosting.

The audit generator completed successfully with 770 individual task records;
the project board contains 64 phases and 860 tasks. `tests.test_roadmap_audit`
passed 4/4 in 306.477 seconds, the combined Task 61/54/72/73/114/25 focused
slice passed 47/47, and documentation links passed `checked=242
local_links=53 errors=0`. `python -m compileall -q compiler`, Stage 0 manifest
validation, toolchain-lock validation, and `git diff --check` passed.

