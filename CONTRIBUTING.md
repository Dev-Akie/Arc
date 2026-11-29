# Contributing to Arc

## Change and pull-request workflow

Every language change and pull request must include:

1. A written semantic or syntax decision when the behavior is not already frozen.
2. Positive and negative tests at a public compiler seam.
3. Updated specification extracts and examples when user-visible behavior changes.
4. A progress entry in the Obsidian project note at `E:\Gpt Obsidian\Projects\Arc Programming Language\Project.md`.

Before requesting review, run the local bootstrap gates from the repository
root:

```text
python scripts/build_stage0.py --check
python -m unittest discover -s tests -v
python -m compileall -q compiler
git diff --check
```

The CI workflow repeats these commands and checks every valid example with
`check`, `ir`, and `fmt --check`, then confirms that every invalid fixture is
rejected. A review must name the exact task number, source artifact, tests,
and remaining limitations. A passing test never authorizes claims about
native code generation or self-hosting that the evidence does not support.

## Review and triage

- Reviewers check syntax/type-system authority, source spans and diagnostics,
  evaluator/compiler separation, task-number continuity, and the
  Python-bootstrap boundary.
- Triage labels distinguish `not_started`, `in_progress`, `implemented`,
  `verified`, `blocked`, `deferred`, and `superseded`. A roadmap row is not
  complete merely because the specification or a design note exists.
- Regressions in the lexer, parser, type checker, reference evaluator, IR
  verifier, or CLI block merge until a focused test and the complete suite
  pass.

## Release branching

The default development branch is `main`. Release work uses a short-lived
`release/<version>` branch cut from a green `main`; fixes are merged to
`main` first and then backported to the release branch with an evidence note.
Each release candidate must record the exact specification revision, global
task status, dependency register, test output, target/toolchain status, and
known blockers. No release may call Arc self-hosted until Part XL's
self-hosting gates pass.

Keep the Arc source language independent from the temporary Stage 0 implementation language. Do not implement Arc by translating user source into another high-level language.

Python 3.13.17 remains a temporary Stage 0 bootstrap only. It is not Arc's
permanent compiler implementation, a required Arc application runtime, or a
source-translation target.
