# Global Task 30 — contributor reproduction

## Authoritative requirement

> Verify that a new contributor can clone the repository and reproduce all
> currently available checks without hidden local files.

Source: `Arc.md:7956`.

Exact definition: Verify that a new contributor can clone the repository and reproduce all currently available checks without hidden local files.

## Scope and public seam

The public verification seam is `scripts/check_contributor_reproduction.py`.
It performs a real `git clone` into an isolated temporary directory, starts
with a clean tracked tree, and executes the repository's currently available
checks from that clone. The `--source` mode clones a temporary local Git
fixture for deterministic tests; the default mode clones the configured
authoritative `origin` URL and is the contributor-facing procedure.

This task verifies the repository/bootstrap gates that exist today. It does
not claim native Arc executable generation, a permanent Python compiler, a
reference-evaluator/native equivalence proof, or Arc self-hosting.

## Contributor prerequisites

- Git with clone support.
- Python 3.13 or newer; the declared Stage 0 bootstrap is Python 3.13.17.
- Network access only for the initial public clone and any normal Git hosting
  operation; the checks themselves do not download compiler dependencies.
- No private files, IDE state, generated cache, local credential, or ignored
  workspace file is required.

## Reproduction command

From a fresh checkout of the public repository:

```text
python scripts/check_contributor_reproduction.py
```

The command defaults to the configured `origin` and the `main` branch. It
creates a temporary clone, runs the checks, emits a JSON report, and removes
the temporary directory on exit. A local-git-clone form is available for
tests and CI diagnostics:

Authoritative public origin: `https://github.com/Dev-Akie/Arc.git`.

```text
python scripts/check_contributor_reproduction.py --source path\to\a\git\repository
```

## Checks covered

The gate runs all currently available repository checks from the clean clone:

1. Required tracked contributor files and a clean initial tree.
2. `git diff --check`.
3. Markdown documentation-link validation.
4. Canonical repository-layout tests.
5. Deterministic Stage 0 manifest validation.
6. Python byte compilation of the bootstrap compiler.
7. Bootstrap toolchain-lock validation, including the honest native-target
   blocker status.
8. The complete unit/integration suite.
9. The existing clean-build/reproducibility check.
10. Generation of the individual Tasks 1–770 audit and the 64-phase,
    860-task repository-controlled project board.
11. Focused lexer and parser/AST contracts, including Global Task 107
    assignment parsing, Task 108 function-call/argument parsing, and Task 109
    variable/constant declaration parsing.
12. Every valid example's `check`, `ir`, and `fmt --check` command.
13. Rejection of every invalid fixture.
14. A final clean-tree check after all generators and checks finish.

The final tree check is the hidden-local-file guard: a newly cloned copy has
no untracked project input, and the checks do not depend on ignored local
files. Temporary output and Python caches are outside the clone or ignored
and are never used as inputs.

## Verification evidence

The first test-first run was intentionally red because the Task 30 record and
clean-clone gate did not yet exist. The implementation adds
`scripts/check_contributor_reproduction.py` and
`tests/test_task_30_contributor_reproduction.py`; the focused test exercises a
temporary Git repository and invokes the public gate through a real local Git
clone.

The authoritative public clone was then verified at
`https://github.com/Dev-Akie/Arc.git`, branch `main`, revision
`98b44f347851e1c290f8dd7efb3a2e89f6522e4b`. The persisted report is
`docs/task-030-contributor-reproduction-report.json`; it records
`remote_git_clone`, an empty hidden-local-file set, all checks passing, and a
clean post-check tree. The remote clone ran the complete 159-test suite,
documentation links (`checked=98 local_links=51 errors=0`), the deterministic
Stage 0 check, toolchain-lock validation (`lock_valid=true`, native status
`blocked`), clean-build reproducibility, audit generation with 770 records,
all valid examples, all five invalid fixtures, and `git diff --check`.

GitHub independently verified the final evidence commit `ab79637` with
workflow run `46258963445` (`Arc bootstrap checks`, `stage0`, completed with
success). The hosted result is CI evidence for the repository/bootstrap gate;
it does not change the documented native-target, permanent-Python, evaluator,
or self-hosting boundaries.

Status: `verified`.
