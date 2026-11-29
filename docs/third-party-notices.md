# Third-party notices and dependency boundary

Reviewed: 2026-11-29

Arc is licensed under the Apache License, Version 2.0. This note records the
third-party review performed when the project adopted Apache-2.0. It does not
relicense any third-party component and does not replace an upstream license or
notice file.

## Repository contents reviewed

- No vendored third-party source tree, downloaded package, binary dependency,
  or generated third-party artifact is present in the repository.
- The Python implementation imports only Python's standard library. There is
  no `requirements.txt`, `pyproject.toml`, package-lock file, or other package
  manifest that declares a bundled Python dependency.
- The Arc-owned source files carry `SPDX-License-Identifier: Apache-2.0`.
  Existing third-party notices, if added in the future, must be preserved and
  must not be overwritten by this repository's headers.

## Temporary bootstrap dependency

The Stage 0 compiler uses Python 3.13.17 and its standard library as a
temporary host dependency. The dependency register describes Python as
`temporary_bootstrap_dependency`; Python is not an Arc application runtime,
not an Arc-to-Python translation target, and is not redistributed by this
repository. The applicable Python upstream license remains with the Python
distribution used by the host.

## Host-only toolchain dependencies

`docs/toolchain-lock.json` records LLVM/Clang/LLD/LLDB 23.1.6, CMake 4.4.4,
Ninja 1.13.2, and the Python `unittest` runner as host-side bootstrap tools.
They are not bundled in Arc source distributions or in this repository. Their
respective upstream licenses and notices remain applicable to the installed
tools and to any future distribution that actually includes them.

The current lock also records that these Windows host tools are not evidence of
the selected x86-64 Linux/ELF target and do not establish native Arc output.

## Future additions

Before vendoring, downloading into a release archive, or bundling any external
component, maintainers must add its upstream name, version, source URL, license,
copyright/attribution notices, and redistribution conditions here or in the
component's preserved notice file. A future third-party notice must not be
invented from an unverified assumption.
