# Arc compiler-owned IR v1

The bootstrap compiler currently exposes a deliberately small, typed,
target-independent IR. In the latest global roadmap the policy work is in
Tasks 771–780; the initial explicit CFG/MIR lowering milestone is tracked as
official Task 812. This IR is not a native executable format and it is not the
reference evaluator.

## Function and block shape

Each function has a name, typed parameters, a return type, named local slots,
and one or more basic blocks. Every block must end in exactly one terminator.
The current CFG lowering creates explicit `entry`, conditional, loop, switch,
join, and exit blocks and uses only the following terminators:

- `branch` — branch on a boolean value to two existing block labels.
- `jump` — transfer to one existing block label.
- `return` — return zero values from `void` or one value of the function return type.

The verifier rejects missing terminators, missing targets, undefined
terminator operands, and unreachable blocks. The lowering path covers the
initial Arc subset's `if`/`else`, `switch`, `while`, `do while`, `repeat`, and
`repeat each` constructs. It uses compiler-owned `repeat_step` and
`repeat_condition` instructions so range direction and zero-step runtime
checks remain explicit IR contracts.

## Instructions

The initial instruction set is:

- `const` — creates a typed literal value.
- `load` / `store` — access a typed local slot.
- `unary` / `binary` — typed operators with Arc semantic operator names.
- `short_circuit` — a verifier-compatible legacy value form; current lowering materializes boolean `&&`/`||` with CFG blocks so the right operand is lazy and does not execute on the skipped path.
- `call` — calls a named Arc function or the built-ins `print` and `input`.
- `convert` — an explicit `expression -> Type` conversion.
- `array_make` / `index_load` / `member_length` — the current array/string primitives.
- `repeat_step` / `repeat_condition` — typed range setup and inclusive-loop condition primitives.

The verifier checks operand availability, result types, slot types, call
signatures, return types, terminator targets, CFG reachability, and the
boolean condition required by `branch`. It does not yet prove dominance,
ownership, lifetimes, aliasing, or machine legality; those are later gates.

The IR is not executable in this milestone. The test suite lowers programs,
verifies their CFG, and compares the lowered program's supported behavior
against the separate Python reference evaluator. That comparison is not a
claim of native compilation; native code generation remains official Task
814 onward.
