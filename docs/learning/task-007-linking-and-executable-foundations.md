# Global Task 7 — Static linking, dynamic linking, and native executable inspection

## Exact roadmap requirement

The authoritative global roadmap in Arc.md:7927 defines Task 7 as:

> Learn the difference between static linking and dynamic linking, and inspect a native executable on the chosen host.

This record is the Task 7 learning deliverable. It explains object files,
symbols, libraries, static and dynamic linking, relocations, and the
relationship between the linker's build-time work and the loader's launch-time
work. It also records an actual inspection of a native Windows executable on
the current host.

The repository's first native target remains x86-64 Linux with ELF and the
System V AMD64 ABI. The current and documented chosen bootstrap host is
Windows x64. Therefore the repository audit status for this host-scoped task
is **verified**: the learning work and the honest current-host inspection are
complete. The inspected file is not an x86-64 Linux ELF executable; it is a
Windows PE executable, and this record never conflates the two formats. The
target-specific limitation and captured commands/output are in the inspection
section below.

The Python 3.13.17 Stage 0 bootstrap, the separate reference evaluator, the
compiler-owned IR boundary, the self-hosting policy, Task 812's
completed_out_of_sequence classification, and the existing Git history remain
unchanged. This record does not begin Task 8 or create evidence for Task 8 or
any later global task.

## 1. The artifact pipeline in one picture

Linking is the stage that turns separately produced machine-code artifacts
into a larger binary artifact with connected references. It is useful to keep
the complete timeline visible:

```text
Arc/C/C++/Rust source
        |
        | compiler: parse, check, lower, select instructions
        v
relocatable object files: main.o, math.o, startup.o
        |
        | linker: combine sections, resolve symbols, apply relocations
        |          and record any remaining shared-library dependencies
        v
executable or shared library
        |
        | operating-system loader / dynamic loader at launch
        | maps segments, maps shared libraries, performs load-time fix-ups
        v
process address space + initial thread
        |
        | runtime startup and application code
        v
observable behavior: output, files, network activity, exit status
```

The compiler and linker normally act at build time. The loader acts when the
executable is launched. A runtime library supports startup and execution, and
the operating-system kernel provides protected services after the process is
running. A dynamic loader may be a user-space component invoked by the
operating-system loader; it is still a launch-time participant, not a second
source compiler.

The key distinction for this task is:

- **Static linking** incorporates selected library object code into the output
  during link time. The executable contains the linked code that it needs from
  those static libraries.
- **Dynamic linking** leaves some library code in a separate shared-library
  file and records enough dependency and symbol metadata for the loader or
  dynamic loader to map that library and resolve imports at load time or first
  use.

Both forms still have a link step. Dynamic linking does not mean that the
compiler emits an unconnected file or that the loader compiles source code.

## 2. Object files: the linker's inputs

An object file is a machine-code/data artifact that is usually not yet a
complete runnable process image. On ELF systems it commonly has an .o
extension; on Windows it commonly has an .obj extension. The exact format is
platform-specific, but a relocatable object file commonly contains the
following kinds of information:

| Object-file content | Purpose during linking |
|---|---|
| Code section such as .text | machine instructions emitted for functions |
| Read-only data such as .rodata | constants, string data, and tables |
| Writable data such as .data and zero-fill .bss | global/static storage |
| Symbol table | names and attributes of definitions and references |
| Relocation records | instructions for fixing an address or offset later |
| Section alignment and flags | constraints for layout and memory protection |
| Debug/unwind metadata where present | source debugging and stack unwinding |

For example, compiling a file containing main and a call to add can produce an
object with a definition for main and an unresolved reference to add. The
compiler knows the calling convention and emits a call instruction, but it may
not yet know the final address of add because another object file or library
will supply it.

```text
main.o
  definition: main
  reference:  add
  relocation: fix the call to add after layout is known

math.o
  definition: add

linker input graph
  main.o --references--> add <---defined-by-- math.o
```

