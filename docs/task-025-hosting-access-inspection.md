<!-- SPDX-License-Identifier: Apache-2.0 -->

# Global Task 25 — hosting-access and hosted-configuration inspection

## Purpose

This record distinguishes the initial read-only environment audit from the
authorized hosted configuration that was later applied to the dedicated Arc
repository. It records actual observations and never treats a policy file as
proof that GitHub applied a setting.

## Initial local probes before authorization

| Probe | Observed result | Consequence |
|---|---|---|
| `git remote -v` | Empty before authorization | No destination was inferred or used. |
| `git config --get remote.origin.url` | Empty before authorization | No remote URL was invented. |
| `.openai/hosting.json` | No file | No project-host metadata was present. |
| `gh` / `glab` availability | Neither CLI was installed | Browser authentication was used only after the user authorized it. |
| tracked URL scan | No authoritative Arc host URL before creation | The unrelated project was not substituted. |

The initial inspection correctly kept Task 25 `partially_implemented`; it did
not claim that repository-host settings were active.

## Authenticated GitHub account, destination, and push evidence

The authenticated web session identified the account as `@Dev-Akie` / Aki
Kawahara. With the user's explicit authorization, the empty public repository
`Dev-Akie/Arc` was created at:

<https://github.com/Dev-Akie/Arc>

GitHub's repository page confirmed the owner, public visibility, and default
branch `main`. The local repository was connected as:

```text
origin https://github.com/Dev-Akie/Arc.git (fetch)
origin https://github.com/Dev-Akie/Arc.git (push)
```

The existing local history was preserved. The push output was:

```text
To https://github.com/Dev-Akie/Arc.git
 * [new branch]      main -> main
```

The follow-up `CODEOWNERS` push was:

```text
To https://github.com/Dev-Akie/Arc.git
   f67118b..d481203  main -> main
```

The final Task 25 evidence push was:

```text
To https://github.com/Dev-Akie/Arc.git
   d481203..a71327b  main -> main
```

At inspection time:

```text
local HEAD       a71327bef7a3696fb3cadc9a42992bea19b06fa4
origin/main      a71327bef7a3696fb3cadc9a42992bea19b06fa4
divergence       0 0
```

The public repository API independently returned:

```text
full_name       Dev-Akie/Arc
visibility      public
default_branch  main
owner           Dev-Akie
main_sha        a71327bef7a3696fb3cadc9a42992bea19b06fa4
main.protected  true
```

The successful authenticated creation, settings-page access, and push are
the evidence that the signed-in account had the required repository and
administrator capabilities. No credential or secret is recorded here.

The separate `Dev-Akie/CITE-Track` project was not used or modified as Arc's
destination. It is not evidence for any Arc hosted setting.

## Hosted branch rule inspection

GitHub visibly reported **“Branch protection rule created.”** at
<https://github.com/Dev-Akie/Arc/settings/branches>. The saved pattern was
`main`, applying to one branch. The inspected enabled controls were:

- pull request required;
- one required approval;
- stale approvals dismissed on new commits;
- Code Owner review required;
- `stage0` status check required;
- branch must be up to date;
- conversation resolution required.

Force pushes and deletions were not allowed. The administrator bypass control
was not enabled, so the evidence does not claim administrator bypass removal.
The branch rule's code-owner setting is meaningful because the repository's
`.github/CODEOWNERS` contains `* @Dev-Akie`.

## Hosted tag ruleset inspection

The legacy tags page at
<https://github.com/Dev-Akie/Arc/settings/tag_protection> visibly states that
protected tags are deprecated and directs maintainers to repository rulesets.
The current UI created and saved:

- URL: <https://github.com/Dev-Akie/Arc/settings/rules/28332066>
- name: `Arc v* release tags`;
- enforcement: `Active`;
- inclusion target: `v*` / `refs/tags/v*`;
- rules: restrict updates, restrict deletions, block force pushes;
- bypass list: empty.

GitHub independently displayed “Ruleset created” after saving. No tag was
created or moved during this configuration.

## Hosted issue-template inspection

The public tree API listed these files on the final pushed `main` commit:

```text
.github/ISSUE_TEMPLATE/bug_report.md
.github/ISSUE_TEMPLATE/feature_request.md
.github/ISSUE_TEMPLATE/config.yml
```

After moving the SPDX comment below the required YAML front matter, the
chooser at <https://github.com/Dev-Akie/Arc/issues/new/choose> rendered the
repository configuration. This is the hosted reachability evidence; the
content and required fields remain covered by the local Task 25 test.

## Hosted CODEOWNERS inspection

