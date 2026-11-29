# Arc 0.1 runtime semantics

- `main` is called with no arguments. Its `int` result becomes the process exit code.
- `print` writes one value followed by a newline. `input` reads one line after writing its prompt without an extra newline.
- Runtime errors are reported with a stable Arc error code and a source location when available. The development CLI exits nonzero.
- The Stage 0 evaluator enforces a step limit and recursion limit so malformed or intentionally infinite test programs cannot hang the compiler process.
- This evaluator is a semantic oracle for the future native backend. It is not the final Arc runtime contract for allocation, concurrency, or platform integration.