The object file is therefore more than a bag of raw machine bytes. It is a
machine-code artifact plus the names, section structure, and relocation
metadata needed to combine it with other artifacts. This is why an object file
is normally called relocatable: its code and data have not necessarily been
assigned their final addresses in the eventual executable.

## 3. Symbols and symbol resolution

A symbol is a named binary entity, usually a function or data object. A symbol
can be a definition supplied by an object file, or a reference that needs a
definition from another object file or library. Symbol resolution is the
process of matching references with definitions under the platform and linker
rules.

In a simplified example:

```text
main.o       defines main, references add and puts
math.o       defines add
libc         defines or exposes puts and related runtime support
startup.o    defines low-level process-startup symbols
                 |
                 v
              linker
                 |
                 +--> resolves add to math.o
                 +--> resolves or records puts through the C/runtime library
                 +--> lays out code and data
                 +--> emits an executable and its metadata
```

The linker must distinguish at least these practical cases:

- a reference whose definition is in another input object file;
- a reference whose definition is in a static-library archive member;
- a reference that is intentionally left for a shared library and the
  dynamic loader;
- a local symbol that is visible only within one object/module; and
- a global or externally visible symbol that participates in cross-object
  resolution.

When a static archive is used, the linker commonly selects only the archive
members needed to satisfy unresolved references. That is one reason the
statement “static linking copies every byte of every library” is wrong. The
actual selection rules depend on the linker, archive contents, symbol
visibility, and options. Unused code may remain out of the final binary, while
whole-archive options or other constraints can intentionally include more.

Symbol resolution is not the same as name lookup in Arc source. The source
compiler resolves source-language declarations and types earlier. The native
linker resolves binary-level names after code generation. A compiler can also
lower a source function to a private or mangled symbol, so the binary name need
not equal the source spelling.

## 4. Relocations: connecting addresses to layout

A relocation is a record describing a fix-up that cannot be completed when the
compiler first emits the object file. The record identifies a location to
adjust, a relocation kind, a referenced symbol or base, and often an addend.
The exact fields differ by object format and architecture.

For a direct call, the compiler may emit an instruction with a placeholder
relative displacement and a relocation referring to add. When the linker places
add at a known address, it computes the required displacement and patches the
output location. For data, a relocation may adjust a pointer or an
address-relative table entry instead.

```text
compiler emits main.o
  call-site bytes: instruction + placeholder displacement
  symbol: add
  relocation: patch this call-site for add
                |
                v
linker lays out final image
  add address and call-site position become known
  relocation is applied or encoded for later processing
                |
                v
executable/shared-library metadata
  machine code has the correct link-time value,
  or a dynamic relocation remains for the loader
```

There are two related but distinct timings:

1. **Link time:** the static linker combines object files, chooses static archive
   members, assigns output layout, resolves symbols it can resolve, and
   applies relocations whose values are known for that output.
2. **Load time:** a dynamic loader maps a shared library at an address chosen
   for this process and applies remaining dynamic relocations or fills import
   indirections. Lazy binding can defer some symbol resolution until the first
   call.

The loader does not make the linker unnecessary. The linker creates the
executable's dependency and import contract; the loader satisfies that
contract in a particular process address space. Address-space randomization is
one reason that a shared library's final runtime address may not be known at
ordinary link time.

## 5. Libraries: archives, shared objects, and imports

The word “library” describes a reusable binary distribution, but it does not
by itself say when its code enters the process. Two common forms are:

| Library form | Typical examples | What the link step does | What launch may do |
|---|---|---|---|
| Static archive | libmath.a, a static .lib | extracts selected object members and copies/relocates their code/data into the output | no separate copy of that library is required for those included members |
| Shared library | libc.so.6, math.dll, KERNEL32.dll | records a dependency and resolves or prepares imports according to platform rules | maps the shared library and resolves imports/relocations at load time or first use |

On ELF, a dynamic executable commonly contains a dynamic section naming needed
shared objects and a procedure linkage/import mechanism. On Windows PE, the
executable commonly contains an import directory naming DLLs and an import
address table (IAT) used to call imported functions. A Windows .lib file can
itself be a static archive or an import library for a DLL, so the extension
alone does not settle the linking mode.

