<!-- SPDX-License-Identifier: Apache-2.0 -->

# ADR 0026: Global Task 83 compiler configuration

Status: Accepted; implementation complete, verification pending for Global Task 83

Authority: Global Task 83 at `Arc.md:8038`:

> Implement a compiler configuration object for edition, target, optimization
> mode, output path, and diagnostics format.

## Decision

Represent the five compiler-selection fields as one immutable
`CompilerConfig`: edition, target, optimization mode, optional output path,
and diagnostics format. Validate non-empty edition/target values and the
Stage 0-supported optimization and diagnostic-format vocabularies. Preserve
the existing CLI commands while allowing configuration options before or after
the subcommand, and expose the normalized object in the version report.

The target field records intent and does not claim that the unavailable
x86-64 Linux/ELF assembler-linker path or native backend exists. Python is the
temporary Python Stage 0 bootstrap, the reference evaluator remains separate,
and Arc self-hosting remains a future requirement.

## Evidence

The implementation boundary is `compiler/stage0/arc0/config.py` and
`compiler/stage0/arc0/cli.py`. Dedicated acceptance coverage is
`tests/test_task_83_compiler_config.py`.
