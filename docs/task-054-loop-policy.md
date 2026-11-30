# Global Task 54 — loop control-flow policy

Status: `verified`

## Exact authoritative definition

Arc.md defines Task 54 as:

> Freeze `repeat` counting, `repeat each`, `while`, `do while`, `break`, and `continue` syntax and exact boundary behavior.

This record preserves the exact definition. It freezes the Arc 0.1 Stage 0
subset without redefining the authoritative Arc syntax. The reference
evaluator remains separate from compiler/native compilation; this record is
not native compilation and does not describe interpretation as native
compilation.

## Frozen loop contract

### Counting `repeat`

The canonical counting form is:

```arc
repeat name from start to end [step amount] {
    statements;
};
```

Both endpoints are inclusive. The default step, when `step` is omitted, is
`+1`
when `start <= end` and `-1` when `start > end`. Equal endpoints therefore
execute the body exactly once. A supplied step of zero is a runtime error
(`ARC405`). A step whose sign moves away from the endpoint is a runtime error
(`ARC406`); a valid custom step moves toward the endpoint. The
implementation must not perform an unnecessary increment after
the inclusive terminal value or after the next mathematical value has already
passed the endpoint; this makes the signed 64-bit boundary behavior
deterministic.

The loop variable is an immutable binding scoped to the loop body. The start,
end, and optional step expressions are evaluated once before the first
iteration. The body runs only for values that remain within the inclusive
range.

### `repeat each`

The canonical forms are:

```arc
repeat each item in items {
    statements;
};

repeat each (index, item) in items {
    statements;
};
```

The collection expression is evaluated once before iteration begins. The item
binding and optional zero-based index binding are immutable and scoped to the
loop body. The Stage 0 checker requires an array (`ARC315`); the reference
evaluator uses a snapshot for iteration while preserving permitted element
assignment semantics. The loop's trailing semicolon is required (`ARC240`).

### Condition-controlled loops

`while (condition) { ... };` is pre-tested: the condition is checked before
every iteration, so the body may run zero times. `do { ... } while (condition);`
is post-tested: the body runs at least once and the condition is checked only
after each body execution. Conditions must be boolean (`ARC348`). The
semicolon belongs after the complete loop (`ARC247` for `while`, `ARC251` for
`do while`).

### Loop control and boundaries

`break;` exits the nearest enclosing loop. `continue;` skips the remainder of
the current iteration and transfers to the nearest loop's next-iteration
boundary: the increment/condition boundary for `repeat`, `repeat each`, and
`while`, or the condition boundary for `do while`. Both require their own
semicolon. They are invalid outside a loop (`ARC316`), including inside a
`switch` option because `switch` is not a loop. Switch options terminate by
selection and do not use `break` for fall-through control.

The loop constructs intentionally exclude C-style `for`, `for ... in`,
`loop`, `repeat forever`, and `repeat while` forms from this frozen subset.

## Evidence matrix

| Requirement | Evidence | Verification |
| --- | --- | --- |
| Counting syntax and inclusive/default/custom boundaries | `parser.py`, `evaluator.py`, `spec/Arc.ebnf` | `test_repeat_ranges_are_inclusive_and_choose_the_frozen_default_direction` and `test_repeat_custom_steps_and_endpoint_errors_are_exact` |
| Signed integer endpoint boundary | evaluator avoids post-terminal increment and out-of-range candidate | `test_repeat_does_not_overflow_after_the_inclusive_terminal_value` |
| `repeat each` forms, snapshot, scope, and immutable bindings | `parser.py`, `semantics.py`, evaluator array snapshot | `test_repeat_each_freezes_collection_snapshot_and_bindings` |
| Pre-test `while` and post-test `do while` | `parser.py`, `semantics.py`, `evaluator.py` | `test_while_is_pre_tested_and_do_while_is_post_tested` |
| `break`/`continue` nearest-loop targets | checker, evaluator, CFG lowering | `test_break_is_nearest_loop_and_continue_reaches_the_next_iteration` and IR regression tests |
| Required loop semicolons and formatter stability | parser diagnostics `ARC240`/`ARC244`/`ARC247`/`ARC251`, formatter | `test_loop_terminators_and_required_semicolons_are_stable` |
| Compiler-side loop CFG | `lowering.py`, typed IR verifier | `test_reference_evaluator_and_typed_ir_agree_for_equivalent_loops` |
| Stage boundary | Python Stage 0 and separate reference evaluator only | this record, Stage 0/toolchain gates, and explicit non-native wording |

## Verification boundary

The focused tests exercise the frozen syntax, semantic diagnostics, reference
evaluator behavior, formatter round trips, and typed-IR lowering. Python
remains a temporary Stage 0 bootstrap; the evaluator is not the compiler and
no native compilation, permanent-Python, evaluator/native-equivalence, or
self-hosting claim is made. Native code generation and eventual Arc
self-hosting remain later roadmap work.

## Verification record

- Focused Task 54 suite: 9 tests, all passed.
- Task 54 plus compiler/IR regression slice: 31 tests, all passed in 1.152
  seconds.
- Complete repository suite: 274 tests ran and returned `OK` in 195.256
  seconds.
- `tests.test_roadmap_audit`: 4 tests passed in 71.147 seconds.
- Unmodified `python scripts/generate_task_audit.py`: passed its clean-clone
  contributor gate and emitted all 770 individual records with Task 54
  `verified` and Task 55 `implemented_not_verified`.
- `python scripts/generate_project_board.py`: emitted 64 phases and 860 task
  cards.
- Documentation links: `checked=129 local_links=53 errors=0`.
- `python scripts/build_stage0.py --check`: `native_output=false`.
- `python scripts/validate_toolchain_lock.py`: `lock_valid=true`, native
  status `blocked` because the verified x86-64 Linux/ELF assembler-linker path
  is unavailable on this Windows host.
- `git diff --check`: passed before commit.

Implementation commit: `3d08ef4ee2181f58f91f981f5337d38ca35c74ae`
(`feat: verify task 54 loop policy`). Evidence commit:
`339e074cffe95a47a1ebe5c8751177a8e15c9a7a`
(`docs: record task 54 verification evidence`). Task 54 is verified only for
the frozen Arc 0.1 Stage 0 subset; this does not claim native compilation,
permanent Python, evaluator/native equivalence, or self-hosting.