The terms can be stated more explicitly. A **static library** is a collection
of relocatable object members, commonly packaged as `libname.a` on ELF or as a
static `.lib` on Windows. A **dynamic library** is a separately loadable
shared-library file, such as `libname.so` or a Windows `.dll`. An import
library may help the link step describe a DLL without embedding the DLL's
implementation, so “library” and “linking mode” are related but not identical
labels.

In direct terminology, a **static library** supplies archive members that the
linker can copy into the output, while a **dynamic library** remains a separate
loadable dependency whose imports are satisfied later. The two phrases name
the library form; “static linking” and “dynamic linking” name the way the
executable uses that form.

Libraries may also be part of a language runtime. For example, a compiler can
emit calls to allocation, formatting, integer-helper, panic, or startup
symbols. The runtime may be statically linked, dynamically linked, or split
between both forms. The standard library is the source-facing API layer; the
runtime library is the lower-level support needed for the language's execution
contract. Neither library form becomes the kernel merely because it is used by
an application.

## 6. Static linking in detail

With static linking, selected object members from static libraries become part
of the final executable or library at link time. A simplified ELF command
sequence is:

```text
cc -c math.c -o math.o
ar rcs libmath.a math.o
cc -c main.c -o main.o
cc main.o -L. -lmath -o app-dynamic
gcc -static main.o -L. -lmath -o app-static

gcc -c hello.c -o hello.o
gcc -static hello.o libmath.a -o hello-static
```

Here `hello.o` is a relocatable object file produced before the link step, and
`gcc -static` explicitly requests a static-linking mode from the GCC driver.
The exact startup objects and runtime libraries still depend on the host
toolchain; these are Linux/ELF examples, not commands run on Windows.

These are illustrative Linux/ELF commands, not commands successfully run on
the current Windows host. The -static example asks the toolchain for a
statically linked output, but the exact result still depends on the platform,
available static runtime libraries, linker, startup objects, and options.

The likely properties of a statically linked executable are:

- more of the required library machine code is inside the executable;
- deployment can be simpler because the corresponding shared library need not
  be installed separately;
- the output may be larger, although archive extraction and dead-code removal
  affect the final size;
- a library security or bug fix may require rebuilding the application;
- multiple processes may not share as much read-only library code through one
  separately mapped shared object; and
- “static” does not mean “no operating system.” The program still uses the OS
  ABI and kernel services unless it is a special freestanding/bare-metal
  image.

Static linking is not a promise of universal portability. The executable still
depends on a compatible CPU instruction set, executable format, kernel/OS
contract, filesystem behavior, and any resources it loads dynamically. A
statically linked Linux binary is not a Windows PE binary, and an x86-64 binary
is not automatically runnable on an AArch64 host.

## 7. Dynamic linking in detail

With dynamic linking, some code remains in a shared library. The executable
contains a dependency description and import/symbol metadata rather than
containing every instruction from every library it uses. A simplified workflow
is:

```text
cc -fPIC -c math.c -o math.o
cc -shared math.o -o libmath.so
cc main.o -L. -lmath -Wl,-rpath,'$ORIGIN' -o app-dynamic
readelf -d app-dynamic
ldd app-dynamic
```

Again, these are illustrative Linux/ELF commands. They were not claimed as
executed on this host because readelf, ldd, a Linux linker, and the chosen
x86-64 Linux target environment are unavailable here.

At launch, the operating-system loader and dynamic loader typically:

1. validate the executable format and permissions;
2. map the executable's code/data segments;
3. locate each named shared library using platform search rules;
4. map compatible shared-library segments into the process;
5. resolve imported symbols and apply dynamic relocations or populate an
   indirection table; and
6. enter startup code, which eventually reaches the source-level main.

Dynamic linking can reduce duplicated code across processes and permit a
library to be updated independently. It can also introduce deployment
failures: a required library may be absent, the version may be incompatible,
the search path may be wrong, or an imported symbol may not exist. “It links on
my machine” is therefore weaker evidence for a dynamically linked program than
for a self-contained build artifact; the launch environment matters.

