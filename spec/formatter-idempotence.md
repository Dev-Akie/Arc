# Arc formatter idempotence contract

This task implements the exact Global Task 129 acceptance requirement in
`Arc.md`: “Add formatter idempotence tests: formatting an already formatted
file changes nothing.” The related normative checks in `Arc.md` require the
second formatted result to have the same bytes as the first and require the
check across every beginner reference example.

## Acceptance contract

- Load every current runnable `.Arc` example below `examples/` through
  `load_source_file`, so Arc's frozen UTF-8 and LF/CRLF normalization rules
  apply before formatting.
- Format the canonical source once and then format that output a second time.
- Require both formatting passes to succeed without error diagnostics.
- Compare UTF-8 bytes from the first and second output for exact equality.
- Exercise canonical control-flow layout and literal forms that have dedicated
  formatter policy or preservation requirements, including nested blocks,
  conditionals, switch, loops, normal/raw strings, interpolation, Unicode, and
  escaped character values.
- Discover example files recursively so a newly added runnable example enters
  the acceptance set automatically.

This is an idempotence contract only. It does not assert AST round-trip
equality (Task 130), define the `fmt` CLI contract (Task 131), or claim native
compilation. Python remains temporary Stage 0; the reference evaluator is not
needed for this property and remains separate from the compiler.
