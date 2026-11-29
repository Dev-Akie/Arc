# Arc Programming Language

Arc is distributed under the Apache License, Version 2.0. See
[`LICENSE`](LICENSE), [`NOTICE`](NOTICE), and
[`docs/third-party-notices.md`](docs/third-party-notices.md) for the license
and dependency-notice boundary.

Arc is a proposed general-purpose programming language described by the supplied `Arc.md` specification. This repository contains the first implementable slice of that specification: a Python-based Stage 0 seed compiler for Arc 0.1.

## Current status

Implemented in this first slice:

- UTF-8 source loading with source spans and structured diagnostics.
- Arc lexer with comments, literals, keywords, operators, and mandatory semicolon tokens.
- Recursive-descent parser and deterministic AST printer.
- Arc 0.1 semantic and type checks for functions, scopes, variables, control flow, expressions, arrays, and conversions.
- Reference evaluator for `check`/`run` development and semantic tests.
- CLI commands for `version`, `tokens`, `ast`, `check`, `run`, `ir`, and `fmt`.
- Compiler-owned typed IR v1 with explicit `branch`, `jump`, and `return` terminators, verified CFG lowering for the initial control-flow subset, and separate reference-evaluator comparisons (official Task 812 mapping).
- Focused examples, invalid fixtures, and automated tests using only the Python standard library.

Not yet implemented:

- Native x86-64 Linux/ELF code generation and linker integration.
- Arc-owned runtime, ownership/borrowing, modules, packages, Pacman, self-hosting, and specialist SDKs.

The latest specification makes self-hosting mandatory. The current status is
`bootstrap_compiler`: Python 3.13.17 is temporary, the dependency register is
[`docs/bootstrap-dependency-register.json`](docs/bootstrap-dependency-register.json),
and the reference evaluator is an oracle rather than a compiler or native
runtime. Tasks 1–770 are audited in
[`docs/task-audit-1-770.md`](docs/task-audit-1-770.md).

The reference evaluator is an explicit development milestone from Part XXX/Phase I. It is not presented as the final Arc runtime.

## Run the seed compiler

From this directory:

```text
python -m compiler.stage0.arc0 version
python -m compiler.stage0.arc0 tokens examples/hello/Main.Arc
python -m compiler.stage0.arc0 ast examples/hello/Main.Arc
python -m compiler.stage0.arc0 check examples/hello/Main.Arc
python -m compiler.stage0.arc0 run examples/hello/Main.Arc
python -m compiler.stage0.arc0 ir examples/hello/Main.Arc
python -m compiler.stage0.arc0 fmt examples/hello/Main.Arc --check
```

Run the tests with:

```text
python -m unittest discover -s tests -v
```

The canonical syntax in this implementation follows the latest normative section of the supplied specification: `public int main()`, type-first declarations, `T[]` arrays, and `expression -> Type` conversions.
