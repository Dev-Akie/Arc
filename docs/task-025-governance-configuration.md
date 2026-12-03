<!-- SPDX-License-Identifier: Apache-2.0 -->

# Global Task 25 — governance configuration

## Authoritative requirement

> Configure branch protection, pull-request review, code ownership, issue
> templates, and release tagging policy.

This is the exact Global Task 25 definition from `Arc.md`. The task is now
verified against both repository-controlled artifacts and the authorized
`Dev-Akie/Arc` hosted settings. The hosted evidence below records what GitHub
actually showed; it does not infer settings from local policy files.

## Repository and authorization evidence

- Repository: `Dev-Akie/Arc`
- URL: <https://github.com/Dev-Akie/Arc>
- Visibility: public
- Owner: `Dev-Akie`; the repository page identifies the signed-in account as
  the owner and says it is not an organization member.
- Default branch: `main`
- Authorized maintainer and code-owner identity: `@Dev-Akie`
- Local remote: `origin https://github.com/Dev-Akie/Arc.git` for fetch and push.
- The initial push preserved the existing local history. Git reported
  `main -> main`; after the `CODEOWNERS` commit, local `HEAD` and
  `origin/main` both resolved to `d4812034c048b9c4a906f306e51d75cfd8f1ca6f`
  with `git rev-list --left-right --count main...origin/main` equal to `0 0`.
- The final Task 25 evidence commit
  `a71327bef7a3696fb3cadc9a42992bea19b06fa4` was pushed without rewriting
  history. The final local `main` and `origin/main` both resolve to that SHA
  with divergence `0 0`.
- The unrelated `Dev-Akie/CITE-Track` project was not used as Arc's
  destination and was not modified by this Task 25 operation.

## Repository-controlled governance artifacts

The required local configuration is present and pushed to `main`:

- `.github/pull_request_template.md` requires the global task number, decision
  record, positive and negative tests, full test suite, `git diff --check`,
  project-record updates, and explicit Python/reference-evaluator/self-hosting
  boundaries.
- `.github/ISSUE_TEMPLATE/bug_report.md` and `feature_request.md` contain
  GitHub-compatible YAML front matter and collect description, reproduction,
  expected behavior, observed behavior, task boundary, compatibility, and
  verification evidence.
- `.github/ISSUE_TEMPLATE/config.yml` disables blank issues and declares no
  invented support contact.
- `.github/CODEOWNERS` contains the authoritative Arc-owned rule `* @Dev-Akie`.
  The identity was supplied by the user and is also active in the hosted
  branch rule's code-owner review requirement.
- [`release-tagging-policy.md`](release-tagging-policy.md) defines annotated
  `v<major>.<minor>.<patch>` tags, release-commit and changelog evidence, and
  immutable/no-deletion release behavior.

## Independently observed hosted branch protection

GitHub's branch settings page reported **“Branch protection rule created.”**
The rule pattern is `main` and the page reported that it currently applies to
one branch:

<https://github.com/Dev-Akie/Arc/settings/branches>

The rule was created with these settings enabled:

- Require a pull request before merging.
- Require one approval before merging.
- Require a required review approval from an eligible reviewer.
- Dismiss stale pull-request approvals when new commits are pushed.
- Require review from Code Owners.
- Require status checks to pass before merging, with the hosted check
  `stage0` selected.
- Require branches to be up to date before merging.
- Require conversation resolution before merging.

The “Allow force pushes” and “Allow deletions” controls were left disabled,
which is the protected-branch setting that prevents those operations. The
branch deletion operation is therefore disabled.
The rule does not enable “Do not allow bypassing the above settings”; therefore
this record does not claim that repository administrators are denied GitHub's
separate bypass permission. Signed commits, linear history, deployments, and
branch locking were not part of Task 25's required configuration and remain
disabled.

The public GitHub API independently reported the final `main` commit as
`a71327bef7a3696fb3cadc9a42992bea19b06fa4`, `branches/main.protected: true`,
and the public repository metadata reported owner `Dev-Akie`, visibility
`public`, and default branch `main`. The API cannot expose the complete
administrator-only protection payload without an authenticated API token, so
the UI confirmation above is the authoritative setting-by-setting evidence.

## Independently observed hosted code ownership

The public contents API for
<https://github.com/Dev-Akie/Arc/blob/main/.github/CODEOWNERS> returned the
committed file with SHA
`bcbc03dbae7d4e5e340e08449a500999bf1e29fc` and the exact rule:

```text
* @Dev-Akie
```

The branch rule's “Require review from Code Owners” control was visibly
enabled. This proves an active real-account ownership assignment without
inventing an organization team slug.

## Independently observed hosted issue templates

After correcting the SPDX comment placement so that YAML front matter begins
at byte zero, the hosted chooser at
<https://github.com/Dev-Akie/Arc/issues/new/choose> renders the repository's
issue configuration. The final public contents API lists `bug_report.md`,
`feature_request.md`, and `config.yml` under `.github/ISSUE_TEMPLATE`; the
chooser also exposes GitHub's security-policy link. The local focused test
verifies the template content and the hosted page verifies that the
configuration is reachable on the authorized repository.

