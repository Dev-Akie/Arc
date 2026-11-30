# Global Task 59 — compile-time and runtime error reporting

Status: `verified`

## Exact authoritative definition

Arc.md defines Task 59 as:

> Freeze compile-time errors versus runtime errors and their exit/reporting conventions.

## Frozen classification

Arc has three observable failure boundaries in the Stage 0 command line and
reference-evaluator pipeline. They must not be collapsed into one generic
failure or reported as a successful program result.

| Boundary | When it occurs | Structured API result | CLI exit/reporting |
| --- | --- | --- | --- |
| Source loading/invocation | The source path is missing, cannot be read, or is not valid Arc input bytes; or a source path is omitted | `read_source` adds a loader diagnostic; compilation/evaluation do not begin | Exit `2`; text diagnostic on `stderr`; JSON diagnostic array on `stdout` |
| Compile time | Lexing, parsing, semantic checking, or IR/lowering validation rejects the source before evaluation | `CompileResult.ok` is `False`; `run_source` returns `(result, None, None)` | Exit `1`; text diagnostics on `stderr`; JSON compile diagnostics on `stdout` |
| Runtime | Compilation succeeds and the reference evaluator encounters a defined `RuntimeFailure` | `CompileResult.ok` is `True`; `run_source` returns `(result, None, failure)` | Exit `1`; text runtime diagnostic on `stderr`; JSON runtime diagnostic array on `stderr` |

Source-loading codes include `ARC001` for a missing path, `ARC002` for a
missing file, `ARC003` for invalid UTF-8, `ARC004` for an unreadable file, and
`ARC005` for an unsupported bare-CR newline. Compile-time codes remain the
stable lexer/parser/semantic/IR diagnostic catalogue, for example `ARC324` for
an unknown name. Runtime codes are the stable `RuntimeFailure` catalogue, for
example `ARC423` for division by zero, `ARC417` for the bounded recursion
failure, `ARC440` for the evaluator step limit, and `ARC441`/`ARC442` for the
Task 58 input/output host boundaries.

## Text and JSON conventions

Text diagnostics use the stable shape:

```text
file.Arc:line:column: error ARC423: division by zero
    return 1 / 0;
               ^
```

When a source span exists, the text form includes the source location, source
line, caret, severity, code, and message. A JSON diagnostic is an array of
objects with `code`, `severity`, `message`, and, when available, `file` and
`range` fields. `--json` changes representation and the documented channel;
it does not change the diagnostic code or exit category.

Program output is independent of diagnostic output. `print` output produced
before a runtime failure remains on `stdout`; the runtime diagnostic stays on
`stderr`. This keeps a pipeline's data stream from being mixed with compiler or
runtime error records. Compile-time and source-loading JSON is emitted on
`stdout` because those commands have no program data stream; runtime JSON is
emitted on `stderr` even when the program already wrote normal output.

## Success and command-status rules

- `check`, `tokens`, `ast`, and successful `ir` operations return exit `0`.
- A successful `run` returns the integer returned by the exact `public int
  main()` contract. This is the program's status value, not an error-category
  remapping; the Task 38 contract remains authoritative.
- A compile-time or runtime diagnostic returns exit `1`.
- A missing/invalid source input or missing source path returns exit `2`.
- Stage 0 `build` returns exit `2` with a host-facing message because native
  code generation is not implemented; this is a bootstrap capability status,
  not a fabricated compile or runtime error.
- Argument-parser usage failures remain the host parser's exit-2 behavior and
  are outside the Arc source diagnostic catalogue.

The structured `run_source` API does not call `sys.exit`: it exposes
`CompileResult`, `EvaluationResult`, and `RuntimeFailure` separately. The
CLI is the boundary that maps those results to process exit/reporting
behavior. A runtime failure never becomes an `EvaluationResult` or a fabricated
success exit code, and a compile-time error never enters the evaluator.

## Worked examples

Compile-time failure:

```arc
public int main() { return missing; };
```

The checker emits `ARC324`; `run_source` returns a failed `CompileResult` and
no runtime failure; CLI text mode exits `1` with the error on `stderr`; and
`--json run` exits `1` with the diagnostic array on `stdout`.

Runtime failure:

```arc
public int main() {
    print("before");
    return 1 / 0;
};
```

Compilation succeeds, the evaluator raises `ARC423`, `run_source` returns the
runtime failure separately, and CLI `run` exits `1`. `before\n` remains on
`stdout`; text or JSON runtime diagnostics are on `stderr`.

Successful status:

```arc
public int main() { return 7; };
```

`check` exits `0`, while `run` exits `7` after successful reference-evaluator
execution. The returned `7` is not reported as a compiler or runtime error.

## Evidence matrix

| Requirement | Evidence | Verification |
| --- | --- | --- |
| Distinguish compile-time from runtime failures | `pipeline.py`, `diagnostics.py`, this record | `run_source` separation test |
| Freeze exit categories | `cli.py`, Task 38 runtime contract, this record | compile/runtime/source-load/return-code tests |
| Freeze text channels and source spans | `format_diagnostic`, `print_diagnostics`, `print_runtime_failure` | text CLI tests |
| Freeze JSON representation and channels | `Diagnostic.to_dict`, CLI `--json` branches | compile/runtime/source-load JSON tests |
| Preserve output/error stream separation | CLI run path and evaluator output stream | runtime test with output before `ARC423` |
| Preserve evaluator/compiler roles | `pipeline.py`, `evaluator.py`, bootstrap records | no native-compilation claim |

## Verification boundary

This record freezes the temporary Python Stage 0 front end and separate
reference evaluator's observable error boundary. It is not native compilation,
does not make Python Arc's permanent compiler implementation, and does not
claim evaluator/native equivalence or Arc self-hosting.

## Verification record

Task 59 is `verified` only after the focused implementation tests, integration
regressions, complete suite, audit generation, and clean-clone checks passed:

- `python -m unittest tests.test_task_59_error_reporting -q`: 6/6 passed.
- `python -m unittest tests.test_task_59_error_reporting tests.test_cli tests.test_source_loader tests.test_task_38_main_contract -q`: 20/20 passed in 2.603 seconds.
- `python -m unittest tests.test_roadmap_audit -q`: 4/4 passed in 103.004 seconds.
- `python -m unittest discover -s tests -q`: 299 tests passed with `OK` in 189.311 seconds.
- Unmodified `python scripts/generate_task_audit.py`: passed and emitted 770 individual records; Task 59 is `verified` in `docs/task-audit-1-770.json`.
- Independent `python scripts/check_contributor_reproduction.py --source .`: revision `e70bde3f74369dea621f451740e1980c65f61d3c`, 26 checks, `clean_git_clone=true`, `all_checks_passed=true`, and `clean_tree_after_checks=true`; its nested suite passed 299 tests with 2 expected skips in 20.918 seconds, and its generated audit emitted 770 records.
- `python scripts/check_documentation_links.py`: `checked=135 local_links=53 errors=0`.
- `python scripts/build_stage0.py --check`: passed with `native_output=false`.
- `python scripts/validate_toolchain_lock.py`: `lock_valid=true`; native status remains `blocked` on this Windows host.
- `python scripts/generate_project_board.py`: emitted 64 phases and 860 tasks.
- `git diff --check`: passed before this evidence record was committed; the final evidence commit is checked again after synchronization.

The evidence remains limited to the temporary Python Stage 0 front end and
separate reference evaluator. It does not claim native compilation, permanent
Python, evaluator/native equivalence, or Arc self-hosting.
