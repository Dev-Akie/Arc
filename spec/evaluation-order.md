# Arc 0.1 evaluation order

Expressions evaluate left-to-right. Function arguments are evaluated left-to-right before the call. `&&` and `||` short-circuit and do not evaluate their right operand when the result is already determined.

Precedence, highest to lowest:

1. Calls, indexing, member access, and explicit conversion `-> Type`.
2. Unary `!`, unary `+`, unary `-`.
3. `*`, `/`, `%`.
4. `+`, `-`.
5. `<`, `<=`, `>`, `>=`.
6. `==`, `!=`.
7. `&&` / `and`.
8. `||` / `or`.
9. Assignment and compound assignment (`=`, `+=`, `-=`, `*=`, `/=`, `%=`), right-associative.

Range endpoints are inclusive. A range with no `step` uses `+1` when the end is greater than the start and `-1` when the end is smaller. A zero step is invalid. Switch options never fall through.
