# ADR 0006: Historical typed IR boundary

Status: Accepted for the current milestone; task number superseded by the latest `Arc.md` Part XL numbering

This note records the local continuation milestone created under the previous
supplied roadmap copy. The latest supplied specification assigns official
Tasks 771–780 to self-hosting policy and assigns explicit MIR control-flow
construction to Task 812. The source and Git history remain valid; only the
roadmap label is corrected here.

## Decision

Add a compiler-owned typed IR v1 between the existing Arc 0.1 semantic checker and future native lowering. The reference evaluator remains a separate semantic oracle. The IR layer does not execute Arc programs and does not translate them into Python, C, Rust, JavaScript, or another high-level language.

The historical milestone covered a verified straight-line function subset:
literals, local slots, loads/stores, unary and binary operations, explicit
conversions, array construction/indexing, calls, and returns. The current
implementation extends that seam with verified CFG lowering for the initial
control-flow subset under official Task 812.

## Public seams

- `arc-seed ir <source>` prints deterministic IR or a diagnostic.
- `lower_program(program)` lowers an already parsed and semantically checked Arc program into `IRModule`.
- `IRVerifier.assert_valid(module)` is the verifier gate for later passes.

## Consequences

- A valid Arc program may be accepted by `check` and `run` while later native
  backend commands remain unavailable. The `ir` command now verifies the
  initial CFG subset; this remains an IR milestone, not an interpretation or
  native-compilation claim.
- The IR uses compiler-owned values, slots, instructions, and terminators. Future native code generation will consume this representation rather than the reference evaluator.
- No task is marked complete until the IR tests and verifier-negative tests pass.
