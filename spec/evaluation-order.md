# Arc 0.1 evaluation order and precedence contract

> **Authoritative definition:** “Write `spec/evaluation-order.md` with
> operator precedence and expression sequencing.” (`Arc.md:8010`, Global Task
> 64)

Verbatim Task 64 sentence: **Write `spec/evaluation-order.md` with operator precedence and expression sequencing.**

## Task 64 decision

This file is the normative Arc 0.1 expression-order contract. The complete
precedence and associativity table appears below in the Task 44 section and is
part of this same specification; the expression-sequencing rules in this
section apply after parsing has grouped an expression. The source-level policy
is centralized in `compiler/stage0/arc0/operator_policy.py`, while the parser,
separate reference evaluator, and typed Stage 0 IR lowering consume the
implemented subset of that policy.

Arc 0.1 uses left-to-right evaluation wherever this contract says “source
order.” A language implementation must not reorder observable side effects,
argument evaluation, or collection/index expressions merely because an
expression's precedence or associativity permits a different tree grouping.
Precedence answers **which operands belong to which operator**; sequencing
answers **when each already-grouped operand is evaluated**. They are related,
but they are not interchangeable rules.

## Precedence contract

The table below is the single precedence table for the selected Arc 0.1
operators and postfix forms. Higher levels bind more tightly. Binary operators
at one level associate left-to-right, except assignment and compound
assignment, which associate right-to-left. Prefix operators nest right-to-left
and postfix operations chain left-to-right. The parser's implemented binary
levels are checked against this policy; selected bitwise and shift rows remain
language-specification rows until their later execution work is complete.

`**` is excluded from Arc 0.1 because no exact precedence and associativity
are defined for it. A parser, evaluator, or compiler must reject it rather
than infer a power-operator rule from another language.

## Expression sequencing contract

### General rule

For a non-short-circuit expression, evaluate child expressions in the order
listed by the syntax below, then apply the enclosing operator. An expression
is complete only after its child evaluations and its own operation have
completed. A later expression in a statement or initializer begins only after
the preceding expression has completed.

1. **Unary expressions:** evaluate the operand, then apply `!`, unary `+`,
   unary `-`, or `~`. Prefix nesting therefore evaluates the inner operand
   before the outer operation.
2. **Binary arithmetic, comparison, equality, and bitwise/shift expressions:**
   evaluate the left operand fully, then the right operand fully, then apply
   the operator. Left associativity changes the tree, not this child order.
3. **Logical short-circuit expressions:** evaluate the left operand first.
   For `&&`/`and`, evaluate the right operand only when the left value is
   truthy; for `||`/`or`, evaluate it only when the left value is falsey. The
   skipped operand has no side effect and cannot raise a runtime failure. The
   complete `!` and short-circuit policy is also recorded by Global Task 46;
   this section establishes its position in the broader expression sequence.
4. **Array literals:** evaluate element expressions from first to last, then
   construct the array in that same order.
5. **Calls:** resolve the statically named callee, evaluate arguments from
   first to last, and invoke the callee only after every argument has
   completed. A nested call completes its own argument sequence before it
   returns to the surrounding expression. Calls are not evaluated in an
   arbitrary order just because their results are independent.
6. **Indexing:** evaluate the collection expression first, then the index
   expression, then perform bounds checking and the load/store. For an
   assignment, an implementation evaluates the lvalue target once, evaluates
   the right-hand side, and performs the compound operation/store; an
   effectful target must not be silently evaluated twice.
7. **Member access:** evaluate the object expression first, then read the
   member. The Stage 0 subset has the side-effect-free `.length` member for
   arrays and strings and no user-defined property getters.
8. **Explicit conversion:** evaluate the source expression first, then apply
   the `expression -> Type` conversion. Conversion does not move evaluation
   ahead of the source expression.

### Declaration initializers and statement boundaries

