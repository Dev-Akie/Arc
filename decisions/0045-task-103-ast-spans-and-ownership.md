# ADR 0045: Task 103 AST spans and ownership

Status: verified

## Context

Global Task 103 requires explicit AST source-span storage and parent/child
ownership rules. Task 102 established the AST node taxonomy, but the existing
dataclasses did not have a formal validation contract for source identity,
span containment, complete compilation-unit coverage, or duplicate child
ownership.

## Decision

Keep source metadata on every immutable AST dataclass as a `span` field whose
parsed value is an immutable `SourceSpan`. Represent ownership structurally
through dataclass child fields and container values, without storing parent
pointers. Add `ast_children` for immediate owned-node traversal and
`validate_ast` for a separate structural validation pass.

Validation requires valid in-source ranges, one `SourceFile` identity through
each parent/child path, child-span containment, and exactly one parent for
each child object. The parser's `Program` span covers the first through last
top-level declaration, while an empty program uses EOF. Keep `ast_to_data`
span-free so existing deterministic AST output remains compatible.

## Consequences

- Diagnostics and future compiler passes can rely on a complete source span
  for every parsed node.
- Source identity and containment errors fail explicitly instead of producing
  synthetic or misleading metadata.
- The AST stays acyclic and easy to serialize because parent pointers are not
  stored.
- Shared-node graphs are rejected as invalid parsed ASTs; compiler passes can
  build separate derived graphs explicitly when needed.
- Task 104 and later grammar work remain separate, as do native compilation,
  permanent Arc compiler implementation, and self-hosting.

## Verification

The focused contract is `tests/test_task_103_ast_spans_and_ownership.py`.
The first red run exposed the absent `validate_ast` implementation; the next
run after the source changes executed five tests and failed only because the
Task 103 evidence record was not yet present. The green focused contract
passes 7/7. The roadmap audit passes 3/3, contributor-reproduction passes
4/4, and the complete local suite passes 498 tests in 582.167 seconds with
`OK`; documentation links, Stage 0, toolchain, compileall, project-board, and
diff checks also pass. The implementation/evidence commit
`3c9f7584df83a627b6a6ba40488d371a8e698593` is pushed to the authorized public
remote. Its independent remote-clone gate reports `all_checks_passed=true`, a
clean clone and post-check tree, no hidden local files, 498 remote tests in
69.960 seconds with two expected skips, Task 103 focused 7/7, generated audit
770 records, and documentation `checked=211 local_links=53 errors=0`. The
decision is verified for the current Stage 0 AST boundary only.
