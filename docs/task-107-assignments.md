# Global Task 107 — assignments and compound assignments

**Authoritative definition:** “Implement assignments and compound assignments.” (`Arc.md:8080`)

Status: verified

## Scope

Task 107 is in the parser/AST milestone. It verifies the frozen Arc 0.1 assignment syntax and its AST representation. It does not move semantic rules from Task 49 into the parser, expand the language's operator inventory, change the frozen specifications, or claim native compilation.

The authoritative grammar in `spec/Arc.ebnf` defines `AssignmentExpression` as a logical-or expression optionally followed by an assignment operator and another `AssignmentExpression`. The selected operators are `=`, `+=`, `-=`, `*=`, `/=`, and `%=`. This makes assignment right-associative and lower precedence than binary expressions. The Task 44 precedence policy and Task 49 assignment/lvalue policy remain authoritative.

## Existing source implementation under verification

- `compiler/stage0/arc0/parser.py::Parser.parse_assignment` parses the binary-expression target first, recognizes the complete Stage 0 assignment operator set, recursively parses the right-hand side, and produces an `Assign` node.
- The parser accepts syntactic name, index, and member targets and reports `ARC254` when the left expression is not an assignment target.
- `compiler/stage0/arc0/ast.py::Assign` preserves target, operator, value, and source span. Existing AST serialization and ownership validation cover the node.
- `compiler/stage0/arc0/operator_policy.py` keeps ordinary and compound assignment sets separate and lists exactly the six Arc 0.1 forms.
- Task 49 remains the semantic authority: immutable targets and unsupported member assignments are rejected during semantic checking; valid assignment execution belongs to the temporary Stage 0/reference path, not native compilation.

## Verification contract

`tests/test_task_107_assignments.py` exercises the parser-to-AST seam with public source text. It checks the six selected operators and their frozen precedence/associativity, all 36 ordered operator pairs for right association, binary precedence inside the right-hand side, name/index/member targets, invalid non-lvalue rejection, expression-statement parsing, AST serialization, and source-span ownership. It also confirms that the Task 49 semantic checker still rejects unsupported member mutation with `ARC346`.

The member-target parser case proves only syntax/AST construction. Task 49's semantic checks still reject unsupported member mutation (`ARC346`). No task here claims that all accepted AST forms execute in Stage 0.

## Results

- Focused Task 107 contract: 10 tests pass.
- Task 107 plus Task 49, Task 69, Task 106, and the Task 30 gate-contract regressions: 30/30 pass. Task 73 edition-freeze plus Task 107 focused tests: 15/15 pass.
- Complete local suite: 533 tests pass in 536.019 seconds, `OK`.
- Generated audit: 770 individual task records. The independent public clone of evidence commit `2438086d571e3c007d85179c98c1c8c2a6de4429` passed 147/147 checks with a clean clone/post-check tree, zero hidden files, 533 tests in 62.949 seconds with two expected skips, Task 107 focused 10/10, and docs links `219/53/0`.
- The project board contains 64 phases/860 tasks; after Task 107 promotion, Task 108 is the next global task.
- Documentation links: `checked=219 local_links=53 errors=0`. The Stage 0 manifest reports Python 3.13.17 and `native_output=false`; toolchain lock validation passes with the native x86-64/Linux ELF path still blocked. Compileall and `git diff --check` pass.
- The Task 30 local clean-clone contributor gate passed as part of the full suite. The independent gate above verifies the committed Task 107 implementation and its synchronized evidence.
- No compiler source change was needed: the parser/AST implementation already exists in the preserved source history and is now covered by this task-specific contract.

## Boundaries

Python remains the temporary Stage 0 bootstrap only. The reference evaluator remains separate from compiler/native compilation. This parser task does not establish evaluator/compiler equivalence, native output, or Arc self-hosting.
