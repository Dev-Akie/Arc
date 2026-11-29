# ADR 0006: Task 772 typed IR boundary

Status: Accepted for the current milestone

## Decision

Add a compiler-owned typed IR v1 between the existing Arc 0.1 semantic checker and future native lowering. The reference evaluator remains a separate semantic oracle. The IR layer does not execute Arc programs and does not translate them into Python, C, Rust, JavaScript, or another high-level language.

Task 772 covers a verified straight-line function subset: literals, local slots, loads/stores, unary and binary operations, explicit conversions, array construction/indexing, calls, and returns. Control-flow lowering is a separate Task 773 and must produce verified basic blocks before it is enabled.

## Public seams

- `arc-seed ir <source>` prints deterministic IR or a diagnostic.
- `lower_program(program)` lowers an already parsed and semantically checked Arc program into `IRModule`.
- `IRVerifier.assert_valid(module)` is the verifier gate for later passes.

## Consequences

- A valid Arc program may still be accepted by `check` and `run` while `ir` reports that a control-flow construct is not yet lowered. This is an explicit implementation boundary, not an interpretation claim.
- The IR uses compiler-owned values, slots, instructions, and terminators. Future native code generation will consume this representation rather than the reference evaluator.
- No task is marked complete until the IR tests and verifier-negative tests pass.
