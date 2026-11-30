# Arc 0.1 source encoding and newline policy

This extract records the implementation-facing source boundary for the
authoritative Task 32 requirement in `Arc.md`.

- Arc source is strict UTF-8.
- A leading UTF-8 BOM is an optional encoding signature and is removed before
  the source buffer is exposed to the lexer.
- LF is canonical.
- CRLF is accepted and normalized to LF.
- A bare CR is rejected with `ARC005`.
- Mixed LF/CRLF input is accepted and normalized consistently.
- A final line ending is optional; the loader does not append one.
- Invalid UTF-8 is rejected with `ARC003`.

This file does not define whitespace, comments, indentation significance,
Unicode identifiers, literal syntax, or byte-offset spans. Those remain the
responsibility of their own roadmap tasks. The canonical implementation is
`compiler/stage0/arc0/source.py` and the focused evidence is
`tests/test_task_32_source_policy.py`.