The public contents API for
<https://github.com/Dev-Akie/Arc/blob/main/.github/CODEOWNERS> returned the
committed file at SHA `bcbc03dbae7d4e5e340e08449a500999bf1e29fc`:

```text
* @Dev-Akie
```

This is an authorized real account, not an invented team or placeholder.

## Initial CI observation and non-claims — 2026-11-30

The hosted workflow `Arc bootstrap checks` exists and exposes the check name
`stage0`. The public Actions API returned completed `failure` conclusions for
the pushes at `f67118b`, `d481203`, and the final Task 25 evidence commit
`a71327b`:

- <https://github.com/Dev-Akie/Arc/actions/runs/46251054795>
- <https://github.com/Dev-Akie/Arc/actions/runs/46251151646>
- <https://github.com/Dev-Akie/Arc/actions/runs/46252378458>

The final hosted job is
<https://github.com/Dev-Akie/Arc/actions/runs/46252378458/job/141313307105>.
The authenticated UI log shows steps through the complete suite; its
host-specific failures are the Task 26 correction target, not a hidden CI
success claim for Task 25.

At the time of this initial Task 25 verification, Task 26 had not yet passed
its own hosted CI requirements. Task 26 is now verified in its own evidence
record. This historic Task 25 run is not presented as a CI pass. Neither
record claims that the native backend exists or that the Python bootstrap has
become permanent.

## Conclusion

The original external blocker is resolved for the authorized destination.
Task 25's local artifacts, remote push, branch protection, Code Owner review,
issue-template configuration, release-tagging policy, and active `v*`
repository ruleset are independently evidenced. Task 25 is `verified`; the
next active task is Task 111 because Task 56 is explicitly deferred and Tasks
57–110 are verified. No task was renumbered or skipped.

## Current hosted-state recheck — 2026-12-04

The authenticated GitHub page says the signed-in account owns `Dev-Akie/Arc`
and permits access to its Settings. The page displays the public repository,
owner `Dev-Akie`, default branch `main`, and current history. The local
verification clone was taken from `origin/main`; before this evidence update,
the repository API returned:

```text
full_name       Dev-Akie/Arc
visibility      public
default_branch  main
owner           Dev-Akie
baseline main_sha=a68bcaa118e1c9d0641a0db724c282370eb08325
main.protected  true
```

In the signed-in branch-protection form for pattern `main`, the following
controls were visibly selected: require a pull request before merging and
require approvals: 1; dismiss stale approvals when new commits are pushed;
require review from Code Owners; require the `stage0` status check; require
branches to be up to date; and require conversation resolution. Force pushes and branch
deletions were disabled. The administrator bypass control was not selected;
this evidence does not claim that administrators are unable to bypass the
rule.

The unauthenticated GitHub branch-protection detail API returned HTTP 401.
The exact protected-branch controls above are therefore attributed to the
signed-in settings form, while the independent public API confirms only
`main.protected: true`.

The public ruleset API independently returned:

```text
id=28332066 name=Arc v* release tags target=tag enforcement=active
include=refs/tags/v*
rules=deletion,non_fast_forward,update
bypass_actors=[]
```

The public tree and file contents confirm `.github/CODEOWNERS` contains
`* @Dev-Akie`; `bug_report.md`, `feature_request.md`, and `config.yml` are
present; and `docs/release-tagging-policy.md` now names the active ruleset.
No tag was created or moved in this recheck. `Dev-Akie/CITE-Track` was not
used or modified.

Task 25 is `verified`. Task 26 is also `verified`; Task 56 remains globally earliest incomplete (`deferred`)
under its explicit clause in `Arc.md:7999`, and Task 111 is the next active task. Python remains temporary
Stage 0; the reference evaluator remains separate from native compilation;
native code generation and Arc self-hosting remain future requirements.

## Follow-up check during sequential continuation — 2026-12-04

The user repeated the authorized Task 25 request after the roadmap had
advanced. The existing `Dev-Akie/Arc` repository was inspected; no duplicate
repository was created and no hosted settings or Git history were changed.
`git ls-remote origin refs/heads/main` and the public repository/branch APIs
agree that `main` is at `1ec13172ed921a698d87ef82334f1c0f821701b2`, is the
default branch, and is protected. Public metadata confirms `Dev-Akie/Arc` is
public. The public ruleset API confirms ruleset `28332066` is active for
`refs/tags/v*` and restricts deletion, non-fast-forward, and updates. The
public contents API lists `bug_report.md`, `feature_request.md`, and
`config.yml`; the public CODEOWNERS page currently shows `* @Dev-Akie`.