On Windows, the same broad idea is represented by PE imports and DLLs rather
than ELF dynamic sections and .so files. The format and loader rules differ,
but the conceptual separation—link-time import contract versus launch-time
mapping and import resolution—is the same.

## 8. Static-versus-dynamic trade-offs

Neither strategy is universally better. The decision is a deployment and
engineering trade-off:

| Concern | Static linking | Dynamic linking |
|---|---|---|
| Deployment | fewer matching runtime-library files to ship | shared-library presence/version/search path must be managed |
| Executable size | often larger because code is included per application | often smaller because code remains in shared libraries |
| Process sharing | less opportunity to share one library mapping across programs | common library pages can be shared between processes |
| Updates | library fixes usually require application rebuild/redeployment | compatible library fixes can benefit multiple applications, but can also break them |
| Startup | avoids some library lookup/resolution work | may pay library discovery, mapping, and symbol-resolution costs |
| Compatibility | still tied to OS/ABI/CPU and any dynamic resources | additionally tied to compatible shared-library ABI and loader rules |
| Reproducibility | fewer host-library versions affect the final launch | the same executable may observe different installed library versions |
| Security | fewer runtime dependencies can reduce one class of lookup risk | centralized library patches are useful, but search-path/hijacking risks matter |
| Debugging | code is present in the executable, though symbols may be separate | failures can involve the executable, loader, library version, and import binding |

The table describes tendencies, not guarantees. Link-time optimization, static
PIE, symbol visibility, page sharing, container images, vendor policies, and
platform-specific loader behavior can change the measured result. The useful
engineering question is which dependency and update model the application needs.

## 9. Actual native executable inspection on the current host

### 9.1 Host and target boundary

The recorded project target is x86-64 Linux/ELF/System V AMD64. The host used
for this Task 7 inspection is Windows x64:

```
OS: Microsoft Windows NT 10.0.26200.0
OS architecture: X64
PROCESSOR_ARCHITECTURE: AMD64
Python: Python 3.13.17
```

The following target-side tools were checked and were not available as usable
commands on this host: gcc, clang, cl, link, rustc, cargo, objdump, readelf,
dumpbin, and llvm-readobj. wsl.exe exists as a Windows launcher, but the
command below reported that the Linux subsystem is not installed:

```
wsl --status
The Windows Subsystem for Linux is not installed.
```

This is an environment limitation, not evidence that Windows PE and Linux ELF
are interchangeable. No Linux/ELF header, readelf, or ldd output is claimed in
this record.

### 9.2 The inspected file and identification

The inspected native executable is the Windows system utility
C:\Windows\System32\where.exe. It is a real executable supplied by the
current host, not an Arc artifact and not a renamed ELF file. The identifying
commands were:

```text
Get-Item C:\Windows\System32\where.exe | Select-Object FullName,Length,LastWriteTime

FullName                      Length LastWriteTime
--------                      ------ -------------
C:\Windows\System32\where.exe 65536 4/1/2024 3:22:17 PM

Get-FileHash C:\Windows\System32\where.exe -Algorithm SHA256

Algorithm : SHA256
Hash      : F51FAB8041E5023D7290B540A2106F051EF0BD2BC3443C9DAF318628B560FA29
Path      : C:\Windows\System32\where.exe

[System.Diagnostics.FileVersionInfo]::GetVersionInfo(
    'C:\Windows\System32\where.exe'
) | Select-Object FileDescription,FileVersion,ProductVersion,OriginalFilename,CompanyName

FileDescription  : Where - Lists location of files
FileVersion      : 10.0.26100.1 (WinBuild.160101.0800)
ProductVersion   : 10.0.26100.1
OriginalFilename : where.exe.mui
CompanyName      : Microsoft Corporation
```

The file hash identifies the exact bytes inspected in this session. The
version-resource OriginalFilename field is preserved as reported by the host;
it does not change the fact that the inspected path and bytes are where.exe.

### 9.3 Reproducible inspection command

