# Compiler source boundary

The current `stage0/arc0` package is a temporary Python bootstrap compiler.
It owns no permanent high-level implementation authority: the Arc syntax,
type-system, diagnostics, IR contracts, and eventual compiler source remain
Arc-owned. Future Arc-written compiler modules must be tracked separately and
must pass the shared contract tests before replacing bootstrap modules.
