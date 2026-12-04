# JSON Diagnostic Contract

This document freezes the Stage 0 JSON representation for diagnostics. It does
not change Arc syntax, type rules, or runtime semantics.

Every serialized diagnostic contains these fields:

| Field | Meaning |
| --- | --- |
| `file` | The source path for a spanful diagnostic, or the requested path when a source-loading failure identifies one. It is `null` when no source identity is available. |
| `range` | A half-open source range with one-based `line` and `column` values at `start` and `end`. It is `null` when no valid source range exists. |
| `code` | The stable `ARCnnn` identifier. |
| `severity` | One of `error`, `warning`, `note`, or `help`. |
| `message` | The normalized diagnostic text. |

The diagnostic may also carry `category`, `hint`, and compiler phase metadata.
When a valid source span exists, its source path and coordinates are
authoritative. A loader error can identify the requested file but cannot claim
a source range because no valid source text was loaded. A spanless compiler
diagnostic has `file: null` and `range: null`.

The legacy `--json` option emits an array of diagnostic objects. Explicit
`--diagnostics-format json` uses the existing `arc-editor-diagnostics-v1`
envelope, with the same fields in every object under `diagnostics`. JSON stays
plain data and is not decorated with terminal color. For `run`, program output
remains separate from runtime diagnostic output as specified by the existing
Task 59 reporting policy.

This contract describes temporary Python Stage 0 output. It is not native
compilation; the reference evaluator remains separate, and the compiler is not
self-hosted yet.
