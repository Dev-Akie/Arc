<!-- SPDX-License-Identifier: Apache-2.0 -->

# Arc release tagging policy

Release tags use the annotated form `v<major>.<minor>.<patch>`, for example
`v0.1.0`. A tag must point to the exact release commit, have a matching
`CHANGELOG.md` entry, and be accompanied by the task-status, test, toolchain,
target, dependency, and known-limitation evidence required by `Arc.md`.

The hosting provider must keep `v*` tags protected. Release tags are immutable: there
is no tag deletion, tag movement, or force-updated release. A correction gets a
new patch version and a new annotated release tag. A release may be published
only after the release commit passes the declared checks and its provenance is
recorded.

This is a repository policy record, not evidence that a remote tag-protection
rule or public release has already been configured. The actual Task 25 branch
protection and code-owner settings remain blocked by the absent Git remote.
