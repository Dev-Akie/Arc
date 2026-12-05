# Arc formatter semantics and literal preservation

This policy applies to the Stage 0 formatter and does not amend Arc's
authoritative grammar, string rules, type system, or runtime semantics.

## Preservation contract

- Formatting a well-formed Arc program must retain the same observable
  reference-evaluator result: output, process exit value, and successful
  completion or runtime failure.
- Normal strings may be rendered with canonical escape spellings, but decoding
  the formatted literal must produce the same string stream and therefore the
  same interpolated value.
- Raw strings remain raw, non-interpolated literals. Their backslashes,
  braces, and other content characters must remain literal.
- Unicode scalar escapes and doubled literal braces may be rendered as their
  equivalent canonical source characters, provided interpolation behavior and
  resulting string contents are unchanged.
- Character literals must re-escape their delimiter, backslash, newline,
  carriage return, and tab values so the formatted source remains valid and
  denotes the same Unicode scalar.

## Evidence method

Tests execute the source and its formatted output through Arc's separate
reference evaluator and compare exact output and exit values. This is a
semantic regression oracle for the formatter; it is not native compilation or
evidence that the evaluator is part of the compiler backend. The tests cover
normal and raw strings, interpolation, Unicode escapes, doubled and escaped
literal braces, and character escape values.

## Scope boundary

Task 128 verifies semantic and literal-content preservation for the tested
Stage 0 subset. Task 129 owns the dedicated formatter-idempotence requirement;
Task 130 owns AST round-trip equality; Task 131 owns the `fmt` CLI contract.
Those tasks remain separate and are not implied by this policy.