## Independently observed hosted release-tag protection

GitHub's legacy protected-tags page reports that protected tags are
deprecated. The current repository-ruleset UI was used instead:

<https://github.com/Dev-Akie/Arc/settings/rules/28332066>

The saved ruleset was visibly named `Arc v* release tags`, had enforcement
status `Active`, and showed an inclusion target `v*` (`refs/tags/v*`). Its
enabled rules were:

- restrict updates;
- restrict deletions; and
- block force pushes.

The bypass list is empty and tag creation is not restricted, so the authorized
maintainer can create a correctly reviewed release tag while existing release
tags cannot be moved, deleted, or force-updated through the protected ruleset.

## Initial hosted CI snapshot — 2026-11-30

The protected `main` rule requires the existing `stage0` check. GitHub's
public Actions API independently showed the runs for `f67118b`, `d481203`, and
the final Task 25 evidence commit `a71327b` as completed with conclusion
`failure`:

- <https://github.com/Dev-Akie/Arc/actions/runs/46251054795>
- <https://github.com/Dev-Akie/Arc/actions/runs/46251151646>
- <https://github.com/Dev-Akie/Arc/actions/runs/46252378458>

The final run's job URL is
<https://github.com/Dev-Akie/Arc/actions/runs/46252378458/job/141313307105>.
Its hosted log shows the workflow reached the complete suite and failed on
host-specific checks; Task 26 owns that correction.

This is a historical CI observation, not a Task 26 verification claim. At the
time, Task 26 was still incomplete. Its later workflow correction and
successful hosted runs are recorded in the current task tracker. The branch
rule is configured to require the check, so a normal non-admin merge remains
blocked whenever the required status check has not passed.

## Verification and status

`tests/test_task_25_governance_configuration.py` verifies the exact Task 25
definition, every local governance artifact, the authorized owner rule, the
recorded hosted repository/branch/tag settings, the issue-template boundary,
and the Python/reference-evaluator/self-hosting boundaries. The focused run,
full test suite, audit generator, Stage 0 check, toolchain validation, and
`git diff --check` are recorded in the task tracker and project note.

2026-12-04 verification results:

- `python -m unittest tests.test_task_25_governance_configuration -q` — 11
  tests passed (final run after updating the saved-results regression).
- `python -m unittest discover -s tests -q` — 557 tests passed in 563.479
  seconds, `OK`.
- `python scripts/generate_task_audit.py` — passed; emitted 770 individual
  global-task records after the hosted-state recheck.
- `python scripts/build_stage0.py --check` — passed; reports
  `native_output=false` and the temporary Python 3.13.17 bootstrap manifest.
- `python scripts/validate_toolchain_lock.py` — passed with
  `lock_valid=true`, `errors=[]`; native Linux/ELF tools remain unavailable on
  this Windows host.
- `git diff --check` — passed.

Task 25 is **verified**. The status is supported by the local artifacts,
successful authenticated push, GitHub's branch-rule creation confirmation,
public repository metadata/API checks, hosted issue-template inspection, and
the saved active `v*` repository ruleset. Task 26 remains `verified` under its
own CI requirements. Task 56 remains explicitly deferred
under `Arc.md:7999`; Task 111 is the next active task after verified Tasks
57–110.

## Architecture boundaries

Arc-owned documents use Apache License, Version 2.0. Python remains only the
temporary Stage 0 bootstrap; the reference evaluator remains a separate
semantic oracle; and this governance milestone makes no native-compilation or
self-hosting claim.

## Current hosted-state recheck — 2026-12-04

The public GitHub repository metadata API independently returned repository
`Dev-Akie/Arc` as public, owned by `Dev-Akie`, with `main` as its default
branch. At the start of this recheck the API reported:

```text
visibility=public
default_branch=main
baseline main_sha=a68bcaa118e1c9d0641a0db724c282370eb08325
main.protected=true
ruleset id=28332066 name=Arc v* release tags target=tag enforcement=active
include=refs/tags/v*
```

The authenticated GitHub page
identifies the signed-in account as the repository owner and exposes its
settings. The `main` protection form was inspected in that session and showed
pull requests required, one approval, stale-review dismissal, Code Owner
review, the `stage0` required check, up-to-date branches, and conversation
resolution. The `* @Dev-Akie` CODEOWNERS assignment and all three issue-template
files were independently retrieved from the public repository.

The public ruleset API returned ID `28332066`, name `Arc v* release tags`,
target `tag`, enforcement `active`, and inclusion `refs/tags/v*`; its rules
are deletion, non-fast-forward, and update restrictions, and its bypass-actor
list is empty. The repository tree exposes `.github/CODEOWNERS`, the bug and
feature templates, `config.yml`, and this release-tag policy.

The unauthenticated branch-protection detail endpoint returned HTTP 401, so
this recheck uses the signed-in settings form for individual branch-rule
controls and the public API only for `main.protected: true`. No administrator-
bypass exclusion or hosted CI success is claimed. This recheck preserves Task
25 as `verified`; Task 26 is independently `verified`, Task 56 is the globally
earliest incomplete task under its explicit `deferred` clause, and Task 111 is
the next active task.
