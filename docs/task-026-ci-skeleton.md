<!-- SPDX-License-Identifier: Apache-2.0 -->

# Global Task 26 — continuous-integration skeleton

## Authoritative requirement

> 26. Create a continuous-integration skeleton that checks formatting,
> documentation links, repository structure, and later compiler tests.

This is the exact Global Task 26 definition from `Arc.md`. The task is an
integration and verification milestone; it does not claim that the bootstrap
Python implementation is permanent, that the reference evaluator is a native
compiler, or that Arc is self-hosting.

## Requirement-to-gate map

| Requirement | Repository gate | Evidence boundary |
|---|---|---|
| Formatting | `git diff --check` and `fmt --check` over every valid `.Arc` example | The formatter gate checks tracked text and the implemented Stage 0 examples; it is not a full Arc 0.1 formatting specification. |
| Documentation links | `scripts/check_documentation_links.py` | The checker validates repository-local Markdown destinations without making network availability a build prerequisite. External URLs remain outside this offline gate. |
| Repository structure | `python -m unittest tests.test_repository_layout -v` | The gate verifies the canonical Section 196 directories and their README records. |
| Later compiler tests | deterministic Stage 0 manifest, `compileall`, full `unittest` suite, valid-example `check`/`ir`/`fmt --check`, and invalid-fixture rejection | These are the current bootstrap compiler/evaluator/IR seams. They do not claim native output. |

## Workflow

The authoritative workflow is
`.github/workflows/arc-bootstrap.yml`. It runs on pushes and pull requests
on `ubuntu-latest` and performs the following sequence:

1. check out the repository and install the declared Python 3.13 bootstrap;
2. run `git diff --check`;
3. check repository-local Markdown links;
4. check the canonical repository structure;
5. validate the deterministic Stage 0 manifest;
6. byte-compile the bootstrap source;
7. run the complete unit and integration suite;
8. check and lower valid Arc examples and require formatter idempotence; and
9. reject invalid Arc fixtures that the checker must not accept.

The test suite also asserts that the workflow retains each of these public
commands, so a future workflow edit cannot silently remove a required gate.

## Cross-platform verification boundary

Task 18 pins the selected Windows host's installed bootstrap executables and
must continue to verify those paths on Windows. GitHub's Ubuntu runner cannot
truthfully assert that Windows paths exist. The physical executable-existence
test therefore runs on the selected Windows host and is explicitly skipped on
other hosts; the cross-platform CI still verifies the lock schema, versions,
roles, unavailable Linux/ELF target declaration, and native-backend blocker.
This is a platform-aware test boundary, not a relaxation of Task 18's Windows
evidence.

## Initial hosted failure and correction

The first hosted run for Task 25's pushed state reached the complete suite but
failed on three host-specific checks: clean-copy reproducibility, the audit
generator prerequisite gate, and Windows-pinned executable existence. The
public job log is preserved at
<https://github.com/Dev-Akie/Arc/actions/runs/46252378458/job/141313307105>.
The workflow and repository gates before the complete suite passed. The
cross-platform Task 18 boundary above removes the false Ubuntu assumption;
the next hosted run then passed the documentation, structure, manifest,
byte-compilation, and complete-suite gates but exposed a second formatting
defect: the formatter dropped the leading SPDX comment from
`examples/control_flow/Main.Arc`. The public job log for that run is
<https://github.com/Dev-Akie/Arc/actions/runs/46253167866/job/141315771747>.
`compiler/stage0/arc0/formatter.py` now preserves leading SPDX headers and
`tests/test_task_26_ci_skeleton.py` locks that behavior down. At that point,
the final Task 26 status still had to wait for a green hosted run of this
formatter correction; the successful run is recorded below.

## Status and preserved architecture

The corrected workflow completed successfully on GitHub in run
<https://github.com/Dev-Akie/Arc/actions/runs/46253632805>, job `stage0`, for
implementation commit `5bc4d05`; the final evidence/status commit `29108d1`
also completed successfully in run
<https://github.com/Dev-Akie/Arc/actions/runs/46254155276>, job `stage0`. Its
focused Task 26/compiler slice passed 14 tests locally;
the complete local suite passed 142 tests, the documentation checker reported
89 Markdown files and 51 local links with zero errors, the deterministic Stage
0 manifest check passed, the toolchain lock validator reported
`lock_valid=true` with native status `blocked`, and `git diff --check` passed.
Current status: `verified`. The reference evaluator
remains a separate semantic oracle. Python remains only the temporary Stage 0
bootstrap, and no native-compilation, permanent-Python, or self-hosting claim
is made by this task.
