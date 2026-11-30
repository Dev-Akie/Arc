# Global Task 45 — exact expression evaluation order

> **Authoritative definition:** “Freeze left-to-right or other exact
> evaluation order for operands, arguments, field access, and calls.”
> (`Arc.md:7985`)

Verbatim Task 45 sentence: **Freeze left-to-right or other exact evaluation
order for operands, arguments, field access, and calls.**

## Decision

Arc 0.1 freezes left-to-right evaluation for the required expression surfaces:

1. A non-short-circuit binary expression evaluates its left operand fully,
   then its right operand, and only then applies the operator.
2. A unary expression evaluates its operand before applying the operator.
3. Array literal elements are evaluated from first to last.
4. An index expression evaluates the collection first and the index second.
5. Field access evaluates the object expression first and then reads the field.
   The Stage 0 subset exposes the side-effect-free `.length` field for arrays
   and strings and has no user-defined property getters.
6. A call resolves its statically named callee, evaluates argument expressions
   from first to last, and invokes the callee after all arguments complete.
   Nested calls follow the same rule.

`&&` and `||` remain left-first conditional expressions. Their right-operand
skipping behavior and unary `!` semantics are frozen by Task 46. Assignment
lvalue behavior and definite initialization are frozen by Task 49; this record
does not silently widen those later requirements.

## Observable example

```arc
public int mark(int value) {
    print(value);
    return value;
};

public int combine(int left, int right) {
    print(3);
    return left + right;
};

public int[] makeValues() {
    print(4);
    return [7, 8];
};

public int main() {
    var operand_order = mark(1) + mark(2);
    var argument_order = combine(mark(5), mark(6));
    var member_order = makeValues().length;
    return operand_order + argument_order + member_order;
};
```

The required output is `1`, `2`, `5`, `6`, `3`, `4`, in that order, and the
exit value is `16`. The first pair demonstrates operand order; the second
demonstrates argument order before the call body; and the final line
demonstrates that the object expression completes before field access.

## Evidence and implementation boundary

`compiler/stage0/arc0/evaluator.py` evaluates binary operands, array elements,
call arguments, index collections/indices, and member objects in source order.
`compiler/stage0/arc0/lowering.py` emits the corresponding typed IR operands in
the same order. `tests/test_task_45_evaluation_order.py` runs the observable
program through the separate reference evaluator and through the test-only IR
machine, verifies both results and output order, and checks the call/member
instruction order. `tests/test_task_45_evaluation_order.py` is not the native
runtime or a replacement for a future Arc-written compiler.

This is not native compilation. Python remains only the temporary Stage 0
bootstrap, the reference evaluator remains separate from compiler/native
compilation, and native code generation, evaluator/native equivalence, and
self-hosting remain incomplete.

## Coverage matrix

| Requirement | Evidence |
| --- | --- |
| Exact Task 45 definition | This record and `spec/evaluation-order.md` reproduce `Arc.md:7985`. |
| Operands | `mark(1) + mark(2)` output and IR-order assertions. |
| Arguments | `combine(mark(5), mark(6))` output and call-body ordering. |
| Field access | `makeValues().length` output and `member_length` after `makeValues`. |
| Calls | Named callee resolution, nested call behavior, evaluator/IR execution comparison. |
| Honest boundaries | Separate evaluator/IR test machine, temporary Python disclosure, and no native/self-hosting claim. |

## Final verification record

- Focused Task 45 test: 4 tests passed.
- Focused Task 45/compiler/IR slice: 26 tests passed.
- Complete repository suite: 229 tests passed with 2 expected skips.
- Audit generation: 770 individual records; Task 45 is `verified` and Task 47
  is the next incomplete global task.
- Documentation links: `checked=119 local_links=53 errors=0`.
- Stage 0 build check: `bootstrap_compiler`, `native_output=false`.
- Toolchain validation: `lock_valid=true`, host tools pinned, native status
  `blocked` because no verified x86-64 Linux/ELF assembler-linker path exists
  on the current Windows host.
- `git diff --check`: passed.

Implementation commit: `e180be3499077b936f4563bc6da52432732454e6`
(`feat: verify task 45 evaluation order`). Generated-audit commit:
`79a4c4165bd3ef597fdd62a7bae75048c4bd3f71` (`docs: refresh task 45 audit`).
The sequence-status clarification commit is
`a1783cdc93d3fafa81c3466b118146e14d58ca75`.
