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
