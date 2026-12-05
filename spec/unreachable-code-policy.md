<!-- SPDX-License-Identifier: Apache-2.0 -->

# Unreachable-code diagnostic policy

This document records the Stage 0 semantic warning introduced for Global
Task142. It does not add syntax or change the frozen Arc 0.1 grammar, type
system, or loop policy in `spec/control-flow-policy.md`.

The checker emits semantic warning `ARC360` for each statement after a
statement sequence with no reachable fallthrough. The currently verified flow
forms are a preceding `return` or loop-local `break`/`continue`; an `if` whose
every branch terminates; and a literal-`true` `while` whose body has no
reachable `break`. A conditional without an `else` can fall through. The
analysis reuses Task140's `ReturnFlow`; it does not evaluate arbitrary
conditions or prove general loop termination.

`ARC360` carries the unreachable statement's source span, has warning severity,
and does not make `CompileResult.ok` false. The checker continues checking
unreachable statements. An invalid source statement can therefore receive a
warning because of the preceding valid terminator and still receive its own
error. An invalid `break`/`continue` outside a loop emits `ARC316` but is not
treated as a legal terminator for warning analysis, preserving the existing
invalid-fixture diagnostic contract.

Tasks143–145 still own the separately sequenced requirements for switch/loop
transfer context, return context/type, and switch-option validation. This
policy does not claim those tasks complete. Python remains temporary Stage 0;
the reference evaluator is not native compilation; native code generation and
Arc compiler self-hosting remain future work.
