<!-- SPDX-License-Identifier: Apache-2.0 -->

# Contributing to Arc

Arc-owned repository content is distributed under the Apache License, Version
2.0. Read [`LICENSE`](LICENSE), [`NOTICE`](NOTICE), and
[`docs/third-party-notices.md`](docs/third-party-notices.md) before copying,
modifying, or redistributing repository content. Third-party tools and future
bundled dependencies retain their own upstream terms.

## Change and pull-request workflow

Every language change and pull request must include:

1. A written semantic or syntax decision when the behavior is not already frozen.
2. Positive and negative tests at a public compiler seam.
3. Updated specification extracts and examples when user-visible behavior changes.
4. A progress entry in the Obsidian project note at `E:\Gpt Obsidian\Projects\Arc Programming Language\Project.md`.
5. The exact global task number and the narrowest honest status: verified,
   implemented but not verified, partially implemented, blocked, deferred, or
   completed out of sequence.

For changes to governance or project policy, update the relevant decision
record and link it from the change. Do not silently change the authoritative
syntax, type-system, semantics, license, Python-bootstrap, evaluator, or
self-hosting boundaries.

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

Reviewers should also confirm that new files carry the appropriate
`SPDX-License-Identifier: Apache-2.0` when they are Arc-owned source files,
that third-party notices are preserved, and that no author or copyright owner
is invented. Do not add a third-party dependency without recording its source,
version, license, notice, and removal or ownership boundary.

## Community standards

Participation is governed by the Arc [Code of Conduct](CODE_OF_CONDUCT.md).
Security reports follow [`SECURITY.md`](SECURITY.md), and ordinary project
questions follow [`SUPPORT.md`](SUPPORT.md). Do not put private vulnerability
details in a public issue or pull request. Use the repository's issue templates
for bug reports and feature requests, and follow the [pull-request
template](.github/pull_request_template.md).
Release history is recorded in [`CHANGELOG.md`](CHANGELOG.md), and release
tags follow [`docs/release-tagging-policy.md`](docs/release-tagging-policy.md).
The current branch-protection and code-owner blocker is recorded in
[`docs/task-025-governance-configuration.md`](docs/task-025-governance-configuration.md);
do not infer hosted enforcement from local policy files.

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
