# Task 18 — Host toolchain and bootstrap tools

## Authoritative requirement

The exact global Task 18 definition in `Arc.md` is:

> Install and pin the selected host compiler/toolchain, assembler, linker, debugger, build utilities, and test tools used only for bootstrapping.

This record covers the selected Windows x86-64 bootstrap host. It does not claim that the first native target is available.

## Selected host and first target

The selected bootstrap host is Windows x86-64. The first native target remains x86-64 Linux with ELF and the System V AMD64 ABI, as recorded by `docs/target-config.json` and the Task 17 selection record.

The host inventory below is intentionally a bootstrap inventory. The host tools are not target evidence:

```text
Windows x86-64 host
        |
        +-- pinned bootstrap tools (this Task 18 record)
        |
        `-- first native target: x86-64 Linux / ELF / System V AMD64
                `-- unavailable: WSL reports Linux is not installed
```

The complete selected-target environment is still unavailable. `wsl --status` reports that the Windows Subsystem for Linux is not installed, and there is no verified Linux/ELF sysroot, runtime, and target execution path in this lock. Windows LLVM tools can serve the bootstrap host, but their presence must not be described as native Arc output for Linux/ELF.

## Pinned host inventory

The machine-checked lock is `docs/toolchain-lock.json`. It records exact versions, executable paths or portable command aliases, and roles:

| Tool | Version | Executable or alias | Role | Boundary |
| --- | --- | --- | --- | --- |
| Python | 3.13.17 | `C:\Users\Administrator\AppData\Local\Programs\Python\Python313\python.exe` | Bootstrap language and test-tool host | Temporary Stage 0 only |
| `clang` | LLVM 23.1.6 | `C:\Program Files\LLVM\bin\clang.exe` | Compiler/toolchain | Windows host tool only |
| `clang++` | LLVM 23.1.6 | `C:\Program Files\LLVM\bin\clang++.exe` | Compiler/toolchain | Windows host tool only |
| clang integrated assembler | LLVM 23.1.6 | `C:\Program Files\LLVM\bin\clang.exe` | Assembler | Windows host tool; not a Linux/ELF environment |
| `ld.lld` | LLVM 23.1.6 | `C:\Program Files\LLVM\bin\ld.lld.exe` | Linker | Windows host tool; not a complete Linux/ELF link environment |
| `lldb` | LLVM 23.1.6 | `C:\Program Files\LLVM\bin\lldb.exe` | Debugger | Windows host tool only |
| `llvm-objdump` | LLVM 23.1.6 | `C:\Program Files\LLVM\bin\llvm-objdump.exe` | Build/inspection utility | Windows host tool only |
| `llvm-readobj` | LLVM 23.1.6 | `C:\Program Files\LLVM\bin\llvm-readobj.exe` | Build/inspection utility | Windows host tool only |
| CMake | 4.4.4 | `cmake` via `C:\Users\Administrator\AppData\Local\Microsoft\WinGet\Links\cmake.exe` | Build utility | User-scope Winget alias on the host |
| Ninja | 1.13.2 | `ninja` via `C:\Users\Administrator\AppData\Local\Microsoft\WinGet\Links\ninja.exe` | Build utility | User-scope Winget alias on the host |
| Python `unittest` | 3.13.17 | `python -m unittest discover -s tests -v` | Test tool | Standard-library bootstrap test runner |

The installed LLVM commands report version 23.1.6. CMake reports version 4.4.4, Ninja reports version 1.13.2, and the pinned Python executable reports version 3.13.17. The focused Task 18 test checks the lock's exact values, paths, required roles, and target-availability boundary.

## Bootstrap and self-hosting boundaries

- Python 3.13.17 is temporary Stage 0 infrastructure. It is not Arc's permanent compiler implementation language.
- The compiler is not a high-level-language transpiler. No lock entry authorizes translating Arc into Python, C++, or another high-level language as a permanent implementation.
- The reference evaluator remains a separate semantic oracle. A bootstrap test runner or evaluator result is not native compilation evidence.
- This record does not claim native code generation, a Linux executable, target execution, or self-hosting.
- The long-term requirement remains an Arc-written compiler that can compile itself after the native toolchain and compiler milestones are genuinely complete.

## Verification evidence

Test-first evidence for this artifact:

1. `python -m unittest tests.test_task_18_toolchain_lock -v` was run before this record and the new lock fields existed. It ran 3 tests with 1 failure and 1 error: the Task 18 record was missing and `first_native_target` was absent from the partial lock. The authoritative-definition test passed.
2. After adding the lock and record, the same focused command passed all 3 tests.
3. Direct host probes confirmed:
   - Python 3.13.17 at the pinned executable path.
   - LLVM 23.1.6 for `clang`, `clang++`, `ld.lld`, `lldb`, `llvm-objdump`, and `llvm-readobj` under `C:\Program Files\LLVM\bin`.
   - CMake 4.4.4 and Ninja 1.13.2 through the recorded user-scope Winget aliases.
   - `wsl --status` reports that Linux is not installed.
4. `git diff --check` is required for the final working-tree verification of these three permitted files.

The evidence supports the narrow claim that the selected host bootstrap tools are installed and pinned. It does not support the stronger claim that the selected x86-64 Linux/ELF target environment is installed.
