<!-- SPDX-License-Identifier: Apache-2.0 -->

# ADR 0029: Global Task 86 clean-checkout Stage 0 build test

Status: Accepted for implementation; Global Task 86 implemented but not yet verified

Authority: Global Task 86 at `Arc.md:8041`:

> Add a clean-checkout build test for the Stage 0 executable.

## Decision

Add `scripts/check_clean_checkout_stage0.py` as a focused Git clean-checkout
build gate. The gate supports the contributor-facing remote clone and a local
source-repository mode for deterministic tests. From the isolated checkout it
validates the deterministic Stage 0 manifest twice, invokes the declared
`python -m compiler.stage0.arc0 version` entry point, checks a valid Arc
example, and requires clean Git status before and after the checks.

The current Stage 0 executable is the temporary Python entry point declared by
the Task 77 project boundary. The clean-checkout test must not be described as
native compilation. The reference evaluator remains separate from
compiler/native compilation and remains a separate semantic oracle. Python
remains temporary, native output is not claimed, and Arc
self-hosting remains a future requirement.

## Evidence

- `scripts/check_clean_checkout_stage0.py`
- `tests/test_task_86_clean_checkout.py`
- `docs/task-086-clean-checkout-build.md`
- `scripts/build_stage0.py`
- `compiler/stage0/arc0/__main__.py`

The test-first red run failed before the record, ADR, and gate existed. The
focused gate passes 2/2; the complete local suite passes 416 tests in 455.687
seconds; the roadmap/audit gate passes 6/6; and the clean-checkout implementation
passes locally. The synchronized implementation commit, push, and public
remote-clone evidence remain pending, so Task 86 is not yet verified.
