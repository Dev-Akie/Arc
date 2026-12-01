# Global Task 66 — runtime semantics

Status: `verified`

## Exact authoritative definition

Arc.md defines Global Task 66 at `Arc.md:8012` as:

> Write `spec/runtime-semantics.md` with startup, output, exit status, and runtime failure behavior.

## Completed contract

The normative Task 66 section in `spec/runtime-semantics.md` now freezes the
observable Arc 0.1 runtime boundary:

- startup loads one source, completes lexing/parsing/type checking, initializes
  top-level declarations in source order, and calls `public int main()` once
  with no arguments;
- `print(value)` emits canonical text plus one newline, captures successful
  output in `EvaluationResult.output`, and mirrors it to a configured output
  stream/stdout; output-sink failures use `ARC442` and runtime diagnostics are
  kept on stderr;
- a successful `check` returns `0`, a successful `run` propagates the integer
  returned by `main`, source-loading failures return `2`, compile-time and
  runtime diagnostics return `1`, and Stage 0 `build` remains unavailable with
  exit `2`;
- runtime failures remain structured `RuntimeFailure` values with stable codes
  and source spans, do not become an `EvaluationResult`, preserve output
  already emitted, and are rendered by the CLI on stderr (JSON included);
- the contract is normative but bounded to the temporary Python Stage 0 and
  separate reference evaluator. Python remains only the temporary Stage 0
  bootstrap. It is not native compilation, does not make Python permanent,
  and does not claim evaluator/native equivalence or self-hosting.

The existing Task 38, 57, 58, and 59 records remain preserved in the runtime
specification as more specialized historical contracts. Task 66 consolidates
their startup, I/O, status, and failure observations without changing them.

## Worked examples

Successful startup, output, and status:

```arc
public int main() {
    print("started");
    return 17;
};
```

The reference result contains `output == "started\n"` and
`exit_code == 17`; a configured host output stream receives the same text.

Runtime failure after output:

```arc
public int main() {
    print("before");
    return 1 / 0;
};
```

Compilation succeeds, the evaluator returns `RuntimeFailure(code="ARC423")`
instead of an `EvaluationResult`, prior output remains `before\n`, and the CLI
returns exit `1` with the diagnostic on stderr.

## Evidence matrix

| Requirement | Evidence | Verification |
| --- | --- | --- |
| Startup | Task 66 section of `spec/runtime-semantics.md`, `pipeline.py`, `evaluator.py`, and the exact `main` contract | successful `run_source` startup/status test and Task 38 regressions |
| Output | Task 66 section, evaluator output buffer/stream handling, and Task 58 I/O contract | output capture/stream test and CLI runtime-output test |
| Exit status | Task 66 section, `EvaluationResult.exit_code`, and `cli.py` status mapping | successful run and runtime-failure CLI tests |
| Runtime failure | `RuntimeFailure`, stable `ARC423` code/source span, pipeline tuple separation, and CLI diagnostic mapping | structured failure and stderr/status tests |
| Architecture boundary | explicit temporary Stage 0/reference-evaluator language in this record and spec | record/spec assertions; no native-compilation claim |

## Test-first record

`tests/test_task_66_runtime_semantics.py` was added before this dedicated
record was complete. The first focused run intentionally failed its
authoritative-record assertion because `docs/task-066-runtime-semantics.md`
did not yet exist; the three behavioral tests passed against the existing
Stage 0 pipeline. The completed record/spec and the corrected test suite are
the evidence for the remaining documentation gate.

## Verification record

Task 66 verification record:

- `python -m unittest tests.test_task_66_runtime_semantics -q`: 4/4 passed in
  0.163 seconds after the test-first red run.
- Task 66 plus Task 38/57/58/59, CLI, compiler, and IR regressions:
  50/50 passed in 2.817 seconds.
- `python -m unittest discover -s tests -q`: 327 tests passed with `OK` and
  2 expected skips in 231.865 seconds.
- `python -m unittest tests.test_roadmap_audit -q`: 4/4 passed in
  114.121 seconds.
- Staged audit generation emitted 770 individual records and classified Task
  66 as `verified`; the normal generator self-reproduction is rerun from the
  committed state after synchronization.
- Documentation links: `checked=143 local_links=53 errors=0`.
- Stage 0 check: `bootstrap_compiler`, `native_output=false`.
- Toolchain validation: `lock_valid=true`; native status `blocked` because
  this Windows host has no verified x86-64 Linux/ELF assembler-linker path.
- Project board generation: 64 phases and 860 task cards.
- `git diff --check`: passed.

Independent clean-clone reproduction against synchronized revision
`403d020073026d20dfcf1bfbc6e0a7492bd51495`: all 26 checks passed with
`clean_git_clone=true`, `all_checks_passed=true`, and
`clean_tree_after_checks=true`; the nested suite passed 327 tests with 2
expected skips in 28.110 seconds. The clone also verified documentation links
`checked=143 local_links=53 errors=0`, 770 generated audit records, Stage 0
`bootstrap_compiler`/`native_output=false`, and locked native toolchain status
`blocked`.

The final evidence-record commit follows this clean-clone reproduction and
contains only synchronized Task 66 records; the implementation and verification
result are preserved unchanged.

## Honest limits

This task freezes the observable Stage 0/reference-evaluator contract. It does
not implement a native runtime, operating-system startup ABI, native output
stream, permanent Python removal, evaluator/native equivalence, or an
Arc-written/self-hosted compiler.
