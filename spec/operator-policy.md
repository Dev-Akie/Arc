# Arc 0.1 operator policy

> **Authoritative definition:** “Freeze arithmetic, comparison, equality,
> logical, bitwise, shift, assignment, and compound-assignment operators
> supported in 0.1.” (`Arc.md:7983`, Global Task 43)

Verbatim Task 43 sentence: **Freeze arithmetic, comparison, equality, logical, bitwise, shift, assignment, and compound-assignment operators supported in 0.1.**

## Scope and status

This document freezes the operator vocabulary selected for Arc 0.1. It does
not claim that every selected operator is executable by the temporary Stage 0
bootstrap. The source-level inventory is centralized in
`compiler/stage0/arc0/operator_policy.py`; parser AST coverage and the smaller
Stage 0 type-checker, reference-evaluator, and lowering subset are recorded
separately.

The selected language contract, parser AST coverage, and executable Stage 0
support are separate facts. Task 105 adds AST parsing for all Arc 0.1 unary
forms, and Task 106 adds AST parsing for all Arc 0.1 binary forms. Prefix `~`
and binary bitwise/shift operators remain unsupported by the temporary
compiler's type checker, evaluator, and lowering:

| Category | Arc 0.1 selected forms | Stage 0 status |
| --- | --- | --- |
| Arithmetic | binary `+`, `-`, `*`, `/`, `%`; unary `+`, `-` | Implemented and tested |
| Comparison | `<`, `<=`, `>`, `>=` | Implemented and tested for numeric/string ordering |
| Equality | `==`, `!=` | Implemented and tested for matching values |
| Logical | `&&`, `||`; readable aliases `and`, `or`; unary `!` | Implemented; `&&`/`||` short-circuit in the evaluator |
| Bitwise | `&`, `|`, `^`; unary `~` | Tasks 105/106 parse syntax into AST nodes; Stage 0 type checking, execution, and lowering remain unsupported |
| Shift | `<<`, `>>` | Task 106 parses syntax into AST nodes; Stage 0 type checking, execution, and lowering remain unsupported |
| Assignment | `=` | Implemented and tested for mutable lvalues |
| Compound assignment | `+=`, `-=`, `*=`, `/=`, `%=` | Implemented and tested; `string += string` is the existing concatenation case |

The bitwise and shift entries are selected language features, not deferred
from Arc 0.1. The Stage 0 parser records unary `~` and binary `&`, `|`, `^`,
`<<`, and `>>` as AST syntax, but the type checker rejects these forms with
ARC336 and the reference evaluator and lowering do not execute them. A source
program using these features must not be described as executable today.

## Deliberate exclusions from this freeze

- `**` is not selected for Arc 0.1. Its precedence and associativity are not
  frozen by Task 43, so it remains outside the current contract.
- `not` is a reserved spelling but is not selected as a 0.1 unary alias;
  `!` is the canonical unary logical-not operator.
- `??`, `?.`, `? :`, `..`, `..=`, `|>`, references, and pointer operators are
  later-edition or later-scope syntax, not part of this 0.1 freeze.
- `++` and `--` are not operators; increment/decrement is written as `+= 1`
  and `-= 1` when the binding is mutable.
- Bitwise compound assignments are not selected because the authoritative
  Arc operator inventory names only the five arithmetic compound forms above.

## Type and semantic boundary

- Arithmetic operators require matching numeric operands. `+` additionally
  concatenates two `string` values. Implicit numeric widening is not introduced
  by an operator.
- Ordering comparisons require matching numeric operands or matching strings.
- Equality requires matching operand types under the aliases and array rules
  frozen by `spec/type-annotation-policy.md`.
- Logical operators require `bool` operands. `&&` and `||` evaluate their left
  operand first and skip the right operand when the result is already known;
  the complete evaluation-order record is maintained separately by Task 45.
- Bitwise and shift operators are integer-only forms. Their width, overflow,
  and shift-count behavior must remain consistent with the later integer
  semantics tasks; this policy does not prematurely claim those runtime rules.
- Assignment requires a mutable lvalue and a value with the same type. The
  compound forms apply the corresponding selected arithmetic operator and
  then store the result.

## Evidence boundary

`tests/test_task_43_operator_policy.py` checks the exact definition, every
operator category, the centralized source inventory, current public
reference-path behavior, and negative Stage 0 behavior for selected bitwise
and shift forms. `tests/test_task_105_unary_expressions.py` checks the Arc 0.1
prefix operators; `tests/test_task_106_binary_expressions.py` checks the full
binary table while selected bitwise/shift syntax remains non-executable. This
is not native compilation or evaluator/native
equivalence, does not make Python permanent, and does not establish Arc
self-hosting.