For a declaration such as `int result = expression;`, the initializer is
evaluated exactly once before the initialized binding can be observed by a
following statement. A binding cannot read its own uninitialized initializer;
the definite-initialization diagnostics in the Task 49 policy remain in force.
For a sequence of declarations or expression statements, source order is
execution order:

```text
statement 1: evaluate all of its expressions and effects
       |
       v
statement 2: evaluate its initializer/condition/call
       |
       v
statement 3: continue only after statement 2 completes
```

Control-flow statements evaluate a condition only when control reaches that
condition. `if` tests branches in source order and evaluates only the selected
body; `switch` tests options in source order and evaluates only the selected
body/default; `while`, `do while`, and `repeat` preserve their policy-defined
condition/body timing. A branch or loop body does not cause a later sibling
expression to run early. The detailed statement rules remain in the Task
52–55 records, while this document fixes the ordering of their expressions.

### Observable worked example

```arc
public int mark(int value) {
    print(value);
    return value;
};

public int combine(int left, int right) {
    print(30);
    return left + right;
};

public int main() {
    int arithmetic = 2 + 3 * 4;
    int operands = mark(1) + mark(2);
    int arguments = combine(mark(3), mark(4));
    int[] values = [mark(5), mark(6)];
    int indexed = values[mark(0)];
    bool short_and = false && (1 / 0 == 0);
    bool short_or = true || (1 / 0 == 0);
    return arithmetic + operands + arguments + indexed;
};
```

The grouping is `2 + (3 * 4)`, so `arithmetic` is 14. The required visible
output is `1`, `2`, `3`, `4`, `30`, `5`, `6`, `0`, one value per line: the two
operands, the two arguments before `combine`, the array elements, and the
index. The division-by-zero expressions are skipped by short-circuiting. The
exit value is 29. This example demonstrates that precedence and sequencing
are both observable: changing either rule changes the result or the output.

## Implementation and evidence boundary

`compiler/stage0/arc0/operator_policy.py` is the source-level precedence and
associativity inventory; `parser.py` derives its implemented binary levels
from it. `evaluator.py` evaluates the supported operands, arguments, array
elements, indexing, members, conversions, declarations, and short-circuit
conditions in the order specified here. `lowering.py` emits equivalent typed
IR operands in source order and materializes lazy logical values with CFG
blocks. The Task 64 test runs the worked program through the separate
reference evaluator and through the test-only IR machine and compares output
and exit status.

The selected bitwise/shift rows are normative syntax/policy rows, but their
Stage 0 execution remains later work. This task is a language specification
and bounded behavior verification; it is **not native compilation**. Python
remains only the temporary Stage 0 bootstrap, the reference evaluator remains
separate from compiler/native compilation, and no native output, permanent
Python implementation, evaluator/native equivalence, Arc-written compiler, or
self-hosting claim is made here.

# Arc 0.1 operator precedence and associativity

> **Authoritative definition:** “Publish a complete operator-precedence and
> associativity table. Include `**` only if its exact precedence and
> associativity are defined.” (`Arc.md:7984`, Global Task 44)

Verbatim Task 44 sentence: **Publish a complete operator-precedence and associativity table. Include `**` only if its exact precedence and associativity are defined.**

## Complete selected Arc 0.1 table

The table is ordered from highest precedence to lowest. Higher numbers in the
source policy bind more tightly. The table covers every operator selected by
`spec/operator-policy.md`; it does not silently import the broader Arc 1.x
operator inventory.