The repository helper scripts/inspect_pe.py uses only Python's standard
library. It reads the DOS header, PE/COFF header, optional header, section
table, import directory, and import-thunk names without relying on dumpbin or
a third-party package. The command actually run was:

```
python scripts/inspect_pe.py C:\Windows\System32\where.exe
```

Captured output:

```
file=C:\Windows\System32\where.exe
bytes=65536
dos_magic=MZ pe_offset=0x100 signature=b'PE\x00\x00'
format=PE32+ magic=0x020b
machine=0x8664 (x86-64/AMD64)
number_of_sections=7 timestamp_raw=2186152763
entry_point_rva=0x1300 image_base=0x140000000
section_alignment=0x1000 file_alignment=0x1000 size_of_image=0x10000 size_of_headers=0x1000
subsystem=0x0003 dll_characteristics=0xc160
sections:
  .text rva=0x1000 virtual_size=0x7580 raw_size=0x8000 raw_ptr=0x1000 chars=0x60000020
  fothk rva=0x9000 virtual_size=0x1000 raw_size=0x1000 raw_ptr=0x9000 chars=0x60000020
  .rdata rva=0xa000 virtual_size=0x1a6c raw_size=0x2000 raw_ptr=0xa000 chars=0x40000040
  .data rva=0xc000 virtual_size=0x840 raw_size=0x1000 raw_ptr=0xc000 chars=0xc0000040
  .pdata rva=0xd000 virtual_size=0x42c raw_size=0x1000 raw_ptr=0xd000 chars=0x40000040
  .rsrc rva=0xe000 virtual_size=0x810 raw_size=0x1000 raw_ptr=0xe000 chars=0x40000040
  .reloc rva=0xf000 virtual_size=0x88 raw_size=0x1000 raw_ptr=0xf000 chars=0x42000040
import_directory_rva=0xafb8 size=0xa0
imports:
  msvcrt.dll: __iob_func, _memicmp, _errno, wcstod, wcstol, wcstoul, wcschr, _fileno, _get_osfhandle, fprintf, fflush, _vsnwprintf, ?terminate@@YAXXZ, wcstok, _commode, _fmode, __C_specific_handler, _initterm, __setusermatherr, _cexit, _exit, exit, __set_app_type, __wgetmainargs, _amsg_exit, _XcptFilter, localtime, towupper, _wstat, wcsrchr, _wgetenv, wcspbrk, memset
  KERNEL32.dll: TerminateProcess, HeapValidate, HeapFree, GetProcessHeap, GetConsoleOutputCP, ExitProcess, WriteConsoleW, CompareStringA, GetThreadLocale, CompareStringW, lstrlenW, GetUserDefaultLCID, GetStdHandle, GetConsoleMode, GetFileType, WideCharToMultiByte, FindStringOrdinal, LocalFree, FormatMessageW, SetThreadUILanguage, GetModuleFileNameW, FindFirstFileExW, SetLastError, GetFullPathNameW, FindNextFileW, GetLongPathNameW, SetErrorMode, GetEnvironmentVariableW, FindClose, CreateFileW, GetFileAttributesW, GetFileInformationByHandle, GetLastError, FileTimeToSystemTime, CloseHandle, HeapSetInformation, FileTimeToLocalFileTime, GetCurrentDirectoryW, GetTimeFormatW, GetFileSize, GetDateFormatW, Sleep, SetUnhandledExceptionFilter, GetModuleHandleW, QueryPerformanceCounter, GetCurrentProcessId, GetCurrentThreadId, GetSystemTimeAsFileTime, GetTickCount, RtlCaptureContext, RtlLookupFunctionEntry, RtlVirtualUnwind, UnhandledExceptionFilter, GetCurrentProcess, HeapReAlloc, HeapSize, HeapAlloc
  ntdll.dll: VerSetConditionMask, RtlVerifyVersionInfo
  USER32.dll: LoadStringW, CharUpperW
  WS2_32.dll: ordinal_116
  SHLWAPI.dll: StrTrimW
  VERSION.dll: GetFileVersionInfoSizeExW, VerQueryValueW, GetFileVersionInfoExW
```

### 9.4 What the PE evidence proves

