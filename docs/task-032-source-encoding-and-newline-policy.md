# Global Task 32 — source encoding and newline policy

## Authoritative requirement

> Freeze the source encoding and newline policy; recommended source encoding is
> UTF-8.

Source: `Arc.md:7969`.

Exact definition: Freeze the source encoding and newline policy; recommended source encoding is UTF-8.

Current status: `verified` after the focused, full-suite, audit, toolchain,
documentation, manifest, and diff checks recorded below.

## Frozen Arc 0.1 policy

Arc source files are byte sequences interpreted by the canonical source loader.
The policy is deliberately independent of the host operating system's locale,
text-mode file APIs, or the reference evaluator.

| Input concern | Frozen rule | Observable result |
|---|---|---|
| Source encoding | The source encoding is strict UTF-8. Every byte sequence must decode as UTF-8. | Invalid sequences fail with stable loader diagnostic `ARC003`; no Windows-1252, Latin-1, UTF-16, or locale fallback is attempted. |
| UTF-8 byte-order mark | A leading UTF-8 byte-order mark (also called a byte order mark or BOM) is accepted as an optional encoding signature and is removed before the Arc source buffer is created. | The first Arc character is not a hidden `U+FEFF`; source spans and lexing begin at the first actual source character. A `U+FEFF` later in the file is not a newline or special source marker. |
| LF | `LF` (`U+000A`, byte `0A`) is an accepted line ending. | It remains the canonical in-memory line ending. |
| CRLF | `CRLF` (`U+000D U+000A`, bytes `0D 0A`) is an accepted line ending. | The pair is normalized to one `LF` before lexing, parsing, diagnostics, formatting, or evaluation. |
| Bare CR | A standalone `CR` (`U+000D`) is not an Arc line ending. | Loading fails with stable diagnostic `ARC005`; the loader does not silently leave a third newline spelling for the lexer. |
| Mixed endings | Files may contain any mixture of accepted `LF` and `CRLF` endings. | Every accepted ending is represented as `LF` in the canonical `SourceFile.text`. |
| Final line ending | A final line ending is optional. | The loader does not append a newline that was absent from the file. |
| Other separators | Unicode line-separator characters are not promoted to Arc line endings by this policy. | They remain source characters and are handled by the later lexical-character rules; this task does not redefine whitespace, comments, or identifier policy. |

The policy therefore has one byte-level input encoding and one in-memory
newline representation:

```text
bytes on disk
    │ strict UTF-8 decode (optional leading BOM removed)
    │ LF kept; CRLF → LF; bare CR → ARC005
    ▼
SourceFile.text with only canonical LF line endings
    │
    ├── lexer/token spans
    ├── parser and diagnostics
    ├── formatter checks
    └── reference evaluator input
```

This normalization does not claim native compilation, change Arc's string
runtime semantics, normalize Unicode graphemes, or complete the broader
Unicode identifier and literal work in later tasks. The separate reference
evaluator consumes the same canonical source text only as a semantic oracle;
it is not the compiler.

## Practical examples

### Equivalent accepted files

These two byte-level line-ending forms produce the same canonical source text:

```text
LF:   public int main() {\n    return 0;\n};
CRLF: public int main() {\r\n    return 0;\r\n};

canonical SourceFile.text:
      public int main() {\n    return 0;\n};
```

An editor that writes a leading UTF-8 BOM is also accepted; the BOM is an
encoding signature rather than an Arc token. A file whose final byte is `;`
is valid with respect to this policy: the loader does not invent a final `LF`.

### Rejected input

```text
public int main() {\rreturn 0; };
```

The lone `CR` is rejected as `ARC005` and the diagnostic tells the author to
use `LF` or `CRLF`. A byte sequence such as `FF FE FD` is rejected as
`ARC003` because it is not valid UTF-8.

## Boundary and compatibility decisions

- The loader reads bytes and decodes explicitly as UTF-8; it never uses
  `Path.read_text()` or a platform-default encoding for Arc source.
- Normalization happens once at the source-file boundary. Downstream stages
  receive one immutable `SourceFile` representation rather than independently
  guessing line-ending behavior.
- CRLF normalization is lossless for logical line structure, but raw byte
  offsets are not being claimed by this task. Byte-offset source spans are a
  later source-buffer task.
- No final newline is inserted, no Unicode normalization form is applied, and
  no whitespace/comment/indentation rules are changed here. Those are separate
  roadmap responsibilities.
- The policy applies to the Stage 0 source loader. Python remains only the
  temporary bootstrap implementation; it is not Arc's permanent compiler
  language or a compilation target.

## Verification evidence

`compiler/stage0/arc0/source.py` exposes the frozen encoding/newline boundary
and stable `ARC003`/`ARC005` failures. `tests/test_task_32_source_policy.py`
checks the exact roadmap definition, this record's coverage, UTF-8 text with an
optional BOM, mixed LF/CRLF normalization, no invented final newline, and bare
CR rejection. Existing `tests/test_source_loader.py` continues to verify valid
UTF-8, CRLF normalization, missing-file diagnostics, invalid UTF-8, and CLI
JSON diagnostics.

The verification commands passed as follows:

- Focused source-policy plus canonical-loader suite: 9 tests, `OK`.
- Focused source-policy, canonical-loader, and roadmap-audit suite: 13 tests,
  `OK`.
- Complete repository suite: 163 tests, `OK`.
- `python scripts/generate_task_audit.py`: wrote 770 individual records with
  Task 32 `verified` and Task 33 `partially_implemented`.
- `python scripts/generate_project_board.py`: wrote 64 phases and 860 task
  cards; the Task 32 card is `verified`.
- Documentation links: `checked=100 local_links=51 errors=0`.
- `python scripts/build_stage0.py --check`: passed with
  `status=bootstrap_compiler` and `native_output=false`.
- `python scripts/validate_toolchain_lock.py`: passed with `lock_valid=true`;
  the selected native Linux/ELF assembler-linker remains honestly `blocked`.
- `git diff --check`: passed.

Task 32 is therefore `verified`. The record does not claim native compilation,
permanent Python, evaluator/native equivalence, or Arc self-hosting.

## Coverage matrix

| Requirement | Evidence | Verification |
|---|---|---|
| UTF-8 source encoding | strict `raw.decode("utf-8")`, `SOURCE_ENCODING`, and `ARC003` | focused invalid/valid UTF-8 tests plus existing loader tests |
| LF policy | `CANONICAL_NEWLINE` and LF-preserving normalization | focused mixed-ending test |
| CRLF policy | explicit `CRLF → LF` normalization | focused mixed-ending test plus existing CRLF test |
| bare-CR policy | explicit rejection and `ARC005` | focused bare-CR test |
| optional BOM | leading `U+FEFF` removal after strict decode | focused BOM test |
| final newline | no append operation in loader | focused no-final-newline test |
| downstream consistency | one canonical `SourceFile.text` feeds front-end entry points | existing CLI/source-loader seam and full suite |

## Verification status

`verified`.