| Level | Forms | Associativity | Notes |
| ---: | --- | --- | --- |
| 13 | calls `()`, indexing `[]`, member access `.`, explicit conversion `-> Type` | left-to-right postfix chaining | Expression postfix forms; not binary token operators |
| 12 | prefix `!`, prefix `~`, unary `+`, unary `-` | right-to-left prefix nesting | `!` is boolean not; `~` is integer bitwise not |
| 11 | `*`, `/`, `%` | left-to-right | Multiplicative arithmetic |
| 10 | `+`, `-` | left-to-right | Additive arithmetic; `string + string` is concatenation |
| 9 | `<<`, `>>` | left-to-right | Integer shifts |
| 8 | `<`, `<=`, `>`, `>=` | left-to-right | Ordering comparisons |
| 7 | `==`, `!=` | left-to-right | Equality comparisons |
| 6 | `&` | left-to-right | Integer bitwise AND |
| 5 | `^` | left-to-right | Integer bitwise XOR |
| 4 | `\|` | left-to-right | Integer bitwise OR |
| 3 | `&&`, `and` | left-to-right | Boolean logical AND; short-circuit behavior is frozen separately |
| 2 | `\|\|`, `or` | left-to-right | Boolean logical OR; short-circuit behavior is frozen separately |
| 1 | `=`, `+=`, `-=`, `*=`, `/=`, `%=` | right-to-left | Assignment and compound assignment |

The assignment row is parsed separately from binary expressions so the parser
can enforce lvalues and preserve right-associative chains such as
`first = second = value`. The current Stage 0 parser derives its implemented
binary levels from `compiler/stage0/arc0/operator_policy.py`; selected bitwise
and shift rows are present in this authoritative table even though their Stage
0 implementation is still later work.

## Power operator decision

`**` is excluded from Arc 0.1. Its exact precedence and associativity are not
defined by this edition, so no power operator is present in the source policy,
parser, evaluator, or conformance contract. This satisfies Task 44's explicit
condition without inventing a partially specified operator.

## Associativity and grouping examples

```arc
var arithmetic = 2 + 3 * 4;          // 14: multiplication binds first
var subtraction = 10 - 3 - 2;         // 5: (10 - 3) - 2
var logical = true || false && false; // true: && binds before ||
first = second = 3;                   // first = (second = 3)
```

Parentheses are required when the intended grouping is not obvious. Whitespace
never changes precedence. The table establishes grouping; exact operand
evaluation sequencing and short-circuit obligations remain the dedicated
Task 45/46 contracts.

## Evidence boundary

`tests/test_task_44_precedence_policy.py` checks the exact definition, every
selected operator, source-level precedence/associativity values, parser
alignment, public evaluator grouping, right-associative assignment, and the
negative `**` boundary. This is a language-policy and parser-source freeze,
not native compilation, evaluator/native equivalence, permanent Python, or
self-hosting.

## Task 45: exact expression evaluation order

> **Authoritative definition:** “Freeze left-to-right or other exact
> evaluation order for operands, arguments, field access, and calls.”
> (`Arc.md:7985`, Global Task 45)

Verbatim Task 45 sentence: **Freeze left-to-right or other exact evaluation order for operands, arguments, field access, and calls.**

Arc 0.1 chooses left-to-right evaluation for the expression surfaces covered
by this task:

- For a non-short-circuit binary expression, evaluate the left operand fully,
  then the right operand, then apply the operator.
- For a unary expression, evaluate the operand before applying the unary
  operator.
- For an array literal, evaluate element expressions in source order.
- For indexing, evaluate the collection expression first and the index
  expression second.
- For field access, evaluate the object expression first, then read the named
  field. The Stage 0 subset has the side-effect-free `.length` field for
  arrays and strings; it has no user-defined property getters.
- For a call, resolve the statically named callee, evaluate argument
  expressions from first to last, and invoke the callee only after all
  arguments have completed. Nested calls complete according to the same rule.

`&&` and `||` retain their left-first conditional behavior; whether their
right operand is skipped, and the semantics of unary `!`, are the dedicated
Global Task 46 contract. Assignment lvalue rules and definite initialization
remain the Global Task 49 contract. These boundaries keep this sequencing rule
precise without silently completing later semantic tasks.

For example, `combine(mark(5), mark(6))` must produce the observable sequence
`mark(5)`, `mark(6)`, then the body of `combine`. In `makeValues().length`,
`makeValues()` completes before `.length` is read. The same order is preserved
by the current reference evaluator and the typed Stage 0 IR lowering for the
supported subset.
