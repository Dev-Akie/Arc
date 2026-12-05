<!-- SPDX-License-Identifier: Apache-2.0 -->

# Arc release tagging policy

Release tags use the annotated form `v<major>.<minor>.<patch>`, for example
`v0.1.0`. A tag must point to the exact release commit, have a matching
`CHANGELOG.md` entry, and be accompanied by the task-status, test, toolchain,
target, dependency, and known-limitation evidence required by `Arc.md`.

The hosting provider must keep `v*` tags protected. Release tags are immutable:
there is no tag deletion, tag movement, or force-updated release. A correction
gets a new patch version and a new annotated release tag. A release may be
published only after the release commit passes the declared checks and its
provenance is recorded.

## Hosted enforcement verified — 2026-12-04

The active GitHub ruleset `Arc v* release tags` (ID `28332066`) has
enforcement: `active` for `refs/tags/v*`. The independently queried ruleset contains deletion,
non-fast-forward, and update protections, with no bypass actor listed. This
confirms the hosted enforcement for the policy; it does not claim that Arc has
published a release or created a version tag.

## Authenticated post-change readback — 2026-12-05

An authenticated GET of ruleset `28332066` returned `enforcement=active`,
`refs/tags/v*`, rules `deletion`, `non_fast_forward`, and `update`, and an empty
bypass-actor list. This independently confirms that the hosted tag protection
remained active after the branch-protection update. No release tag is claimed.
