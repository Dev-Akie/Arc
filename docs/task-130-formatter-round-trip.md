# Global Task 130 — formatter AST round-trip

**Exact authoritative requirement:** “Add formatter round-trip tests:
formatting and reparsing preserves the AST.” (`Arc.md:8112`)

**Status:** `verified` after focused, related, complete-suite, audit,
documentation, Stage0/toolchain, compileall, and final integrity checks passed.

## Scope and evidence

`spec/formatter-round-trip.md` defines round-trip equality as structural AST
equality after removing source spans only. `ast_to_data` retains all other
fields, including documentation, literal spelling and suffix metadata, and
node structure. The acceptance suite uses `compile_source` before and after
the production `format_source` path, rejecting diagnostics at each stage.

The test recursively discovers all current runnable `.Arc` examples below
`examples/` and loads them with `load_source_file`. Additional focused
programs cover if/else-if/else, switch patterns and guards, range and each
repeat, while, do-while, nested blocks, arrays, assignments, calls, explicit
conversion syntax, numeric bases, strings, interpolation, Unicode, character
values, and top-level/local documentation attachment.

## Test-first finding and implementation

The first red run passed all three example round-trips and the numeric and
conversion case. The comprehensive case found that the formatter dropped
attached documentation metadata from functions and local variables. After
adding docs coverage for typed `const`, the next run also exposed that
`format_var` changed `is_const` from true to false by emitting a mutable
type-first declaration.

`compiler/stage0/arc0/formatter.py` now emits attached `///` comments at the
same declaration or statement indentation before formatting the node. Its
variable serializer retains Arc's exact `const name: Type = ...` shape and
therefore preserves both type annotations and the AST's immutable-binding
flag. The comprehensive AST comparison passes after these targeted fixes. No
grammar or type-system specification changed, and the reference evaluator was
not used as a substitute for compilation.

## Verification

The focused Task130 suite passes 4/4. The related formatter, lexer/source,
type annotation, control-flow, and variable-declaration slice passes 55 tests
in 0.128 seconds. The complete sanitized suite passes 718 tests in 743.524
seconds (`OK`) with no skips. Preliminary direct audit generation exits 0,
emitting 770 individual records and the 64-phase/860-task board while
correctly keeping Task130 `implemented_not_verified` before final promotion.
The audit regression test also passes 1/1 in 388.019 seconds after removing inherited
`GIT_CONFIG_*` overrides; its first unsanitized run failed in the nested
contributor clone's Git initialization/full-suite path, while the root suite
passed. Verified-state generation then exited 0 with the evidence gate true,
classifying Task130 `verified` and Task131 `implemented_not_verified`. Its
first attempt had a false negative because the policy phrase `source spans`
crossed a line break; whitespace normalization fixed the gate. Documentation
links pass 269 checked / 54 local / 0 errors. Stage0
reports Python 3.13.17 and `native_output=false`; the toolchain lock is valid
with zero errors, while native x86-64 Linux/ELF tools remain unavailable on
this Windows host. `compileall` passes. After staging all 13 Task130 source,
test, audit, tracker, and `Arc.md` files, both `git diff --check` and
`git diff --cached --check` exit 0.

Python remains temporary Stage0. Native compilation and the Arc-written
self-hosted compiler are not claimed complete.
