# Global Task 69 — precedence and associativity test matrix

Status: implemented_not_verified

## Exact authoritative definition

Arc.md defines Global Task 69 at `Arc.md:8015` as:

> Create test cases for every operator-precedence pair and every associativity rule.

This record preserves that definition exactly. It does not replace the
authoritative precedence table in `spec/evaluation-order.md` or the source
inventory in `compiler/stage0/arc0/operator_policy.py`.

## Coverage delivered

`docs/task-069-precedence-associativity.json` is the machine-readable coverage
manifest. It enumerates:

- all 26 selected binary operator spellings from the Arc 0.1 policy;
- all four prefix forms (`!`, `~`, unary `+`, and unary `-`);
- all four postfix forms (call, indexing, member access, and conversion);
- all 561 unordered precedence pairs across those 34 forms, including the 325
  binary-spelling pairs and same-precedence pairs; and
- all 34 associativity rules, with the binary, prefix, and postfix families
  recorded separately.

The manifest distinguishes normative policy rows from the current temporary Python Stage 0
parser subset. It retains selected bitwise/shift rows and prefix `~`
as policy cases without pretending that those forms are already executable in
Stage 0.

## Test cases

`tests/test_task_69_precedence_associativity.py` verifies the manifest against
the authoritative policy at test time, then exercises the executable parser
surface:

- 105 combinations of supported non-assignment binary operators are parsed and
  checked for the expected higher-precedence child or left-associative tree;
- 15 combinations of assignment operators are parsed and checked for
  right-associative nesting;
- 9 supported prefix chains verify right-to-left prefix nesting; and
- 4 postfix chains verify left-to-right call, index, member, and conversion
  chaining.

The parser checks inspect the AST before semantic type checking so a policy
pair is not silently omitted merely because the current Stage 0 type checker
does not execute every selected 0.1 operator. Existing Task 44 and Task 64
behavior tests continue to cover reference-evaluator results, expression
sequencing, short-circuiting, and typed-IR equivalence for the supported
runtime subset.

## Test-first record

The dedicated test was added before the manifest and this record. The initial
focused run was intentionally red: the record and manifest were absent. A
second focused run found a manifest-ordering mismatch caused by locale sorting;
the manifest was regenerated with the same code-point ordering used by the
Python test. The remaining verification run is the gate for promotion to
`verified`.

## Verification boundary

This task verifies source-level grouping and the complete policy matrix. It is
not native compilation. Python remains only the temporary Stage 0 bootstrap;
the reference evaluator remains separate from compiler/native compilation;
and this task does not claim evaluator/native equivalence, permanent Python,
native output, or an Arc-written/self-hosted compiler.

The selected bitwise/shift forms and prefix `~` remain policy-only because
their later Stage 0 execution work is not silently pulled into this task.
The excluded `**` operator has no manifest row and remains rejected because
Arc 0.1 defines no exact power precedence or associativity for it.

## Honest limits

The matrix proves that the selected precedence/associativity inventory is
complete and that the current parser groups every supported pair and rule
covered by the executable cases. It does not complete the later operator
implementation work, native compilation, or self-hosting milestones.

No Task 70 work is included in this record.