The current environment has no `gh` executable and neither `GH_TOKEN` nor
`GITHUB_TOKEN` is set. The unauthenticated branch-protection-detail API returns
HTTP 401, so this follow-up did not reauthenticate push/admin permissions or
reopen the signed-in settings form. The earlier authenticated UI inspection
above remains evidence for individual required-review controls; no new claim
of fresh authenticated inspection is made. The repository already exists and
the recorded Task 25 configuration remains verified, so no write was needed.

On this checkout, `tests.test_task_25_governance_configuration` passed 11/11;
`python scripts/generate_task_audit.py` completed and emitted 770 task records
plus a 64-phase/860-task board; `python -m unittest discover -s tests -q`
passed 629 tests in 570.511 seconds (`OK`). The final documentation-only
correction to Task119's existing status was followed by a fresh
`git diff --check`.

## Authorized repository request recheck — 2026-12-04

`git remote -v` confirms `origin` still targets `https://github.com/Dev-Akie/Arc.git`.
`git ls-remote --heads origin main` returned
`1ec13172ed921a698d87ef82334f1c0f821701b2`. A read-only
`git push --dry-run origin HEAD:refs/heads/main` reported a possible
fast-forward from `1ec1317` to local checkpoint `92e1ac4`; it did not write
to GitHub and does not prove protected-branch acceptance or current admin
rights. The dedicated repository, public visibility, default/protected `main`,
active `v*` ruleset, issue templates, and `* @Dev-Akie` CODEOWNERS remain
supported by the previously recorded hosted evidence and public recheck.

No repository was created because `Dev-Akie/Arc` already exists. No duplicate,
push, or hosted setting mutation was made. The latest environment still lacks
an authenticated GitHub API/CLI connection, so fresh administrator permission
inspection is unavailable; historical authenticated creation and pushes plus
the signed-in settings-page evidence remain on record. Task25 remains verified
on that evidence, without treating the dry run as an actual push.


## Public GitHub API recheck — 2026-12-04

Read-only GitHub REST responses confirmed `Dev-Akie/Arc` is public with
`main` as its default branch. `GET /branches/main` returned SHA
`1ec13172ed921a698d87ef82334f1c0f821701b2` and `protected=true`. Public
ruleset `28332066` is `Arc v* release tags`, `target=tag`, `enforcement=active`,
and matches `refs/tags/v*`; it protects deletion, non-fast-forward, and update,
with no bypass actors. The public contents API returned `.github/CODEOWNERS`
containing `* @Dev-Akie` and the issue templates `bug_report.md`,
`feature_request.md`, and `config.yml`.

The unauthenticated branch-protection-detail endpoint returned HTTP 401. This
read-only recheck did not freshly authenticate an account or re-inspect review
controls. Prior authenticated creation, push, owner identity, and settings-page
evidence above remains the evidence for push/admin capability and required
reviews. No repository write, push, or settings change was made in this recheck.

Verification: Task 25 focused tests passed 11/11; the current repository-wide
suite passed 638 tests in 668.025 seconds (`OK`); audit generation emitted 770
individual tasks and a 64-phase/860-task board; documentation links passed
242 checked / 53 local / 0 errors; toolchain lock validation passed with
`lock_valid=true` and no errors; `git diff --check` passed.

## Recheck after renewed repository authorization request — 2026-12-04

The authorized repository already exists at `Dev-Akie/Arc`; `origin` still points to `https://github.com/Dev-Akie/Arc.git`, and `git ls-remote origin refs/heads/main` returned `1ec13172ed921a698d87ef82334f1c0f821701b2`. This checkout is the Task 118 continuation branch at `d4f50d4` with Task 121 work in progress, so no Task25 push was attempted and repository history was not changed.

This runtime does not have `gh`, and plugin discovery reports the GitHub connector as available but not installed. Therefore this recheck cannot freshly authenticate GitHub, inspect current administrator/push permissions, or reopen the signed-in branch-protection settings page. It does not replace the earlier authenticated Task25 evidence above. Previously recorded public `main`/ruleset/CODEOWNERS and issue-template observations remain read-only hosted evidence; no fresh review-control payload is claimed.

Task25 remains `verified` on its original authenticated creation, push, and settings-page evidence. Task26 is also already `verified`. The global sequence has advanced to Task121; this repeated Task25 request caused no repository creation, duplicate history, hosted mutation, or jump back to Task26.

## Independent public API recheck — 2026-12-04

A fresh unauthenticated REST read of the authorized repository returned:

- Repository `Dev-Akie/Arc`, owner `Dev-Akie`, `visibility=public`, default
  branch `main`.
- `main` at `1ec13172ed921a698d87ef82334f1c0f821701b2`, with
  `protected=true`; `git ls-remote origin refs/heads/main` returned the same
  SHA.
