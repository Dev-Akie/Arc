# Arc formatter CLI contract

This policy implements the exact Global Task131 requirement in `Arc.md`:
“Add `arc fmt --check` and `arc fmt` commands.” In the temporary Stage0
bootstrap, the command is invoked through `python -m compiler.stage0.arc0`;
the shipped compiler's command name remains `arc`.

## Acceptance contract

- `fmt <source>` formats a valid `.Arc` file using the canonical formatter
  and writes the resulting UTF-8 bytes to that path.
- `fmt --check <source>` and `fmt <source> --check` are accepted spellings.
- Check mode compares the canonical formatter's UTF-8 bytes to the original
  file bytes. LF is canonical; CRLF and an optional input BOM are accepted by
  the source loader but are not already-formatted output.
- Check mode returns exit code 0 for byte-identical canonical output and 1 for valid
  source that needs formatting. It reports the result and never modifies the
  file.
- Formatting a valid source returns 0 and writes canonical bytes with LF
  line endings. A subsequent check returns 0.
- `.gitattributes` forces LF checkout for `*.Arc` files so Windows Git
  autocrlf settings do not turn canonical repository sources into files that
  fail `fmt --check` after a clean clone.
- Invalid Arc source returns 1 with its compiler diagnostics and leaves the
  original bytes unchanged. A missing or unreadable input returns 2 with a
  source-loading diagnostic and is not created or changed.

The formatter CLI builds on Task127's style, Task128's preservation,
Task129's byte idempotence, and Task130's AST round-trip. It does not claim a
native Stage0 executable: Python remains the temporary bootstrap, the
reference evaluator remains separate, and native compilation and
self-hosting remain future milestones.
