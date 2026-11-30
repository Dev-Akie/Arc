# Global Task 60 — source-module boundary policy

Status: `verified`

## Exact authoritative definition

Arc.md defines Task 60 as:

> Freeze source module boundaries and whether multiple source files are accepted in 0.1.

## Frozen Arc 0.1 decision

Arc 0.1 accepts exactly one source file per compiler or evaluator invocation.
That file is a single compilation unit with one source identity, one source buffer,
and one front-end pipeline. Multiple source files are not accepted by the 0.1
command-line interface and do not form an implicit module graph.

The boundary is deliberately narrow:

| Surface | Arc 0.1 policy |
| --- | --- |
| `arc-seed check`, `tokens`, `ast`, `ir`, `run`, and `fmt` | One source-path argument per invocation. |
| `compile_source(text, path)` | One in-memory source string and one source identity per call. |
| `run_source(text, path)` | One compiled source unit passed to the separate reference evaluator. |
| Source loading | `load_source_file(path)` loads and validates one file; it does not discover siblings. |
| Imports and exports | No cross-file import/export or module-resolution semantics are part of Arc 0.1. |
| Linking/build graph | No multi-file symbol graph, package manifest, project build graph, or cross-file link step is implied. |

The singular command-line positional argument is an enforcement boundary, not
an invitation to concatenate files. Supplying a second source path is an
argument/invocation error (the host argument parser exits `2`); it does not
silently choose one file, concatenate the files, or infer a module name. A
source that attempts unsupported import syntax is rejected by the current
front end rather than being given fabricated cross-file behavior.

## Why this is the 0.1 boundary

The current Stage 0 pipeline is intentionally source-unit oriented:

```text
one path ──load──> one SourceFile ──lex/parse/check──> one CompileResult
                                                     │
                                                     ├──> one typed IR unit
                                                     └──> separate reference evaluator
```

Keeping one source unit makes the initial diagnostic spans, formatter input,
AST/IR output, evaluator behavior, and `public int main()` entry-point
contract deterministic. It also prevents a local file named `Helper.Arc` from
silently changing the meaning of `Main.Arc` merely because both happen to be
near one another on disk.

This policy does not say that Arc can never have modules. Arc.md Phase N owns
the later multi-file project feature set: import syntax and module naming,
local module imports, exports and visibility, package manifests, dependency
resolution, deterministic builds, and multi-module examples. The relevant
future tasks begin at Task 241; those tasks must define the module graph and
link/build semantics before the boundary is widened.

## Practical examples

### Accepted: one source file

```text
arc-seed check examples/hello/Main.Arc
arc-seed run examples/hello/Main.Arc
```

Each invocation loads and checks exactly `Main.Arc`. The second command runs
that same one-unit program in the separate reference evaluator; it is not a
native build and it does not link a hidden library or sibling source file.

The structured Stage 0 API has the same boundary:

```python
compile_source(text, "Main.Arc")
run_source(text, "Main.Arc")
```

Each call receives one text buffer and one path identity. A caller that needs
to process two files must make two independent calls; Arc 0.1 provides no
contract for combining their declarations or resolving names between them.

### Rejected: two source paths

```text
arc-seed check Main.Arc Helper.Arc
```

This is rejected as an invocation error with exit `2`. The CLI does not pick
`Main.Arc`, merge the files, or treat `Helper.Arc` as an imported module.

### Rejected: implicit import semantics

```arc
import Helper;
public int main() { return 0; };
```

The Stage 0 front end reports a compile-time diagnostic for unsupported syntax.
It does not search for `Helper.Arc`, infer a package root, or claim that a
multi-file program was compiled.

## Relationship to the existing contracts

- Task 32's source-loader policy remains authoritative for encoding, BOM, and
  newline validation of the one selected file.
- Task 38's `public int main()` contract applies to the one compilation unit;
  no second file can contribute an unrecorded entry point.
- Task 50's scope policy is single-unit scope policy. Imports and cross-module
  visibility remain later work.
- Task 59's source-loading/invocation exit `2` rule covers missing paths and
  extra positional arguments; compile-time rejection of a selected file
  remains exit `1`.
- The Python implementation remains only the temporary Stage 0 bootstrap.
  The evaluator remains a separate semantic reference, not native
  compilation, and this task makes no self-hosting claim.

## Evidence matrix

| Requirement | Evidence | Verification |
| --- | --- | --- |
| Freeze the exact source-unit boundary | This record and `spec/source-module-policy.md` | Exact-definition and coverage test |
| Decide whether multiple source files are accepted in 0.1 | One-path CLI parser and one-source pipeline APIs | Single-path success and second-path exit-2 test |
| Prevent accidental cross-file semantics | No module graph/import resolution in Stage 0; unsupported import is diagnosed | Unsupported-import negative test |
| Preserve source identity and diagnostics | `SourceFile`, `compile_source`, `run_source`, and loader contract | One-unit identity/evaluator test |
| Keep future work correctly sequenced | Arc.md Phase N Tasks 241–256 owns multi-file projects | Roadmap and documentation-link checks |
| Preserve architecture boundaries | Stage 0 and separate evaluator language in this record | Focused record assertions; no native/self-hosting claim |

## Verification boundary

This policy is verified against the temporary Python Stage 0 front end and the
separate reference evaluator only. It is not native compilation, does not make
Python Arc's permanent compiler implementation, and does not establish
evaluator/native equivalence or self-hosting.

## Verification record

Task 60 is `verified` after the focused tests, complete regression suite,
audit generation, documentation checks, toolchain checks, clean-clone
reproduction, synchronized project records, and Git commit pass:

- `python -m unittest tests.test_task_60_source_module_policy -q`: 4/4 passed.
- `python -m unittest tests.test_task_60_source_module_policy tests.test_cli tests.test_source_loader -q`: 14/14 passed in 1.551 seconds.
- `python -m unittest discover -s tests -q`: 303 tests passed with `OK` in 192.625 seconds.
- `python scripts/generate_task_audit.py`: passed and emitted 770 individual records; Task 60 is `verified` in `docs/task-audit-1-770.json`.
- `python -m unittest tests.test_roadmap_audit -q`: 4/4 passed in 90.644 seconds.
- Independent `python scripts/check_contributor_reproduction.py --source .`:
  revision `bbf87bfb798e034eb67690f7f8859e377f61fe80`, 26 checks,
  `clean_git_clone=true`, `all_checks_passed=true`, and
  `clean_tree_after_checks=true`; its nested suite passed 303 tests with 2
  expected skips in 23.082 seconds and its audit generation emitted 770
  records.
- `python scripts/check_documentation_links.py`: `checked=137 local_links=53 errors=0`.
- `python scripts/build_stage0.py --check`: passed with `native_output=false`.
- `python scripts/validate_toolchain_lock.py`: `lock_valid=true`; native status remains `blocked` on this Windows host.
- `python scripts/generate_project_board.py`: emitted 64 phases and 860 tasks.
- `git diff --check`: passed.

Implementation/evidence commit: `bbf87bfb798e034eb67690f7f8859e377f61fe80`
(`feat: freeze task 60 source module boundary`). The verification remains
bounded to the temporary Python Stage 0 one-source front end and separate
reference evaluator; it is not native compilation,
permanent Python, evaluator/native equivalence, or self-hosting.

