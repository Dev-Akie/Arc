# Global Task 102 — AST node types

Status: verified

## Authoritative definition

Task 102 is defined in `Arc.md:8075`:

> Define AST node types for compilation units, declarations, functions, types, blocks, statements, and expressions.

This record covers the node taxonomy and its observable parser boundary. It does
not promote Task 103, whose separate definition is to establish source-span
storage and parent/child ownership rules.

## Existing implementation

The Stage 0 bootstrap implementation in
`compiler/stage0/arc0/ast.py` defines immutable dataclass nodes for the
compiler's current Arc 0.1 subset. `compiler/stage0/arc0/parser.py` constructs
those nodes from the lexer token stream, and `ast_to_data` exposes stable node
kind tags for diagnostics and test inspection.

The node families required by Task 102 are:

| Family | Nodes | Evidence |
| --- | --- | --- |
| Compilation units | `Program` | `Program.declarations` is the parser root. |
| Declarations | `VarDecl`, `FunctionDecl` | Top-level parser declarations use these nodes. |
| Functions | `FunctionDecl`, `Parameter` | Function return type, parameters, and body are explicit fields. |
| Types | `TypeRef` | Type names and array-type spelling are represented separately. |
| Blocks | `Block` | Function and control-flow bodies contain statement lists. |
| Statements | `VarDecl`, `Block`, `ExprStmt`, `ReturnStmt`, `IfStmt`, `SwitchStmt`, `RepeatRangeStmt`, `RepeatEachStmt`, `WhileStmt`, `DoWhileStmt`, `BreakStmt`, `ContinueStmt` | `Parser.parse_statement` and its control-flow helpers construct the current statement forms. |
| Expressions | `Literal`, `Name`, `ArrayLiteral`, `Unary`, `Binary`, `Assign`, `Call`, `Index`, `Member`, `Conversion` | `Parser.parse_expression` through `parse_primary`/`parse_postfix` constructs the current expression forms. |

`SwitchOption` is a supporting clause node owned by `SwitchStmt`; it is included
in the manifest because switch options are not represented as anonymous
dictionaries or discarded parser state.

## Verification contract

`tests/test_task_102_ast_node_types.py` verifies the public boundary in four
ways:

1. The exact authoritative definition and Task 102 evidence files are present.
2. Every manifest node is an actual dataclass exported by `ast.py`, with a
   concrete field layout; the root, function, block, and type relationships are
   checked directly.
3. A representative valid Arc program is lexed and parsed, and its AST reaches
   every required node family, including both repeat forms and all current
   control-flow and expression forms.
4. `ast_to_data` preserves the `Program` → `FunctionDecl` → `Block` → statement
   node-kind boundary used by compiler-facing tests.

The JSON manifest is the machine-readable inventory used by the audit. The
decision record is `decisions/0044-task-102-ast-node-types.md`.

## Boundaries and limitations

- The parser remains the temporary Python Stage 0 bootstrap. This record does
  not make Python the permanent Arc compiler implementation.
- The reference evaluator remains a separate execution component; AST node
  definitions are not native compilation or evaluator/compiler equivalence.
- Task 103 owns the formal source-span storage and parent/child ownership rules.
  This task observes the existing `span` fields only enough to keep the AST
  serialization boundary from traversing source metadata.
- Later grammar productions, semantic typing, native code generation, the Arc
  compiler implementation, and self-hosting remain separate roadmap work.

## Evidence status

The focused contract was added before promotion. The red run failed 1/4 only
because this record was absent; the three source-boundary checks already
passed. The green focused run passes 4/4. The complete local suite passes 491
tests in 59.617 seconds with two expected skips. The generated audit writes
770 individual records and records Task 102 separately at `Arc.md:8075`.
Documentation links pass `checked=209 local_links=53 errors=0`; the Stage 0
build check reports `native_output=false`; toolchain validation is valid with
native status honestly `blocked`; compileall passes; and `git diff --check`
passes with only the repository's normal LF/CRLF warnings.

The implementation/evidence commit `8a136c2cd8ae8eed952706424d4f789f501fd7c6`
and verified-state commit `c05c887bf79133c8922b625fd7274e7d000fd69c` were
pushed to `https://github.com/Dev-Akie/Arc.git`. The independent public
clean-clone gate at the verified-state revision reports
`all_checks_passed=true`, `check_count=142`,
`clean_git_clone=true`, `clean_tree_after_checks=true`, and no hidden local
files. Its remote complete suite passes 491 tests in 60.884 seconds with two
expected skips; the Task 102 focused contract passes 4/4; the generated audit
emits 770 records; and documentation links pass
`checked=209 local_links=53 errors=0`.

Task 102 is verified. The verified-state commit is recorded by Git alongside
this status promotion. This verification covers the current AST taxonomy and
parser construction boundary only; it does not promote Task 103 or claim
native output, permanent Python, evaluator/compiler equivalence, or Arc
self-hosting.
