<!-- SPDX-License-Identifier: Apache-2.0 -->

# Global Task 75 — Stage 0 toolchain pin and procedure

Status: verified

## Exact authoritative definition

`Arc.md:8030` defines Global Task 75 as:

> Pin the Stage 0 toolchain version and record its exact installation/build procedure.

This record covers the temporary Stage 0 host toolchain only. It does not
claim that the first x86-64 Linux/ELF native target is available.

## Pinned Stage 0 toolchain

The Stage 0 implementation language is Python 3.13.17, using the Python
standard library only. The pinned executable path on the verified Windows
x86-64 bootstrap host is:

```text
C:\Users\Administrator\AppData\Local\Programs\Python\Python313\python.exe
```

The repository lock is `docs/toolchain-lock.json`. Its test runner pin is:

```text
python -m unittest discover -s tests -v
```

The existing Task 18 host-tool record remains authoritative for the broader
bootstrap inventory (LLVM 23.1.6 tools, CMake 4.4.4, Ninja 1.13.2, and
debugger/inspection utilities). Task 75 specifically freezes the Stage 0
implementation/test tool and the procedure that builds and verifies the
bootstrap compiler.

## Exact installation procedure

The host installation metadata was inspected with `winget` on 2026-12-01:

```text
winget show --id Python.Python.3.13 --exact --source winget --accept-source-agreements
```

The inspected package is `Python.Python.3.13`, version `3.13.17`, published
by the Python Software Foundation. Its official installer metadata is:

```text
Installer type: burn
Installer URL: https://www.python.org/ftp/python/3.13.17/python-3.13.17-amd64.exe
Installer SHA-256: 5da012101ba2e17113a9a1cd901e9ce1441086f2b7ecb5de06ec94163899a190
```

To install the pinned bootstrap interpreter on a compatible Windows x86-64
host, use the exact package/version command:

```text
winget install --id Python.Python.3.13 --exact --version 3.13.17 --source winget --accept-source-agreements --accept-package-agreements
```

This project run did not execute the install command because the exact
interpreter is already installed at the pinned path. The installed state was
verified with `python --version` (`Python 3.13.17`) and the executable path
above. No unpinned Python package or external Python dependency is required.

## Exact build and verification procedure

From the repository root, run these commands in order:

```text
python --version
python scripts/validate_toolchain_lock.py
python scripts/build_stage0.py --check
python -m compileall -q compiler
python -m unittest discover -s tests -q
python scripts/check_reproducible_stage0.py
git diff --check
```

Expected boundaries and results:

- `validate_toolchain_lock.py` reports `lock_valid: true` and native status
  `blocked` because the current Windows host has no verified Linux/ELF
  assembler-linker environment. The exact report phrase is preserved here:

  ```text
  native status `blocked`
  ```
- `build_stage0.py --check` emits a deterministic source manifest with
  `status: bootstrap_compiler` and the recorded boundary `native_output=false`
  (`native_output: false` in the JSON manifest); it does not emit a
  native executable or translate Arc into Python.
- The test suite runs with Python's standard-library `unittest` runner.
- The reproducibility check verifies a clean-copy bootstrap run; it is not
  self-hosting or native-output evidence.

## Boundaries

Python remains strictly temporary Stage 0 infrastructure and is not Arc's
permanent compiler, application runtime, or a high-level translation target.
The reference evaluator remains a separate semantic oracle and is not native
compilation. Arc's long-term requirement remains an Arc-written compiler,
successive self-compilation generations, native/conformance evidence, and a
clean build without the Python source implementation.

## Verification record

- Test-first evidence: the initial Task 75 focused run failed because this
  record and ADR 0018 were absent; the missing artifacts were reported by the
  focused tests.
- Implementation commit: `9acc746edc197e496d1edd8555a1db5a8ea15eaf`
  (`feat: record task 75 stage0 toolchain procedure`) is pushed to
  `origin/main`.
- Focused Task 75 suite: 5/5 passed.
- Complete local suite: 365 tests passed in 284.811 seconds.
- Normal audit generation: 770 individual records emitted successfully.
- Documentation links: `checked=157 local_links=53 errors=0`.
- Project-board suite: 5/5 passed; board remains 64 phases and 860 tasks.
- Stage 0 check: `status=bootstrap_compiler`, `native_output=false`.
- Toolchain validator: `lock_valid=true`, host tools `pinned`, native status
  `blocked` with the documented Windows/Linux-ELF limitation.
- Reproducibility check: `clean_copy=true`, `manifest_match=true`,
  `tests_passed=true`.
- `git diff --check`: passed.
- Independent public clone of `https://github.com/Dev-Akie/Arc.git` at
  revision `9acc746edc197e496d1edd8555a1db5a8ea15eaf`: all recorded checks
  passed, clean clone/tree, 365 tests with two expected skips, and generated
  770-record audit.

These results verify the Task 75 pin and procedure only. They do not claim
native output, a permanent Python compiler, evaluator/native equivalence, or
Arc self-hosting.
