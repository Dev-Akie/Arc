# Arc compiler-owned IR v1

Task 772 introduces a deliberately small, typed, target-independent IR. It is not a native executable format and it is not the reference evaluator.

## Function and block shape

Each function has a name, typed parameters, a return type, named local slots, and one or more basic blocks. Every block must end in exactly one terminator. Task 772 creates the `entry` block and supports `return`; Task 773 will add verified `branch` and `jump` lowering.

## Instructions

The initial instruction set is:

- `const` — creates a typed literal value.
- `load` / `store` — access a typed local slot.
- `unary` / `binary` — typed operators with Arc semantic operator names.
- `short_circuit` — preserves Arc's lazy `&&`/`||` evaluation contract for later CFG lowering.
- `call` — calls a named Arc function or the built-ins `print` and `input`.
- `convert` — an explicit `expression -> Type` conversion.
- `array_make` / `index_load` / `member_length` — the current array/string primitives.

The verifier checks operand availability, result types, slot types, call signatures, and return types. It does not yet prove dominance, ownership, lifetimes, aliasing, or machine legality; those are later gates.
