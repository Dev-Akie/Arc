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

## Authorized main push — 2026-12-04

The user explicitly authorized pushing the existing Arc history to the
dedicated public repository `Dev-Akie/Arc`. Before pushing, `git fetch origin
main` confirmed that remote `main` was an ancestor of the local record-sync
commit; the divergence count was `0 19` (no remote-only commits and 19
fast-forward commits locally). A push dry run succeeded, followed by:

```text
git push origin HEAD:refs/heads/main
1ec1317..f3b97ea  HEAD -> main
```

GitHub's push response explicitly reported:

```text
Bypassed rule violations for refs/heads/main:
Changes must be made through a pull request
Required status check "stage0" is expected
```

This is evidence that the authorized push reached the destination and that the
actor could bypass those branch-rule checks for this push. It is not evidence
of a pull-request review, a successful `stage0` run, or a clean enforcement
path for an actor without bypass rights. The branch protection itself remains
configured as described above; the rule's administrator/bypass exclusion was
not enabled. No rule was weakened as part of this push.

After pushing, `git ls-remote origin refs/heads/main` returned
`f3b97ead7392dba32791bfeb5e89af9576c7fd68`, matching local `HEAD`. A fresh
public repository/branch metadata read confirmed `Dev-Akie/Arc`, public
visibility, default branch `main`, and `main.protected=true` at that SHA.
GitHub's unauthenticated ruleset/contents requests were rate-limited during
this latest check, so the `v*` ruleset and file contents are supported by the
prior independent public API inspection recorded above, not newly re-fetched
in this check. The earlier authenticated settings-page inspection remains the
source for individual pull-request and Code Owner review controls.

The repository's configured `origin` was the explicitly authorized Arc
destination. `Dev-Akie/CITE-Track` was not used, read, or modified. The push
preserved every existing commit and did not use force or ref rewriting.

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

## Final post-push verification — 2026-12-05

This final recheck supersedes the older Task 25 test totals, stale hosted-head
SHA references, and old “next task” statements retained above as historical
records. The authoritative Task 25 definition remains unchanged.

- Task 25 governance tests: 12/12 passed.
- Task 25 plus the 1–770 exact-definition audit regression: 13/13 passed.
- Complete root test suite: 696 tests in 618.622 seconds, `OK`.
- `python scripts/generate_task_audit.py`: exit 0; generated 770 task records,
  plus a 64-phase/860-task board. Task 25 is `verified` in the generated
  individual audit.
- Documentation links: 259 checked, 53 local links, 0 errors.
- Stage 0 check: passed, Python 3.13.17, `native_output=false`.
- Toolchain lock: valid, no errors; native x86-64 Linux/ELF tools remain
  unavailable on this Windows host.
- `compileall` and `git diff --check`: passed.

The Task 25 evidence records the authorized push to `f3b97ead7392dba32791bfeb5e89af9576c7fd68` and GitHub's explicit bypass message. This was not a reviewed pull request or a hosted CI success. Earlier authenticated branch-settings evidence and prior independent public inspection continue to support the required review controls, CODEOWNERS, issue templates, and active `v*` tag rule; the latest unauthenticated ruleset/content requests were rate-limited. No compiler implementation source changed in this Task 25 recheck. Task 25 remains `verified`; Task 126 is next in the global sequence after the already verified Task 125.

## Final evidence-sync push — 2026-12-05

After that recorded Task 25 state, the evidence-sync commit
`dd2646b9b9dc48eaf6048968a1673c47463e1ede` was pushed to the authorized
`Dev-Akie/Arc` `main` branch as a fast-forward. A fresh
`git ls-remote origin refs/heads/main` returned the same SHA as local `HEAD`.
The earlier public branch-protection response observed `protected=true` at
`f3b97ead7392dba32791bfeb5e89af9576c7fd68`, before this final evidence-sync
commit; the latest hosted detail recheck was rate-limited. GitHub's push
response reported this evidence push bypassed required PR and `stage0` rules.
This confirms the push and operation-specific bypass, not PR review or hosted
CI success. Task 25 remains `verified` under its exact requirements. Task126
was next after verified Task125 at the time of this recheck.

## Authenticated hosted revalidation — 2026-12-05

The current credential-manager session was used without printing or storing
its credential. GitHub `/user` returned `authenticated_login=Dev-Akie`; the
repository API returned `Dev-Akie/Arc`, `private=false`,
`default_branch=main`, and `permissions: admin=true, push=true, maintain=true`.
This independently confirms the requested account, repository administration,
and authenticated push access.