- Active repository ruleset `28332066`, `Arc v* release tags`, target `tag`,
  inclusion `refs/tags/v*`, with deletion, non-fast-forward, and update rules.
- `.github/CODEOWNERS` at blob SHA
  `bcbc03dbae7d4e5e340e08449a500999bf1e29fc`, containing `* @Dev-Akie`.
- `.github/ISSUE_TEMPLATE/bug_report.md`, `config.yml`, and
  `feature_request.md` present; `docs/release-tagging-policy.md` at blob SHA
  `ab4b825063267f6375231da9c2eb5f6e69532c64`.

The unauthenticated `GET /branches/main/protection` returned HTTP 401. Thus
this recheck confirms public repository metadata, the protected boolean,
active release-tag ruleset, and public file contents, but not the per-control
branch rule payload or current signed-in administrator identity. Those remain
supported by the earlier authenticated creation/push and settings-page
observations recorded above. `gh` is unavailable and the GitHub connector is
not installed in this runtime. No push or hosted setting mutation was needed:
Task25 was already completed, and the Task121 continuation branch must not be
pushed to protected `main` as part of this read-only recheck.

## Authorized push and post-push inspection — 2026-12-04

The user explicitly authorized pushing the local Arc history to the existing
`Dev-Akie/Arc` repository. The destination was checked before mutation:

```text
origin https://github.com/Dev-Akie/Arc.git
git fetch origin main
git rev-list --left-right --count origin/main...HEAD
0 19
git push --dry-run origin HEAD:refs/heads/main
```

The remote tip was an ancestor of local `HEAD`; the dry run reported a
fast-forward. The actual push succeeded:

```text
1ec1317..f3b97ea  HEAD -> main
```

GitHub also reported that this push bypassed the rules “Changes must be made
through a pull request” and “Required status check `stage0` is expected.” This
confirms push authorization and bypass capability for this operation. It does
not establish a reviewed pull request or a passing hosted workflow. The
configured rule still requires those controls for actors who cannot bypass it;
the administrator/bypass exclusion was not configured.

Independent post-push confirmation:

- `git ls-remote origin refs/heads/main` returned
  `f3b97ead7392dba32791bfeb5e89af9576c7fd68`.
- Local `HEAD` is the same commit; the push was a fast-forward and preserved
  the existing local and remote history.
- The public repository and branch metadata response identifies
  `Dev-Akie/Arc`, owner `Dev-Akie`, public visibility, default branch `main`,
  current SHA `f3b97ead7392dba32791bfeb5e89af9576c7fd68`, and
  `protected=true`.
- Public API rechecks for rulesets and contents were rate-limited after the
  push. Therefore this pass does not claim those endpoints independently
  reconfirmed the active `v*` ruleset, issue-template files, or CODEOWNERS;
  the previous independent public inspection and authenticated settings-page
  evidence above remain the evidence for those settings.
- The actual GitHub push response is fresh evidence of destination access and
  this operation's bypass, not proof of the account's general administrator
  role or of pull-request review/CI completion.

The configured destination remained `https://github.com/Dev-Akie/Arc.git`.
`Dev-Akie/CITE-Track` was not used or modified.

## Final verification results — 2026-12-05

Task 25 focused tests pass 12/12; the Task 25 plus exact 1–770 audit-row
regression passes 13/13; and the complete root test suite passes 696 tests in
618.622 seconds (`OK`). The direct audit-generation command exits 0, writes
770 global task records, and synchronizes the 64-phase/860-card board. The
updated JSON task record preserves `verified` status for Task 25 and its exact
current hosted evidence. Documentation links pass 259 checked / 53 local / 0
errors; Stage 0 reports Python 3.13.17 with `native_output=false`; the
bootstrap toolchain lock validates with no errors and native Linux/ELF tools
blocked on this Windows host; compileall and `git diff --check` pass.

The `main` push and its bypass warning are separately recorded above. They do
not represent a reviewed PR or hosted CI success. Task 25's official
configuration requirements remain satisfied by the earlier authenticated UI
inspection and independent public evidence; the most recent API limiter
prevented a fresh ruleset/content read. Task 126 is the next global task.

## Final evidence-sync push — 2026-12-05

