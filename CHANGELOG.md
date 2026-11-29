<!-- SPDX-License-Identifier: Apache-2.0 -->

# Changelog

This file records user-visible Arc repository changes. It does not replace the
global task tracker or the individual audit records. Unreleased entries may
describe work that is implemented but not yet verified; verification status is
recorded by the task evidence.

## Unreleased

- Created the Arc 0.1 Stage 0 compiler foundation.
- Added lexer, parser, semantic/type checker, reference evaluator, CLI, formatter, examples, fixtures, and tests.
- Adopted the Apache License, Version 2.0 for Arc-owned repository content;
  see [`LICENSE`](LICENSE), [`NOTICE`](NOTICE), and
  [`docs/third-party-notices.md`](docs/third-party-notices.md).
- Global Task 21 is verified with the complete Apache-2.0 license, notice,
  dependency-boundary, and SPDX evidence.
- Added repository contribution, conduct, security, and support guidance for
  Global Task 22.

## Release-entry rules

- Group entries under `Unreleased` until a release is deliberately created.
- Describe user-visible behavior, compatibility changes, security changes,
  tooling changes, and known limitations without claiming native compilation or
  self-hosting before their evidence gates pass.
- Link an exact global task, decision record, or issue when one exists.
- Preserve third-party attribution and upstream notices when a dependency is
  added or redistributed.

## License

Arc-owned repository content is distributed under the Apache License, Version
2.0. See [`LICENSE`](LICENSE) and [`NOTICE`](NOTICE).