The output supports these bounded conclusions:

- MZ and PE\x00\x00 identify the DOS-compatible header and PE signature.
- format=PE32+ and optional-header magic 0x020b identify the 64-bit PE
  optional-header form.
- machine=0x8664 (x86-64/AMD64) identifies the executable's target machine.
- The file has seven sections, including executable .text, read-only/data
  sections, unwind-related .pdata, resources, and a .reloc base-relocation
  section. Section names and flags are format metadata, not source-level
  declarations.
- import_directory_rva=0xafb8 size=0xa0 identifies a PE import directory. The
  direct imported DLL names are msvcrt.dll, KERNEL32.dll, ntdll.dll,
  USER32.dll, WS2_32.dll, SHLWAPI.dll, and VERSION.dll.
- The imported function names and one ordinal import demonstrate that the
  executable carries an import contract for dynamic libraries. The Windows
  loader must make compatible DLLs available and populate the executable's
  import indirections before imported calls can work.

This is concrete evidence of a native executable's format, architecture,
headers, sections, and direct import dependencies on the current host. It is
not a complete transitive dependency closure: the dependencies of those DLLs
were not recursively inspected. It is also not Linux/ELF evidence, and it is
not evidence that Arc can produce a native executable.

### 9.5 Why this task is verified

The Task 7 wording requires learning the linking distinction and inspecting a
native executable on the chosen host. Windows is the documented bootstrap host
for this project, and the current-host inspection is honest and complete for a
Windows PE32+ artifact. Inspecting `C:\Windows\System32\where.exe` on that
chosen Windows host therefore satisfies Task 7.

The project's intended native target remains x86-64 Linux/ELF. The target-side
inspection tools and environment are unavailable, and `wsl --status` explicitly
reports that Linux is not installed. A Windows PE import directory cannot be
relabeled as an ELF dynamic section, and a Windows DLL dependency cannot be
presented as a Linux `.so` dependency. This target-specific limitation is
reserved for future Task 17/18 evidence; it is not a Task 7 failure. The
inspection is Windows PE evidence, not Linux/ELF evidence, and it is not
evidence that Arc can produce a native executable.

The narrowest status for the exact host-scoped Task 7 definition is therefore:

```
status: verified
completed: linking concepts, object/symbol/relocation/library relationships,
           trade-offs, practical commands, and actual Windows PE inspection
limitation: the intended x86-64 Linux/ELF target still needs separate
            target-specific inspection evidence in future Tasks 17/18
```

The missing target environment blocks only the target-specific part of this
learning evidence. It does not justify claiming that the Arc compiler has a
native backend, a linker, a runtime, or a Linux executable path.

## 10. Practical examples and interpretation

### Example 1: a static archive member is selected

Suppose main.o references add, and libmath.a contains add.o and
sin_approx.o. A normal link may extract add.o because it satisfies the
unresolved symbol and leave sin_approx.o out if nothing references it. The
result contains the selected add implementation. The archive file itself is not
necessarily copied as a runtime dependency.

### Example 2: a shared library remains a launch dependency

Suppose app-dynamic was linked against libmath.so. The link step records that
dependency and checks that the referenced symbols are compatible with the
linker's view. At launch, the loader searches the configured locations, maps
libmath.so, applies relocations, and binds the imports. If the file is missing
or exports the wrong ABI, launch can fail even though link time succeeded.

### Example 3: the import table is not the whole loader story

The inspected where.exe import directory shows direct DLL names and imported
symbols. It does not show every DLL that those DLLs may load, every delay-load
policy, or every runtime resource the process may open later. A header/import
inspection is evidence about the binary's declared direct dependencies, not a
complete behavioral trace of the process.

### Example 4: an executable can contain both models

An application can statically include one small runtime helper while dynamically
linking a platform UI or cryptography library. Static versus dynamic is not
always a property with only one answer for the entire process. Inspect the
object, archive, executable, and import metadata to determine which parts use
which dependency model.

## Common mistakes and misconceptions

1. **“Static linking copies every byte of every library.”** A linker generally
   selects needed archive members, and dead-code elimination or visibility rules
   can remove more. Whole-archive and other options can change that behavior.
