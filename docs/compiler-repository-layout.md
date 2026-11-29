# Canonical compiler repository layout

This is the repository layout for the bootstrap-to-self-hosting transition.
The directories are separated now so Arc-written replacements can be added
without moving or disguising the temporary Python implementation.

| Directory | Ownership and contents | Current state |
|---|---|---|
| `compiler/` | Bootstrap compiler source now; future Arc-written compiler source is added beside it under an explicit module boundary | Python Stage 0 exists; Arc-written compiler not started |
| `runtime/` | Runtime ABI, process entry, panic/error behavior, allocation, strings, arrays, and platform adapters | Layout reserved; native runtime not started |
| `stdlib/` | Arc-owned core library and future standard modules | Layout reserved; library not started |
| `spec/` | Extracted normative syntax/type/evaluation/runtime/IR contracts | Initial extracts and IR contract exist |
| `tests/` | Host-side unit, integration, compile-fail, IR, and future differential/conformance tests | Focused bootstrap tests exist |
| `tools/` | Build, inspection, test, packaging, and editor-facing tools | Layout reserved; most tools not started |
| `docs/` | Roadmap audit, task tracker, architecture and evidence records | Active |
| `decisions/` | Versioned architecture decisions and bootstrap boundaries | Active ADRs 0001–0010 |
| `generated/` | Reproducible generated artifacts only; never authoritative source | Reserved and intentionally empty except for its boundary note |

The reference evaluator remains under the bootstrap compiler source because it
is a test oracle. It is not runtime source and is not a native backend.
