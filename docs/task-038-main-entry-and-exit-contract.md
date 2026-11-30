# Global Task 38 — `main` entry point and process exit code

Freeze the exact `main` entry-point signature and the process exit-code contract.

Status: `verified`

Authoritative definition: `Arc.md:7975`

> Freeze the exact `main` entry-point signature and the process exit-code
> contract.

## Frozen contract

The only Arc 0.1 program entry point is:

```arc
public int main() {
    return 0;
};
```

The signature is exact: `main` has no parameters.

| Element | Frozen rule |
| --- | --- |
| Name | `main` |
| Visibility | `public` |
| Return type | `int` |
| Parameters | none |
| Invocation | called once by the program startup path with no arguments |
| Result | the returned `int` becomes the process exit code |

Exit code `0` is the conventional success result. A nonzero integer is
returned to the host process as a program-defined failure or status value.
The contract does not assign a universal meaning to each nonzero value; later
runtime and platform work must preserve the integer result at the target ABI.

## Required diagnostics

The Stage 0 checker rejects these contract violations:

| Violation | Diagnostic |
| --- | --- |
| no `main` function | `ARC303` |
| non-public `main` | `ARC304` |
| parameters on `main` | `ARC305` |
| return type other than `int` | `ARC306` |

These checks are source/compiler checks. A runtime failure is distinct from a
valid `main` result: runtime failures use the existing stable runtime error
codes and do not silently become a fabricated success exit code.

## Reference-evaluator boundary

The current implementation is the temporary Python Stage 0 bootstrap. Its
reference evaluator calls `main()` with no arguments and exposes the returned
integer as `EvaluationResult.exit_code`. The `arc-seed run` command propagates
that value through its host-process return status. This verifies the semantic
contract against the reference evaluator only; it is not native compilation,
does not make Python Arc's permanent compiler implementation, and does not
claim evaluator/native equivalence or self-hosting.

## Evidence matrix

| Requirement | Evidence |
| --- | --- |
| Exact signature | `compiler/stage0/arc0/semantics.py` enforces public visibility, zero parameters, and `int` return type; `tests/test_task_38_main_contract.py` covers positive and negative variants. |
| Exit-code conversion | `compiler/stage0/arc0/evaluator.py` returns `EvaluationResult.exit_code`; `compiler/stage0/arc0/cli.py` returns the evaluator result for `run`; focused tests verify values 17 and 19. |
| Normative specification | `spec/runtime-semantics.md` records the exact signature, invocation, result, and stable diagnostics. |
| Separate implementation roles | The record and runtime specification explicitly identify the evaluator as a semantic oracle and preserve the future native/self-hosted boundary. |

## Verification record

Test-first verification added `tests/test_task_38_main_contract.py` before this
record existed. The initial red run passed the existing implementation checks
but failed the missing-record assertion (`Ran 4 tests`, `FAILED (failures=1)`).
After the record and normative runtime-spec update, the focused suite passes
all 4 tests. The existing compiler and CLI tests remain part of the regression
suite. Task 38 is verified because the exact contract has source evidence,
normative specification, positive/negative checker tests, evaluator exit-code
tests, and a CLI process-status test.