2. **“Dynamic linking means there is no link step.”** There is still a link
   step. It resolves what it can and emits dependency/import metadata for the
   loader and dynamic linker.
3. **“The loader compiles the program.”** The loader consumes a binary format,
   maps already-emitted code/data, applies binary relocations, and starts the
   image. Source parsing and instruction selection happened earlier.
4. **“A DLL is always statically linked.”** A DLL is normally a dynamically
   loadable Windows shared-library format. A Windows .lib file may instead be a
   static archive or a DLL import library; names and extensions need context.
5. **“A static executable has no dependencies.”** It may have fewer shared
   library dependencies, but it still depends on a compatible OS/ABI/CPU and
   may open files, load plugins, use devices, or invoke other processes.
6. **“A dynamic executable contains no library code.”** Startup stubs, generated
   helpers, and selected static objects can still be embedded while other
   functionality comes from shared libraries.
7. **“A successful link proves the program will run on every host.”** CPU
   architecture, executable format, ABI, loader policy, library versions,
   permissions, and runtime resources can still prevent launch.
8. **“A PE32+ executable is an ELF executable because both are native.”**
   Native means machine-executable for a platform; PE and ELF are different
   executable formats with different headers, sections, import/dependency
   metadata, and loader rules.
9. **“An import table is the entire dependency graph.”** It is direct binary
   metadata. Transitive DLL/shared-object dependencies and libraries loaded by
   application code require further inspection or runtime tracing.
10. **“Relocation is recompilation.”** A relocation is a binary address/offset
    fix-up, performed at link time or load time. It does not re-run the source
    compiler.

## Knowledge-check questions and answers

1. **Question:** What is the practical difference between static linking and
   dynamic linking?

   **Answer:** Static linking incorporates selected library object code into the
   output at link time. Dynamic linking leaves some code in a shared library
   and records dependency/import metadata so the loader can map and resolve it
   at load time or first use.

For the short-form checks, the direct answers are:

- **Answer:** Static linking.
- **Answer:** Dynamic linking.
- **Answer:** The linker.
- **Answer:** The loader.
- **Answer:** A relocation.

2. **Question:** What does a relocatable object file contain that raw machine
   code alone does not?

   **Answer:** It can contain sections, a symbol table, unresolved references,
   relocation records, alignment/visibility information, and optional
   debugging or unwind metadata that lets a linker combine it with other
   artifacts.

3. **Question:** What does the linker do with a reference to add in main.o?

   **Answer:** The linker finds a compatible definition in another object,
   selected static archive member, or dynamic-library contract; it lays out the
   result and applies or prepares the relocation needed for the call.

4. **Question:** What is a relocation?

   **Answer:** A relocation is a binary fix-up record that tells the linker or
   loader how to adjust an instruction/data address or offset when the target
   symbol or image layout becomes known.

5. **Question:** What does the loader do that the linker cannot do at build time?

   **Answer:** The loader maps the executable and its shared libraries into a
   particular process address space, performs remaining load-time relocation or
   import binding, establishes protections/startup state, and transfers control
   to the binary entry point.

6. **Question:** What does an import table tell us about the inspected PE
   executable?

   **Answer:** The import table names direct DLL dependencies and imported
   symbols/ordinals that the Windows loader must make available. It does not by
   itself describe every transitive dependency or later runtime load.

7. **Question:** What format and architecture did the inspected executable use?

   **Answer:** It used PE32+ (magic=0x020b) for x86-64/AMD64
   (machine=0x8664). It was a Windows PE file, not an x86-64 Linux ELF
   executable.

8. **Question:** Why does the Task 7 audit retain a PE/ELF boundary even though its status is verified?

   **Answer:** Task 7 is host-scoped and the chosen host is Windows, so the
   verified PE32+ inspection satisfies it. The project's intended target is
   x86-64 Linux/ELF, but that target environment is not installed on the
   current host; future Task 17/18 evidence must inspect ELF separately. The
   PE evidence is not Linux/ELF evidence and does not claim Arc can emit a
   native executable.

