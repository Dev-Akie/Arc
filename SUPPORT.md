<!-- SPDX-License-Identifier: Apache-2.0 -->

# Arc support

## Getting help and self-service

Arc is an experimental Stage 0 bootstrap compiler. Before requesting help,
please read [`README.md`](README.md), the relevant `spec/` record, the
applicable task audit, and the current project note. Run the smallest relevant
command and include its exact output:

```text
python -m compiler.stage0.arc0 version
python -m unittest discover -s tests -v
python scripts/build_stage0.py --check
```

For a useful question, include the host operating system and architecture,
Python version, Arc source or a minimal reproduction, command line, expected
behavior, observed behavior, and whether the issue is a lexer, parser,
type-checker, evaluator, IR, CLI, documentation, or tooling concern. Remove
credentials, private source, and security-sensitive details.

## Questions, bug reports, and feature requests

This repository currently has no public support channel or configured issue
tracker URL. Do not invent an email address or external forum. When a public
issue tracker is configured, use it for ordinary reproducible questions, bug
reports, and feature requests according to its templates.

- A **question** should include what you tried and the relevant evidence.
- A **bug report** should include a minimal reproduction, expected behavior,
  observed behavior, and the exact task or specification boundary involved.
- A **feature request** should explain the user problem, proposed semantics,
  compatibility impact, tests, and whether an Arc decision record is needed.
- A **documentation request** should identify the inaccurate or missing record
  and cite the authoritative `Arc.md` section when applicable.

Do not use a public support channel for a vulnerability or private incident.
Follow [`SECURITY.md`](SECURITY.md) instead. Do not post personal data,
credentials, proprietary code, or uncoordinated exploit details.

## Scope and limitations

Support is limited to the documented Stage 0 subset, repository checks, and
the evidence-backed behavior currently present. Native x86-64 Linux/ELF code
generation, Arc-owned runtime and standard library, package installation,
Arc-written compiler code, and self-hosting are not yet supported claims.

Arc-owned repository content is distributed under the Apache License, Version
2.0. See [`LICENSE`](LICENSE), [`NOTICE`](NOTICE), and
[`docs/third-party-notices.md`](docs/third-party-notices.md).
