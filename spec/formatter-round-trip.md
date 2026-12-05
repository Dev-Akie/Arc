# Arc formatter AST round-trip contract

This policy implements Global Task130 exactly as defined in `Arc.md`:
“Add formatter round-trip tests: formatting and reparsing preserves the AST.”

## Acceptance contract

- Compile each original accepted source with the Stage0 front end and retain
  its parsed AST.
- Format the same source through the production formatter entry point.
- Compile the formatted source again and require it to remain accepted.
- Compare the two ASTs through `ast_to_data`. This projection removes source
  spans, which necessarily move when whitespace changes, while preserving
  every other AST field, including node shape, operators, literal metadata,
  types, bindings, and attached documentation.
- Dynamically discover every current runnable `.Arc` example below
  `examples/` and load it using `load_source_file`, so the frozen UTF-8 and
  newline policy remains in force.
- Include an explicit comprehensive program for control flow, expressions,
  arrays, conversion syntax, literal forms, and documentation comments.
- Fail on formatter or reparse diagnostics rather than comparing partial ASTs.

AST round-trip is distinct from Task129's second-pass byte idempotence and
Task131's CLI contract. The reference evaluator is not used as a compiler;
Python remains temporary Stage0 and this task makes no native-compilation or
self-hosting claim.