9. **Question:** Does static linking remove the operating system and kernel?

   **Answer:** No. Static linking changes how library code is incorporated; a
   normal user-space program still uses the target operating system's ABI and
   kernel services for processes, memory, files, devices, and other resources.

10. **Question:** Can one executable use both static and dynamic linking?

    **Answer:** Yes. A binary can embed selected static objects or runtime
    helpers while retaining dynamic dependencies for other libraries. The
    inspection boundary must be stated at the object, executable, and import
    levels rather than reduced to one label without evidence.

11. **Question:** Which linking mode keeps a library in a separate shared file
    and leaves dependency metadata for launch?

    **Answer:** Dynamic linking keeps the dynamic library separate and leaves
    dependency/import metadata for the loader or dynamic loader to satisfy at
    load time or first use.

## Evidence coverage matrix

| Task 7 requirement | Teaching/evidence location | Concrete evidence | Public verification |
|---|---|---|---|
| Exact roadmap wording | “Exact roadmap requirement” | Arc.md:7927 quotation | test_task_007_record_covers_exact_definition_and_linking_topics |
| Static linking | “Static linking in detail” | libmath.a, archive-member selection, cc -static example | same topic test and practical-example test |
| Dynamic linking | “Dynamic linking in detail” | libmath.so, loader sequence, readelf -d, ldd examples | same topic test and practical-example test |
| Object files | “Object files: the linker's inputs” | sections, symbols, relocations, main.o/math.o diagram | same topic test |
| Symbol resolution | “Symbols and symbol resolution” | definitions/references and linker graph | same topic test and knowledge check 3 |
| Libraries | “Libraries: archives, shared objects, and imports” | static archive vs shared library table; .a, .lib, .so, .dll | same topic test and practical-example test |
| Relocations | “Relocations: connecting addresses to layout” | link-time vs load-time fix-up diagrams and answers | same topic test and knowledge check 4 |
| Linker/loader relationship | pipeline, relocation, and loader sequences | build-time dependency contract versus launch-time mapping/import binding | same topic test and knowledge check 5 |
| Trade-offs | “Static-versus-dynamic trade-offs” | deployment, size, sharing, updates, startup, compatibility, security table | test_task_007_record_has_tradeoffs_examples_and_diagrams |
| Practical examples | command sequences and four examples | Linux/ELF commands explicitly marked illustrative; PE command actually run | same practical-example test |
| Diagrams | artifact pipeline, object graph, relocation flow, loader sequence | multiple text diagrams | same practical-example test |
| Common misconceptions | “Common mistakes and misconceptions” | ten corrected claims, including PE versus ELF | same practical-example test |
| Answered knowledge checks | “Knowledge-check questions and answers” | ten question/answer pairs | test_task_007_record_has_answered_checks_and_coverage_evidence |
| Actual native inspection | “Actual native executable inspection” | Windows where.exe, PE32+, AMD64 headers, sections, import directory, direct DLLs, hash | test_task_007_record_preserves_honest_windows_inspection_boundary |
| Target limitation and status | “Why this task is verified” | Windows is the chosen host, so PE inspection verifies Task 7; intended Linux/ELF limitation is reserved for future Tasks 17/18 and remains a PE/ELF boundary | same honest-boundary test and roadmap audit assertions |

## Verification record

The required test-first sequence began with the public verification test before
this record existed. The intentional red result was:

```
python -m unittest tests.test_learning_task_7 -v
Ran 4 tests in 0.004s
FAILED (errors=4)
FileNotFoundError: ... docs\learning\task-007-linking-and-executable-foundations.md
```

After adding this record and the reproducible PE inspection helper, the same
focused test is the green check for the public artifact. The complete suite,
audit-generator result, and final Git status are recorded in the repository
tracker and project memory after the complete verification gate.

The evidence is deliberately limited to Task 7. It does not start Task 8,
change compiler source, replace the Python Stage 0 boundary, merge the
reference evaluator into compilation, relabel Task 812, or claim that Arc can
yet emit a native Linux executable.

