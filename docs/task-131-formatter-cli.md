# Global Task 131 — formatter CLI

**Exact authoritative requirement:** “Add `arc fmt --check` and `arc fmt`
commands.” (`Arc.md:8113`)

**Status:** `verified` after the complete suite, generated audit,
documentation, Stage0/toolchain, and integrity checks passed.

## Scope and evidence

`spec/formatter-cli.md` freezes command behavior for `fmt <source>`,
`fmt --check <source>`, and `fmt <source> --check`. Stage0 exposes these
through `python -m compiler.stage0.arc0`; this is the temporary Python
bootstrap entry point, not a native `arc` executable.

The command acceptance suite runs real CLI subprocesses against temporary
`.Arc` files. It checks byte-exact canonical LF output, check-only
non-mutation, both option positions, successful formatting followed by a
passing check, invalid-source diagnostics and preservation, missing and
unreadable-file diagnostics and exit status, plus canonical checks for every
reference example. `.gitattributes` forces LF checkout for `*.Arc` files so
Windows `core.autocrlf` settings do not break canonical checks in a fresh
clone.

## Test-first findings and implementation

The first red run found that check mode compared against `load_source_file`'s
LF-normalized text, so a CRLF file whose layout was otherwise canonical
incorrectly passed. It also found that `Path.write_text` translated formatter
LF output back to CRLF on Windows. The reference-example check then identified
all three checked-in examples as noncanonical; the formatter rewrote them to
canonical LF. Git's Windows `core.autocrlf=true` default could have converted
these files back after a fresh clone, so `.gitattributes` now explicitly sets
`*.Arc text eol=lf`. Its test checks this rule using a temporary Git repository,
so it also runs inside the project's non-Git clean-copy checks.

Check mode now compares the formatter's UTF-8 bytes against the original
file bytes and never writes. Formatting writes UTF-8 output with
`Path.write_bytes`, preserving canonical LF. Invalid and missing input paths
retain their diagnostics/exit behavior and do not create or overwrite source
files. No Arc syntax or type-system specification changed.

## Verification

The focused Task131 suite passes 7/7 in 2.575 seconds on the verified
manifest. The initial focused run also passed 7/7 in 2.772 seconds. The formatter/source
loader/lexical/type/control-flow/Task109–131 regression slice passes 66/66 in
2.843 seconds. `python -m unittest discover -s tests -q` passes 725 tests in
683.406 seconds (`OK`) with no skips. The clean-copy reproducibility test
passes 1/1 in 91.521 seconds. Documentation links pass 271 checked / 54 local
/ 0 errors. Stage0 manifest validation passes with Python 3.13.17 and
`native_output=false`; toolchain validation reports zero errors, while native
x86-64 Linux/ELF tools remain unavailable on Windows. Compileall and a
`git diff --check` pass. The verified-state audit generation exits 0 and writes
770 individual task records plus the 64-phase/860-task board. It classifies
Task131 `verified` and Task132 `not_started`. Task812 remains
`completed_out_of_sequence`; Task56 remains explicitly deferred.

Python remains temporary Stage0; native compilation and Arc self-hosting are
not claimed complete.
