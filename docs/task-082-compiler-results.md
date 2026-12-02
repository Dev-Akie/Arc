<!-- SPDX-License-Identifier: Apache-2.0 -->

# Global Task 82 — compiler result and error contracts

Status: verified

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

## Verification evidence

- Implementation commit: `b77f95b8059d63cc037a54f55ca3b3a6f02603bb`
  (`feat: implement task 82 compiler results`), pushed to
  `https://github.com/Dev-Akie/Arc.git` on `main`.
- Focused Task 82 acceptance suite: 4/4 passed.
- Compiler/runtime compatibility slice: 24/24 passed.
- Roadmap and project-board gate: 9/9 passed; the generated audit contains
  770 individual records and the board contains 64 phases and 860 tasks.
- Documentation links: `checked=171 local_links=53 errors=0`.
- Toolchain lock: `lock_valid=true`, bootstrap Python `3.13.17`, pinned host
  tools; native status remains honestly `blocked` on this Windows host because
  no verified x86-64 Linux/ELF assembler-linker path is available.
- Python byte-compilation and `git diff --check` passed.
- Complete local suite: 398 tests in 400.948 seconds, `OK`.
- Final public clean-clone reproduction at verified revision
  `9fb28e2e90c1661740b3c1901446f6ae460470a5` reported
  `clone_mode=remote_git_clone`, `all_checks_passed=true`, 126/126 checks,
  no failed checks, `clean_git_clone=true`, and
  `clean_tree_after_checks=true`. Its complete-suite check passed 398 tests in
  45.328 seconds with two expected skips; its generated-audit check emitted
  770 records; and its documentation-link check passed
  `checked=171 local_links=53 errors=0`.

Task 82 verifies the Stage 0 compiler result/error boundary only. Python
remains temporary, the reference evaluator remains separate, native output is
not claimed, and Arc self-hosting remains incomplete.
