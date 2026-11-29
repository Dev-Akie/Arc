<!-- SPDX-License-Identifier: Apache-2.0 -->

# Global Task 25 — governance configuration

## Authoritative requirement

> Configure branch protection, pull-request review, code ownership, issue
> templates, and release tagging policy.

The quoted requirement is Global Task 25 in `Arc.md`. This record preserves
the exact task boundary and does not claim that a hosted repository setting is
configured merely because a policy document exists.

## Local repository evidence

The repository-controlled pieces are present:

- `.github/pull_request_template.md` requires the global task number, decision
  record, positive and negative tests, full test suite, `git diff --check`,
  record updates, and explicit Python/reference-evaluator/self-hosting bounds.
- `.github/ISSUE_TEMPLATE/bug_report.md` and `feature_request.md` collect
  description, reproduction, expected behavior, observed behavior, task
  boundary, compatibility, and verification evidence.
- `.github/ISSUE_TEMPLATE/config.yml` disables blank issues and invents no
  support contact link.
- `.github/CODEOWNERS` records that no active owner assignment exists. It does
  not invent a maintainer identity or hosting-provider team.
- [`task-025-hosting-access-inspection.md`](task-025-hosting-access-inspection.md)
  records the read-only repository, app, connector, CLI, and metadata probes;
  no authoritative hosting repository or connected account was found.
- [`release-tagging-policy.md`](release-tagging-policy.md) defines annotated
  `v<major>.<minor>.<patch>` tags, release-commit and changelog evidence,
  protected tag behavior, and no tag deletion or movement.

## Intended branch-protection policy

When a repository host and maintainer team are available, the `main` branch
must require pull requests, a required review approval from an eligible
reviewer, dismissal of stale
approvals after new commits, all declared status checks, conversation
resolution, and an up-to-date branch. Force pushes and branch deletion must be
disabled. The policy must require the active code-owner rule for owned paths;
the owner must be a real project account or team, not an invented placeholder.

## Hosting-access inspection

The read-only inspection in
[`task-025-hosting-access-inspection.md`](task-025-hosting-access-inspection.md)
found no Git remote, no `remote.origin.url`, no `.openai/hosting.json`, no
repository or pull-request attachment, and no authoritative repository URL in
the tracked files. The authenticated GitHub web session now identifies
`@Dev-Akie` and shows exactly one repository with admin access:
`https://github.com/Dev-Akie/CITE-Track`, an unrelated public Web/IoT
Attendance System with default branch `main`. The account is not a member of
an organization. No Arc repository appears in the inventory, and no repository
creation authorization, name, or visibility has been supplied.

## External blocker and status

The local Git repository has no Git remote configured (`git remote -v` is
empty).
Branch protection is a hosting-provider setting and cannot be applied or
verified against an absent Arc remote. Code ownership also cannot be activated
on an Arc destination until the user authorizes the real `@Dev-Akie` identity
or supplies the appropriate team slug. The existing `CITE-Track` admin access
must not be treated as Arc authorization.

Therefore Task 25 is **partially implemented and externally blocked**. Its
status is not verified. The repository-controlled review, issue-template, code-ownership
boundary, and release-tag policy artifacts are implemented and tested; actual
branch-protection enforcement and active ownership assignment remain
unverified. Task 26 has a pre-existing CI workflow artifact, but no new Task
26 work may start and that task must not be advanced or verified until this
blocker is resolved or the authoritative project record explicitly records a
permitted local-only governance interpretation.

## Boundary preservation

Arc-owned documents use Apache License, Version 2.0. Python remains only the
temporary Stage 0 bootstrap, the reference evaluator remains a separate
semantic oracle, and this governance work makes no native-compilation or
self-hosting claim.
