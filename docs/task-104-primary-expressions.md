# Global Task 104 — Primary expressions

Status: verified

## Authoritative definition

Task 104 is defined in `Arc.md:8077`:

> Implement primary expressions: literals, names, and parenthesized expressions.

The expression inventory is cross-checked against `spec/Arc.ebnf`'s
`PrimaryExpression` production. The current Arc 0.1 primary forms include
integer, floating-point, string, character, and boolean literals; identifiers
represented as `Name`; parenthesized full expressions; and array literals.
This record verifies only that primary-expression boundary. Unary and binary
operators, calls, indexing, assignments, and later semantic behavior remain
their own roadmap tasks.

## Implementation

`compiler/stage0/arc0/parser.py` dispatches primary token forms in
`Parser.parse_primary`:

- integer and floating-point tokens become `Literal` nodes with their decoded
  values and existing numeric spelling metadata;
- string and character tokens become `Literal` nodes with decoded values;
- `true` and `false` become boolean `Literal` nodes;
- identifiers become `Name` nodes;
- `(` recursively parses a complete expression and requires a closing `)`;
- `[` retains the array-literal primary form specified by `spec/Arc.ebnf`.

Parentheses affect expression grouping and now extend the returned expression
node's `SourceSpan` to cover both delimiters. The parser uses the existing
expression node type, so grouping does not introduce a synthetic AST node or
alter `ast_to_data`'s stable shape. Nested group spans remain valid under the
Task 103 source identity and parent/child containment contract.

## Source span behavior

Every grouped expression retains its original node type and receives a
`SourceSpan` covering the complete parenthesized spelling, including nested
opening and closing delimiters. The span uses the same source identity as the
contained expression children.

Empty `()` is rejected with `ARC260`; a missing closing delimiter is rejected
with `ARC258`. These checks cover this primary-expression boundary and do not
replace Task 119's complete malformed-parser corpus.

## Verification contract

`tests/test_task_104_primary_expressions.py` verifies:

1. The exact authoritative definition and evidence artifacts.
2. Decimal and hexadecimal integer literals, a floating-point literal,
   strings, characters, both boolean values, and identifier `Name` nodes.
3. The array-literal primary form required by the EBNF, with element ownership
   and full bracket span.
4. Parenthesized grouping shape, including nested parentheses, with spans
   covering the opening and closing delimiters and a structurally valid AST.
5. Stable parser errors for empty and unclosed parenthesized expressions.

The test-first red run ran six tests and failed three checks: the Task 104
record was absent, and grouped-expression spans did not include their
parentheses (both for a binary node and nested name groups). The parser change
addresses the span failures; the evidence record and manifest complete the
focused contract. Green Task 104 focused tests pass 7/7, and the Task 103
ownership/span regression contract also passes 7/7. The complete local
discovery suite passes 505 tests in 1071.032 seconds with `OK`. Generated
audit writes all 770 task records; the project board generates 64 phases and
860 tasks; documentation links pass `checked=213 local_links=53 errors=0`;
Stage 0 reports Python 3.13.17 `bootstrap_compiler` with
`native_output=false`; toolchain validation reports `lock_valid=true` with
native status `blocked`; compileall and `git diff --check` pass.

Implementation and evidence commit
`b75e3baf505cbf46e70472a4c9780fbb27607ad6` is pushed to the authorized public
remote. The independent gate cloned that exact revision from GitHub and
reports `all_checks_passed=true`, `check_count=144`,
`clone_mode=remote_git_clone`, `clean_git_clone=true`,
`clean_tree_after_checks=true`, and `hidden_local_files=[]`. The remote suite
passes 505 tests in 71.411 seconds with two expected skips; the Task 104
primary-expression contract passes 7/7, the Task 103 span/ownership contract
passes 7/7, generated audit emits 770 task records, documentation links pass
`checked=213 local_links=53 errors=0`, Stage 0 remains
`bootstrap_compiler`/`native_output=false`, and the toolchain lock remains
valid with native output `blocked`. The gate also checks all examples and
fixtures.

## Boundaries

- Python remains only the temporary Stage 0 bootstrap.
- The reference evaluator remains separate from compiler/native compilation.
- This task does not claim native output, complete grammar coverage, permanent
  Python compiler implementation, evaluator/compiler equivalence, or Arc
  self-hosting.

## Current status

The implementation is committed and pushed, and the independent public clone
verified it with all 144 checks passing. Task 104 is `verified`. Task 105 is
the next global task and has not started.