Before the push, remote `main` was `dd2646b9b9dc48eaf6048968a1673c47463e1ede`;
the pre-push divergence was `pre-push divergence=0 10`, as confirmed by
`git rev-list --left-right --count origin/main...HEAD`, so the
remote had no commits missing locally and local history was a fast-forward.
The authorized push returned `dd2646b..ebbbd6a HEAD -> main`; afterward the
authenticated commit API and `git ls-remote` both returned
`main_sha=ebbbd6aa190ef9066214c642e2094a7c9c1aa08c`. No force or history rewrite
was used. GitHub reported the push bypassed the then-active PR and expected
`stage0` rules because admin enforcement had been disabled; it was not a PR
merge or hosted CI success.

The bypass finding was corrected through the authenticated admin API. GitHub
accepted the documented admin-enforcement action with HTTP 200, and an
independent subsequent GET returned `enforce_admins=true`. The complete
post-change branch-protection readback returned HTTP 200 and confirmed:

- Required pull request review, one approval, and stale-approval dismissal.
- `required_approving_review_count=1`.
- `require_code_owner_reviews=true` for `.github/CODEOWNERS`.
- `required_checks=["stage0"]` with strict/up-to-date branches.
- Conversation resolution required; force pushes and deletions disabled.
- `enforce_admins=true`, so the review rules apply to repository admins too.

The post-change ruleset read returned HTTP 200: ruleset id=28332066,
`Arc v* release tags`, target `tag`, enforcement `active`, include
`refs/tags/v*`, rule types `deletion`, `non_fast_forward`, and `update`, and
`bypass_actors=[]`. Hosted contents reads returned HTTP 200 for
`.github/CODEOWNERS` (`* @Dev-Akie`), the three issue-template files
(`bug_report.md`, `feature_request.md`, and `config.yml`), and
`docs/release-tagging-policy.md` (annotated semantic-version tags and immutable
release tags). The final readback returned CODEOWNERS blob
`bcbc03dbae7d4e5e340e08449a500999bf1e29fc`, issue-template SHA-256 values
`6f031ae4e6acc9083f9b31e21c7e5a3f8a53751311f7f9bbf0bae89a9d8b8588`
(`bug_report.md`),
`fa84631918847de409a24319067c66c9e4d3168db95adafa56f3a8a5fca060a9`
(`feature_request.md`),
`055b4997b30e8e5c54d2b41c0228beae84e98f3b495c600c5a87f5e9316a5504`
(`config.yml`), and release-policy blob
`ab4b825063267f6375231da9c2eb5f6e69532c64`. The authorized owner is the real
account `@Dev-Akie`; no team or identity was invented. `Dev-Akie/CITE-Track`
was not accessed or changed.

Task 25 remains `verified`; the stronger admin-enforced protection was
independently read back after applying it. Tasks 26–138 are verified; Task139 is the next global task.
The reference evaluator/native-compilation and temporary-Python boundaries
remain unchanged.

## Revalidation test results — 2026-12-05

- `python -m unittest tests.test_task_25_governance_configuration -v` — 13/13 in 0.137 seconds (`OK`).
- `python -m unittest tests.test_roadmap_audit.RoadmapAuditTests.test_individual_tasks_1_to_770_are_present_with_exact_definitions -v` — 1 test passed in 0.006 seconds (`OK`).
- Sanitized `python -m unittest discover -s tests -q` — 749 tests passed in 701.484 seconds (`OK`). `GIT_CONFIG_*` overrides were removed only from the test process for clean-clone gates.
- Complete suite result: `749 tests in 701.484 seconds` (`OK`).
- Latest complete suite result after the final task-summary assertion changes: `749 tests in 961.776 seconds` (`OK`).
- Documentation links: 277 checked / 55 local / 0 errors. Stage0: Python 3.13.17, `native_output=false`. Toolchain lock: valid, zero errors; native x86-64 Linux/ELF tools remain unavailable on Windows. Compileall passed.

The final unmodified `python scripts/generate_task_audit.py` run passes with exit 0, emitting 770 individual task records and the 64-phase/860-task board; the Task30 clean-copy gate completes successfully. Post-generation `git diff --check` passes. The previous generator attempt wrote 770 task records and the 64-phase/860-task board but failed Task30's nested test because the new Task25 evidence was appended to Task24 in the generated record. The generator's task-number key is now corrected; Task24 remains unchanged; and the current generated JSON assigns the recheck evidence to Task25. Task25 remains verified from the hosted configuration and completed tests above. The canonical audit-generator gate passed before this revalidation closeout was committed.