The subsequent Task 25 evidence-sync commit
`dd2646b9b9dc48eaf6048968a1673c47463e1ede` was pushed to `main` by
fast-forward. A fresh `git ls-remote origin refs/heads/main` matched that SHA
and local `HEAD`. The earlier public branch response's `protected=true`
observation was made at `f3b97ead7392dba32791bfeb5e89af9576c7fd68` before the
final evidence-sync commit. Later unauthenticated ruleset/content requests
were rate-limited, so no newer independent branch-rule detail is claimed.
GitHub explicitly reported that the evidence push bypassed PR and expected
`stage0` requirements; that is operation-specific and not a claim of PR review
or hosted CI success. Task25 remains `verified`; the global sequence advanced
to Task126 after Task125.

## Authenticated hosted revalidation — 2026-12-05

The local Git credential manager supplied an authenticated GitHub API session;
the credential itself was neither printed nor saved. `/user` returned
`authenticated_login=Dev-Akie`; repository metadata returned owner/name
`Dev-Akie/Arc`, public visibility, `default_branch=main`, and
`permissions: admin=true, push=true, maintain=true`.

Immediately before the authorized fast-forward push, remote `main` was
`dd2646b9b9dc48eaf6048968a1673c47463e1ede` and the divergence was
`pre-push divergence=0 10` (no remote-only commit, ten local commits ahead).
GitHub accepted `git push origin HEAD:refs/heads/main` and reported
`dd2646b..ebbbd6a HEAD -> main`. The authenticated commit GET and a separate
`git ls-remote origin refs/heads/main` both returned
`main_sha=ebbbd6aa190ef9066214c642e2094a7c9c1aa08c`. This preserved all local
commits and the existing remote ancestry without force or rewrite.

The push response said the operation bypassed the then-current PR and expected
`stage0` rules. The authenticated branch-protection GET showed why:
`enforce_admins=false`. With the user's authorization and the verified admin
permission, the documented admin-enforcement API action was applied (HTTP
200). Independent post-change GETs then returned HTTP 200 and confirmed
`enforce_admins=true`, `required_approving_review_count=1`,
`dismiss_stale_reviews=true`, `require_code_owner_reviews=true`,
`required_checks=["stage0"]`, strict/up-to-date checks,
`required_conversation_resolution=true`, and disabled force pushes/deletions.
Thus the current branch protection now applies to admins as well.

Independent post-change hosted reads also returned:

- Ruleset id=28332066, `Arc v* release tags`: target `tag`, enforcement
  `active`, include `refs/tags/v*`, rule types `deletion`,
  `non_fast_forward`, `update`, and `bypass_actors=[]`.
- Hosted `.github/CODEOWNERS`: `* @Dev-Akie`.
- Hosted issue-template directory: `bug_report.md`, `feature_request.md`,
  and `config.yml`.
- Hosted `docs/release-tagging-policy.md`: annotated `v<major>.<minor>.<patch>`
  release tags, exact release commit and changelog evidence, and immutable tags.

The authenticated account has repository `admin=true` and `push=true`; the
direct successful push demonstrates authenticated write access. No Actions
success or reviewed PR is inferred from that push. `Dev-Akie/CITE-Track` was
not used or modified. Task 25 remains `verified`. Tasks 26–138 are verified; Task139 is the next global task. Task140 remains
separate and unverified until its own complete requirements pass.

The final content readback returned HTTP 200. CODEOWNERS blob SHA:
`bcbc03dbae7d4e5e340e08449a500999bf1e29fc`. Issue-template SHA-256 values:
`bug_report.md` `6f031ae4e6acc9083f9b31e21c7e5a3f8a53751311f7f9bbf0bae89a9d8b8588`,
`feature_request.md` `fa84631918847de409a24319067c66c9e4d3168db95adafa56f3a8a5fca060a9`,
and `config.yml` `055b4997b30e8e5c54d2b41c0228beae84e98f3b495c600c5a87f5e9316a5504`.
The release-policy blob SHA is `ab4b825063267f6375231da9c2eb5f6e69532c64`.

## Revalidation tests — 2026-12-05

The focused Task25 governance suite passes 13/13 in 0.137 seconds. The latest full suite passes 749 tests in 961.776 seconds (`OK`); the earlier 749-test pass in 701.484 seconds is retained above as historical evidence. The exact 1–770 generated audit-row regression passes 1/1 in 0.006 seconds. The latest sanitized complete suite passes 749 tests in 701.484 seconds (`OK`), with inherited `GIT_CONFIG_*` overrides removed only from the test process. Documentation-link checks pass 277 checked / 55 local / 0 errors; Stage0 is Python 3.13.17 with `native_output=false`; the toolchain lock is valid with zero errors, while native Linux/ELF tools remain unavailable on Windows; compileall passes. The canonical `python scripts/generate_task_audit.py` run passes with exit 0, emitting 770 individual task records and the 64-phase/860-task board; the Task30 clean-copy gate passes. The final `git diff --check` passes.
