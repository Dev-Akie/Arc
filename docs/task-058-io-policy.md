# Global Task 58 — output and smallest input policy

Status: `verified`

## Exact authoritative definition

Arc.md defines Task 58 as:

> Freeze output and the smallest supported input API, including their error behavior.

## Frozen Stage 0 API

The Arc 0.1 Stage 0 subset exposes two built-in calls:

```arc
print(value);
string answer = input();
string named = input("name? ");
```

`print(value)` accepts exactly one value of any currently supported Arc type,
formats it using the evaluator's canonical display rules, writes the text, and
appends exactly one newline. It returns `void`. The reference evaluator always
captures the emitted text in `EvaluationResult.output`; the CLI additionally
writes it to its configured output stream.

`input()` accepts zero arguments and `input(string prompt)` accepts one string
argument. The prompt is passed to the host input provider without an implicit
newline, and the provider's returned string becomes the Arc `string` result.
The smallest supported provider contract is therefore a callable
`str -> str`; no line-editing, buffering, terminal-mode, stream-object, or
binary-input API is implied.

## Compile-time and runtime errors

The checker reports stable diagnostics for invalid built-in calls:

- `ARC337` — `print` does not have exactly one argument.
- `ARC338` — `input` has more than one argument.
- `ARC339` — the `input` prompt is not a string.

The temporary reference evaluator also keeps host failures deterministic:

- `ARC441` — the input provider raised an exception or returned a non-string
  value. The Arc program does not receive a fabricated value.
- `ARC442` — the configured output sink failed while writing or flushing.

The existing `ARC410` runtime arity guard remains as a defensive boundary if
an invalid call reaches evaluation despite the checker. The development CLI
renders runtime diagnostics to standard error and exits nonzero; detailed
compile-time/runtime reporting conventions remain part of Task 59.

## Worked behavior

For:

```arc
public int main() {
    print(true);
    string answer = input("name? ");
    print(answer);
    return answer.length;
};
```

an input provider returning `Arc` receives the exact prompt `name? ` and the
captured output is:

```text
true
Arc
```

with exit code `3`. A provider that raises EOF or returns an integer produces
`ARC441`; a broken configured output sink produces `ARC442`.

## Evidence matrix

| Requirement | Evidence | Verification |
| --- | --- | --- |
| Freeze `print(value)` and newline behavior | `evaluator.py`, `semantics.py`, `type-system.md` | valid output test |
| Freeze `input([string prompt])` and prompt behavior | `evaluator.py`, `semantics.py`, `pipeline.py` | valid prompt/provider test |
| Freeze compile-time arity/type errors | `semantics.py` and this record | `ARC337`/`ARC338`/`ARC339` matrix |
| Freeze input/output host-failure behavior | `evaluator.py` and this record | `ARC441`/`ARC442` negative tests |
| Preserve compiler/evaluator boundary | typed IR built-ins, separate evaluator, Stage 0 records | no native-compilation claim |

## Verification boundary

The verified implementation is the temporary Python Stage 0 front end and
separate reference evaluator. This policy does not claim native I/O, permanent
Python, evaluator/native equivalence, or Arc self-hosting; it is not native
compilation.

## Verification record

Task 58 is `verified` only after the implementation, focused tests, complete
suite, audit generation, and clean-clone checks passed:

- `python -m unittest tests.test_task_58_io_policy -q`: 5/5 passed.
- `python -m unittest tests.test_task_58_io_policy tests.test_compiler tests.test_ir -q`: 27/27 passed in 0.314 seconds.
- `python -m unittest tests.test_roadmap_audit -q`: 4/4 passed in 72.738 seconds.
- `python -m unittest discover -s tests -q`: 293 tests passed, 2 expected skips, `OK`, in 153.120 seconds.
- Final evidence-commit rerun on `38a4b5d`: `python -m unittest discover -s tests -q` passed 293 tests with 2 expected skips and `OK` in 152.378 seconds.
- Unmodified `python scripts/generate_task_audit.py`: passed and emitted 770 individual records; Task 58 is `verified` in `docs/task-audit-1-770.json`.
- Independent `python scripts/check_contributor_reproduction.py --source .`: revision `b84a30ece1609d490f171a055fa6f5dd1418ff43`, 26 checks, `clean_git_clone=true`, `all_checks_passed=true`, and `clean_tree_after_checks=true`; its nested suite passed 293 tests with 2 expected skips in 17.290 seconds.
- `python scripts/check_documentation_links.py`: `checked=134 local_links=53 errors=0`.
- `python scripts/build_stage0.py --check`: passed with `native_output=false`.
- `python scripts/validate_toolchain_lock.py`: `lock_valid=true`; native status remains `blocked` on this Windows host.
- `python scripts/generate_project_board.py`: emitted 64 phases and 860 tasks.
- `git diff --check`: passed.

The evidence covers the temporary Python Stage 0/reference-evaluator boundary
only. No native compilation, permanent Python, evaluator/native equivalence,
or self-hosting claim is made.
