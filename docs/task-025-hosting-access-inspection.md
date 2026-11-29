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

## CI observation and non-claims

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

This record does not claim that CI passed, that Task 26 is verified, that the
native backend exists, or that the Python bootstrap has become permanent.

## Conclusion

The original external blocker is resolved for the authorized destination.
Task 25's local artifacts, remote push, branch protection, Code Owner review,
issue-template configuration, release-tagging policy, and active `v*`
repository ruleset are now independently evidenced. Task 25 is
`verified`; Task 26 remains `implemented_not_verified` and is the next global
task. No task was renumbered or skipped.
