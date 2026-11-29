<!-- SPDX-License-Identifier: Apache-2.0 -->

# Security policy

## Current security status

Arc is an experimental temporary Stage 0 bootstrap compiler. Python 3.13.17 is a
temporary implementation dependency, the reference evaluator is a separate
semantic oracle, and native code generation, unsafe boundaries, package
installation, and network access are not enabled by the current slice.

The evaluator applies execution and recursion limits for hostile or accidental
infinite programs. These limits are development safeguards, not a claim that
the future native compiler or runtime is memory-safe or production-ready.

## Reporting a vulnerability

Do not disclose a suspected vulnerability, exploit, credential, private source,
or other sensitive material in a public issue, pull request, or discussion.

This repository currently does not publish a private security email address or
other dedicated security contact. Do not invent or guess one. Until a private
channel is published by the project, keep sensitive investigation details
local and record only non-sensitive status in the Obsidian project note.

When a supported private reporting channel is established, a report should include:

- a concise description and affected component or commit;
- the smallest safe reproduction, with secrets removed;
- expected and observed behavior;
- impact assessment and any known mitigations; and
- whether the report is already known to have been disclosed elsewhere.

Maintainers should acknowledge receipt through the configured private channel,
limit access to people who need the information, investigate and coordinate a
fix, and agree on a disclosure date with the reporter. Do not publish exploit
details before coordination. Good-faith security reporting must not be met
with retaliation.

## Scope and dependency boundary

Report issues affecting the Arc-owned compiler, reference-evaluator isolation,
CLI, build scripts, repository automation, examples, tests, or documented
bootstrap boundary. Python, LLVM/Clang/LLD/LLDB, CMake, Ninja, and other host
tools retain their upstream security processes and licenses; see
[`docs/third-party-notices.md`](docs/third-party-notices.md).

Arc-owned content is distributed under the Apache License, Version 2.0. The
license does not make a security or fitness guarantee; see [`LICENSE`](LICENSE).
