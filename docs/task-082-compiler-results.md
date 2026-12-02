<!-- SPDX-License-Identifier: Apache-2.0 -->

# Global Task 82 — compiler result and error contracts

Status: implemented_not_verified

## Exact authoritative definition

`Arc.md:8037` defines Global Task 82 as:

> Implement internal compiler result/error types; avoid uncontrolled process
> termination for ordinary source errors.

The exact requirement is: Implement internal compiler result/error types; avoid
uncontrolled process termination for ordinary source errors.

## Existing implementation boundary

The preserved Stage 0 pipeline already separates `CompileResult`,
`RuntimeFailure`, and `EvaluationResult`, and `run_source` does not call
`sys.exit`. Task 82 formalizes that seam with first-class internal
`CompilerResult` and `CompilerError` values while keeping the existing
`compile_source`/`run_source` compatibility surface and the CLI as the only
host-process exit-status boundary.

Python remains only the temporary Stage 0 bootstrap. The reference evaluator
remains separate from native compiler output, and this result/error contract
does not claim Arc self-hosting.

## Verification plan

`tests/test_task_82_compiler_results.py` must pass before promotion. The
complete suite, normal generated audit, roadmap-audit suite, documentation
links, project-board validation, toolchain validation, clean public-clone
reproduction, and `git diff --check` must also pass.
