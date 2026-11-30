# Arc 0.1 conditional control-flow policy

## Global Task 52

Freeze `if`, `else if`, `else`, nested conditionals, and the required
semicolon after the complete conditional.

Status: `verified`

Authoritative definition: `Arc.md:7995`

The frozen conditional grammar is:

```ebnf
IfStatement = "if" "(" Expression ")" Block
              { "else" "if" "(" Expression ")" Block }
              [ "else" Block ] ";" ;
```

Each condition must have type `bool`; integer and string truthiness are not
implicit. The branches are evaluated from left to right. The first true `if`
or `else if` branch executes; if none is true, the optional `else` branch
executes. At most one final `else` is allowed, and it cannot be followed by a
new `else if`. There is no implicit fall-through between branch bodies.

Every branch body is a Task 51 block. A nested conditional is an ordinary
statement inside its enclosing block and consumes its own complete-conditional
semicolon before the enclosing conditional continues:

```arc
public int main() {
    if (true) {
        if (false) {
            return 1;
        } else {
            return 2;
        };
    } else if (true) {
        return 3;
    } else {
        return 4;
    };
};
```

`ARC223` reports a missing semicolon after the complete conditional. The
parser also retains `ARC224` for a malformed `else if`, `ARC225`/`ARC226` for
the required condition parentheses, and `ARC348` for a non-boolean condition.
Block delimiter errors remain the Task 51 `ARC221`/`ARC222` diagnostics.

Conditional branch blocks create the lexical child scopes frozen by Tasks 49
and 50. A binding declared in a branch does not leak after the conditional;
an assignment can update an enclosing mutable binding when no nearer binding
shadows it.

The exact grammar is synchronized with `spec/Arc.ebnf`. This policy is
temporary Python Stage 0 and separate reference-evaluator evidence, not native
compilation, permanent Python, evaluator/native equivalence, or self-hosting.

## Global Task 53

Freeze `switch`, `option`, `default`, matching rules, duplicate-option errors, and no-implicit-fallthrough behavior.

Status: `verified`

Authoritative definition: `Arc.md:7996`

The frozen switch grammar is:

```ebnf
SwitchStatement = "switch" "(" Expression ")" "{"
                  { OptionClause } [ DefaultClause ] "}" ";" ;
OptionClause = "option" Expression { "," Expression }
               [ "if" Expression ] Block ;
DefaultClause = "default" Block ;
```

Option clauses precede the optional single `default` clause. Patterns are
checked in source order and must have the same type as the switch expression.
The first option whose pattern matches and whose guard is absent or true
executes; a false guard continues matching later options. If no option
executes, the `default` block runs when present. A selected block returns to
the statement after the switch: there is no implicit fall-through.

Static duplicate pattern values report `ARC314`; duplicate defaults report
`ARC230`; an option after default reports `ARC262`; incompatible pattern types
report `ARC313`; and a non-boolean guard reports `ARC348`. The complete switch
requires its trailing semicolon (`ARC233`).

This policy is temporary Python Stage 0 and separate reference-evaluator
evidence, not native compilation, permanent Python, evaluator/native
equivalence, or self-hosting.

## Global Task 54

Freeze `repeat` counting, `repeat each`, `while`, `do while`, `break`, and
`continue` syntax and exact boundary behavior.

Status: `verified`

The counting form is `repeat name from start to end [step amount] { ... };`.
Both endpoints are inclusive. The default step, when omitted, is `+1` for an ascending range
and `-1` for a descending range; equal endpoints execute once. A zero step is
invalid (`ARC405`), as is a step whose sign moves away from the endpoint
(`ARC406`); a valid custom step moves toward the endpoint. No increment is
performed after the inclusive terminal value or
after the next mathematical value has already passed the endpoint.

`repeat each item in collection { ... };` and
`repeat each (index, item) in collection { ... };` have a collection that is
evaluated once before iteration. The item and optional zero-based index are immutable
loop-scoped bindings; the Stage 0 checker requires an array (`ARC315`).

`while (condition) { ... };` tests before each iteration and may execute zero
times. `do { ... } while (condition);` executes its body before testing and
therefore executes at least once. Both conditions must be `bool` (`ARC348`).
The complete loops require their trailing semicolons (`ARC240`, `ARC244`,
`ARC247`, and `ARC251` for the applicable forms).

`break;` exits the nearest loop. `continue;` transfers to the nearest loop's
next-iteration boundary: range/collection increment, `while` condition, or
`do while` condition as appropriate. Both are invalid outside a loop
(`ARC316`), including inside a `switch` option; switch options do not use
`break` for fall-through.

The exact grammar is synchronized with `spec/Arc.ebnf`. This policy is
temporary Python Stage 0 and separate reference-evaluator evidence, not native
compilation, permanent Python, evaluator/native equivalence, or self-hosting.
