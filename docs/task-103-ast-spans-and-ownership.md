# Global Task 103 — AST source spans and ownership

Status: verified

## Authoritative definition

Task 103 is defined in `Arc.md:8076`:

> Define AST source-span storage and parent/child ownership rules.

This record covers the source-span and rooted-tree contract for the AST
taxonomy established by Task 102. It does not promote Task 104 or any later
grammar work.

## Source-span contract

Every AST dataclass in `compiler/stage0/arc0/ast.py` declares a `span` field
of type `SourceSpan | None`. The parser supplies an immutable `SourceSpan` for
parsed nodes. A span identifies one `SourceFile` object and uses half-open
character offsets `[start, end)` together with the source-derived line,
column, byte-offset, and lexeme metadata.

`validate_ast` enforces the following rules for a parsed tree:

- every node is a declared dataclass with a non-null `SourceSpan`;
- each span has a valid range within its source text;
- a child and its parent use the same source (`SourceFile`) identity;
- a child span is contained by its parent span;
- every AST node identity is owned by at most one parent.

The `Program` span covers the first through last top-level declaration. An
empty program uses the parser's EOF span. This prevents a compilation-unit
span from silently ending after only the first declaration.

## Parent/child ownership contract

The AST is a rooted tree, not a graph with stored parent pointers. Dataclass
fields own their child nodes; lists, tuples, and dictionary values are
traversed as containers. `ast_children` exposes only immediate owned AST
children and deliberately excludes `span` metadata and documentation text.
`validate_ast` checks the ownership contract without mutating the AST or
adding parent pointers.

The ownership boundary is intentionally structural: a shared child object,
a child from another source, a missing child span, or an out-of-range child
span is an error. This makes source diagnostics and future compiler passes
able to rely on one source identity and one parent path for every node.

`ast_to_data` continues to omit source spans so the existing deterministic AST
serialization remains stable. Task 103 establishes storage and ownership; it
does not change the serialization format.

## Evidence and verification contract

Implementation evidence:

- `compiler/stage0/arc0/ast.py` defines `AST_NODE_TYPES`, `ast_children`, and
  `validate_ast` while retaining immutable dataclass nodes.
- `compiler/stage0/arc0/parser.py` assigns the compilation-unit span from the
  first through last declaration.
- `tests/test_task_103_ast_spans_and_ownership.py` checks the exact task
  definition, every AST node's span field, immediate ownership traversal,
  full-tree validation, same-source identity, containment, duplicate ownership,
  and missing-span rejection.
- `docs/task-103-ast-spans-and-ownership.json` is the machine-readable policy
  manifest, and `decisions/0045-task-103-ast-spans-and-ownership.md` records
  the architectural decision.

The test-first red evidence is retained: the initial focused run failed at
import time because `validate_ast` did not yet exist; after the implementation
was added, the second focused run executed five tests and failed only because
this record was absent. The green focused contract now passes 7/7. The
repository roadmap audit passes 3/3, the contributor-reproduction contract
passes 4/4, and the complete local discovery suite passes 498 tests in
582.167 seconds with `OK`. The generated audit emits 770 records and keeps
Task 103 is promoted to `verified` after the public gate below; documentation links pass
`checked=211 local_links=53 errors=0`; the Stage 0 check reports
`status=bootstrap_compiler` and `native_output=false`; toolchain validation
reports `lock_valid=true` with native status `blocked`; compileall passes;
the project board regenerates 64 phases and 860 tasks; and `git diff --check`
passes with only the repository's normal LF/CRLF warnings.

The implementation/evidence commit `3c9f7584df83a627b6a6ba40488d371a8e698593`
is pushed to `https://github.com/Dev-Akie/Arc.git`. The independent public
remote-clone gate at that exact revision reports `all_checks_passed=true`,
`clean_git_clone=true`, `clean_tree_after_checks=true`, and no hidden local
files. Its remote complete suite passes 498 tests in 69.960 seconds with two
expected skips; the Task 103 focused contract passes 7/7; the generated audit
emits 770 records; and documentation links pass
`checked=211 local_links=53 errors=0`.

## Boundaries and limitations

- Python remains only the temporary Stage 0 bootstrap; this record does not
  make Python Arc's permanent compiler implementation.
- The reference evaluator remains separate from compiler/native compilation;
  AST ownership validation is not evaluator/compiler equivalence.
- This task does not claim native output, later grammar completeness, an
  Arc-written compiler, or self-hosting.
- Task 104 owns primary-expression parsing and remains a later task.

## Current status

The implementation, local gates, pushed commit, and independent public-clone
gate satisfy the Task 103 verification contract. Task 103 is verified. This
does not claim native output, permanent Python, evaluator/compiler
equivalence, Task 104, or Arc self-hosting.
