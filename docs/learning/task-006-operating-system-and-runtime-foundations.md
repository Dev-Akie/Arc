# Global Task 6 — Operating systems, kernels, system calls, loaders, linkers, and runtime libraries

## Exact roadmap requirement

The authoritative global roadmap in `Arc.md` defines Task 6 as:

> Learn the role of an operating system, kernel, system calls, loaders, linkers, and runtime libraries.

This record is the Task 6 learning deliverable. It explains how a program
becomes a running process and how that process crosses the boundaries between
user code, runtime libraries, the operating-system kernel, and hardware. It is
learning evidence, not a claim that Arc's native backend, native runtime,
self-hosted compiler, or Linux toolchain is complete.

The Python 3.13.17 Stage 0 bootstrap, the separate reference evaluator, the
compiler-owned IR boundary, the self-hosting policy, and the existing Git
history remain unchanged. This record does not begin Task 7 or create evidence
for any later task.

## 1. The role of an operating system

An operating system (OS) is the software layer that coordinates hardware and
provides controlled abstractions to programs. It lets an application use CPU
time, memory, files, devices, networks, timers, and other processes without
requiring every application to implement its own hardware driver or protection
mechanism. The OS also decides which operations are allowed and isolates one
program's state from another program's state.

At a high level, an OS provides several related services:

| Service | What the OS coordinates | Why a program needs it |
|---|---|---|
| Process and thread management | creation, scheduling, suspension, and termination | programs need execution contexts and fair or policy-driven CPU access |
| Virtual memory | address spaces, page mappings, protection, and reclamation | each process can use a private address-space abstraction instead of raw physical addresses |
| Storage and files | names, directories, file descriptors/handles, caching, and persistence | programs can read and write durable data through a common interface |
| Devices and drivers | keyboards, disks, displays, network adapters, and other hardware | applications use device abstractions instead of programming every controller directly |
| Communication | pipes, sockets, shared memory, signals, and synchronization | processes and threads can exchange data and coordinate |
| Protection and security | identities, permissions, isolation, and auditing | one program is prevented from freely corrupting another program or the kernel |
| Time and events | clocks, timers, interrupts, and wakeups | programs can wait, schedule work, and react to external events |

The OS is therefore more than a user interface. A graphical shell or command
shell is a user-space program that asks the OS to launch programs and connect
resources. The OS remains present when a program has no visible interface at
all, such as a background service or a compiler invoked by a build system.
This process isolation is one of the OS's central responsibilities: a process
gets a protected view of memory and resources instead of being allowed to
overwrite another process's state arbitrarily.

## 2. The kernel and protection boundary

The kernel is the privileged core of an operating system. It manages the
resources and protection rules that ordinary user programs must not control
directly. A kernel commonly contains or coordinates a scheduler, virtual-memory
manager, file-system layer, device drivers, networking, inter-process
communication, and security checks. The exact organization varies: a
monolithic kernel, a microkernel, and hybrid designs place responsibilities at
different boundaries, but all must provide a trusted mechanism for protected
operations.

Most general-purpose systems distinguish at least two execution privilege
levels:

- **User mode** is where ordinary application and runtime code executes. It
  cannot directly execute every privileged instruction, reprogram a device, or
  modify arbitrary page tables.
- **Kernel mode** is where trusted kernel code executes with the privileges
  needed to manage hardware and protected process state.

The distinction is enforced by the processor and memory-management hardware,
not merely by a convention in the programming language. A user-mode process
may request an operation, but the kernel validates the request against the
process identity, memory, file descriptors, and system policy before doing the
operation.

The protection boundary can be pictured as follows:

```text
user mode                                      kernel mode
----------                                     -----------
Arc main / application code
        |
        v
runtime or standard-library wrapper
        |
        | system call instruction / trap
        +-------------------------------------> syscall dispatcher
                                                 |
                                                 +--> validate arguments
                                                 +--> check permissions
                                                 +--> scheduler / VM / VFS / driver
        <-------------------------------------+
        | return value or error
        v
application continues in user mode
```

The kernel is not the same thing as a compiler, linker, or runtime library.
The compiler creates program artifacts, the linker combines artifacts, the
loader starts an artifact, and the kernel provides protected services while
the resulting process runs.

## 3. System calls: the controlled request to the kernel

A **system call** is a defined entry point through which user-mode code asks
the kernel to perform a protected operation or report kernel-managed state.
The request normally carries an operation number and arguments. A processor
instruction changes execution to a kernel entry path; the kernel dispatches the
request, validates it, performs or schedules the operation, and returns a
result or error to user mode.

The system call boundary is a public operating-system interface, but a source
program does not usually need to write the processor instruction itself. A
runtime or standard library supplies a wrapper that translates a convenient
function call into the platform's system-call convention. The wrapper may also
validate arguments, translate errors, buffer data, or combine several calls.

For example, the following is C-like pseudocode for the relationship between
standard streams, file descriptors, and system calls. It is illustrative API
notation, not an Arc language feature:

```text
fd = openat(AT_FDCWD, "notes.txt", O_RDONLY)
n  = read(0, buffer, sizeof buffer)   // fd 0: standard input
write(1, buffer, n)                  // fd 1: standard output
write(2, "warning\n", 8)             // fd 2: standard error
```

`openat` asks the OS to open a path relative to a directory context and return
a handle represented as a file descriptor on POSIX-like systems. `read(0, ...)`
and `write(1, ...)` show that standard input and standard output are ordinary
OS-managed stream bindings with conventional descriptor numbers. The kernel
can reject a request because the path does not exist, permissions are
insufficient, the pointer is not readable, or the stream is closed. A library
wrapper may expose that failure as a return value plus an error indicator.

Not every library call is a system call. A memory copy, string search, parser,
or buffered write can complete entirely in user mode. Conversely, one high-level
library operation may perform several system calls, and a library may use a
faster mechanism for some operations when the OS provides one. The useful
question is whether execution must cross the system-call boundary to access a
kernel-owned resource.

System calls are also not ordinary calls between two functions compiled into
the same protection domain. An ordinary function call changes the instruction
address within user mode and follows the language/ABI calling convention. A
system call changes privilege and enters a kernel-defined dispatch path. That
transition has a cost and a security meaning, so libraries often buffer or
batch I/O rather than crossing it for every byte.

## 4. From source code to a process: the program-to-process path

The following diagram connects the artifacts and runtime layers. It shows why
the operating system, kernel, loaders, linkers, and runtime libraries have
different roles.

```text
source code
    |
    | compiler: parse, check, lower, emit machine code/data
    v
relocatable object files: hello.o, math.o, ...
    |
    | linker (for example, ld) resolves symbols and applies/prepares relocations
    | plus static libraries and dynamic-library dependency metadata
    v
executable file: for example, an ELF program
    |
    | operating-system program loader maps segments and required libraries
    | creates initial process state, stack, protections, and entry-point state
    v
process virtual address space + initial thread
    |
    | runtime startup initializes language/ABI state and calls the source entry
    v
main / application code
    |
    | runtime-library wrapper -> system call -> kernel -> device or filesystem
    v
observable effects: output, files, network traffic, child processes, exit status
```

The compiler and linker work before the program is launched. The loader works
when the executable is launched. Runtime libraries and system calls participate
while the process executes. The boundaries can be optimized or combined in
implementation, but the responsibilities remain conceptually distinct.

## 5. Loaders: turning an executable file into a process

A loader is the operating-system component, sometimes aided by a user-space
dynamic loader, that prepares an executable for execution. On the specified
first target, the relevant family is x86-64 Linux with ELF and the System V
AMD64 ABI; other hosts use different executable formats and conventions.

A high-level loader sequence is:

1. The launcher asks the OS to execute a path.
2. The OS validates the executable format and access permissions.
3. The loader maps executable code, read-only data, writable data, and other
   segments into the new process's virtual address space.
4. It establishes page protections such as read-only, read-write, and
   non-executable regions. It may apply address randomization and relocations.
5. If the executable names dynamic libraries, the loader locates and maps
   those libraries and resolves the remaining load-time dependencies according
   to the platform rules.
6. It creates the initial thread state and initial stack containing arguments,
   environment information, and auxiliary startup data.
7. It transfers control to the executable's entry point. That entry point is
   commonly a low-level runtime entry such as `_start`, not the source-level
   `main` function.

The loader's job is not to parse Arc source code or type-check the program. The
compiler and linker have already produced a binary artifact with layout and
symbol metadata. The loader interprets that artifact and makes its machine-code
segments available to the new process.

The entry-point distinction matters. A typical native program follows this
shape:

```text
OS loader
    |
    v
low-level entry point (_start or platform equivalent)
    |
    v
runtime startup: stack/arguments, thread state, library initialization
    |
    v
language or C runtime startup
    |
    v
source-level main
    |
    v
normal return / runtime shutdown / process exit
```

The exact startup symbols and initialization order depend on the ABI and
runtime. The general lesson is stable: the loader establishes the process and
enters startup code; a runtime library typically prepares the language-level
entry point.

## 6. Linkers: combining object files and resolving symbols

A linker consumes relocatable object files and libraries and produces an
executable or another linkable library. An object file such as `hello.o` may
contain machine-code sections, data sections, symbol definitions, unresolved
symbol references, relocation records, and metadata. A function in one object
file can call a function defined in another object file because the linker
connects those references.

The linker's central responsibilities include:

- combining compatible input sections into output sections and segments;
- resolving a reference such as `puts` or `main` to a symbol definition or
  recording that the symbol will be supplied by a dynamic library;
- assigning final or provisional addresses to code and data;
- applying relocations, which adjust encoded addresses or offsets when layout
  is known;
- selecting needed members from static libraries; and
- writing executable metadata, including the entry point and dynamic-library
  dependencies where applicable.

For a simplified Linux/ELF workflow, the commands might look like this:

```text
cc -c hello.c -o hello.o
cc hello.o -o hello
ld --version
```

The first command creates the relocatable `hello.o`. The second invokes a
compiler driver that normally arranges startup objects, `libc`, and the linker
so that the final executable has the expected runtime contract. `ld` is the
linker itself or the linker family used by the toolchain. These commands are
illustrative Linux/ELF examples for understanding the boundary; they do not
claim that the current Windows host has the Arc native toolchain installed.

### Symbols and relocation

Suppose `hello.o` contains a call to a function whose address is not known when
the compiler emits the object file. The compiler can emit a symbol reference
and a relocation record. The linker chooses where the target will live and
updates the call or creates the metadata needed for later resolution. A
relocation is therefore an instruction/data fix-up, not a second compilation of
the source program.

Some dynamic-linking arrangements defer part of symbol resolution or address
fix-up until load time or first use. That is why link-time and load-time work
must be distinguished: the linker creates the contract and metadata, while the
loader makes the linked image runnable in a particular process address space.

## 7. Runtime libraries: support between `main` and the OS

Runtime libraries are libraries that support the execution model expected by a
compiled program. They sit between application code and the operating-system
interfaces, although a language may also provide runtime support inside the
executable or compiler-generated calls.

Runtime support can include:

- process startup and shutdown glue before and after `main`;
- argument and environment setup;
- allocation and deallocation, or coordination with a garbage collector;
- exception, panic, unwinding, or failure handling;
- thread creation, synchronization, and thread-local storage;
- numeric helpers, checked arithmetic, division helpers, or compiler intrinsics;
- string, Unicode, formatting, and I/O support;
- buffering and conversion between language values and OS handles; and
- registration of destructors, finalizers, or other orderly shutdown work.

The standard library is the source-facing collection of useful APIs, such as
file, path, collection, text, and networking operations. A runtime library is
the lower-level support that makes the language's execution contract work. The
two can overlap: a standard-library file API may call runtime code, which calls
a platform library wrapper, which crosses the system-call boundary. A language
runtime may also implement a feature without exposing it as a general
standard-library API.

`libc` is a familiar example of a platform runtime/standard-library boundary:
it offers source-facing functions, startup objects, data conversion, and
wrappers around many OS services. A managed language may additionally have a
garbage collector and scheduler. A systems language may have a smaller runtime
and place more responsibility on generated code. Neither design makes the
runtime library the kernel.

A runtime library can be linked into the executable or supplied as a dynamic
library, depending on the toolchain and deployment model. The loader makes
required dynamic libraries available before or during startup; the runtime then
performs its language-specific initialization. This is the relationship among
the three stages:

```text
linker: records what code and library symbols the program needs
    |
    v
loader: maps the executable and dynamic libraries into this process
    |
    v
runtime library: initializes execution support and services application calls
    |
    v
system call: requests a protected OS operation when needed
    |
    v
kernel: validates and performs/schedules the operation
```

## 8. Relationships and distinctions

The same high-level operation can cross several boundaries. For example, an
Arc program that writes a string may call a standard-library function. The
standard library may invoke runtime formatting and buffering code. The runtime
may call a platform wrapper. The wrapper may issue a `write` system call. The
kernel validates the file descriptor and user buffer, routes the data to a
terminal/file/pipe driver, and returns a count or error. The compiler, linker,
and loader made that call path possible at different earlier stages; they do
not all run again for each write.

| Component | Main time of action | Input/output or boundary | Core responsibility |
|---|---|---|---|
| Compiler | build time | source code -> object code | translate and validate source-level intent |
| Linker | build time | object files/libraries -> executable or library | resolve symbols, arrange layout, and create relocation/dependency metadata |
| Loader | launch time | executable -> mapped process image | map segments/libraries, establish protections and startup state, enter the entry point |
| Runtime library | startup and execution | language operations -> support code | provide startup, memory, I/O, failure, threading, and language execution support |
| System-call interface | execution boundary | user-mode request -> kernel-mode service | provide a controlled request/return path |
| Kernel | execution time | validated request -> resource/device action | enforce protection and manage hardware-backed resources |

The boundaries are related but not interchangeable:

- The compiler does not replace the linker; it can emit references that still
  need to be resolved.
- The linker does not replace the loader; addresses and library mappings depend
  on the process created at launch.
- The loader does not replace the runtime; mapping code does not initialize a
  language's allocator, exception policy, or standard streams.
- The runtime does not replace the kernel; user-mode code still needs a
  protected OS interface for privileged resources.
- The kernel does not replace the compiler; it executes machine code but does
  not understand the source language's types or control-flow intent.

## 9. Practical examples

### Example 1: following a file-read request

Consider a command that runs a compiled tool and asks it to read a file:

```text
arc-tool notes.txt
```

The shell or launcher supplies the path as an argument. The executable was
previously linked from object files and its runtime dependencies are resolved
or recorded. At launch, the loader maps the executable and libraries. During
execution, the source program calls a standard-library file API. Runtime code
turns the path into the platform representation and calls an OS wrapper. The
wrapper crosses the system-call boundary, the kernel checks permissions and
filesystem state, and the filesystem/driver returns bytes. The result flows
back through the kernel, wrapper, runtime, and standard-library layers to the
program.

The loader did not read `notes.txt` merely because it loaded the executable.
The kernel participates in the later read because the file is an OS-managed
resource.

### Example 2: keeping normal output and diagnostics separate

```text
arc-tool report.txt > result.txt 2> errors.log
```

The launcher binds standard output and standard error to different destinations
before the process starts. The runtime's output functions eventually use the
corresponding handles or descriptors. A normal report can therefore be parsed
from `result.txt` while warnings and failures remain in `errors.log`. The
separation is an OS process-I/O contract, not a special property of the
compiler's source parser.

### Example 3: one source call can be many lower-level actions

A source-level `print` operation may format a value, allocate a temporary
buffer, acquire a stream lock, copy bytes into a user-space buffer, flush the
buffer, and only then invoke one or more `write` system calls. The compiler,
runtime, library, and kernel each see a different portion of that work. A
system-call trace, if available on the host, would show the kernel crossings,
not every source-level operation.

### Example 4: symbol resolution across object files

```text
hello.o  --->  reference to format_message
format.o --->  definition of format_message
libc     --->  runtime/library definitions used by both
                 |
                 v
             linker resolves symbols and emits executable metadata
```

If `format_message` is defined in `format.o`, the linker can connect the call
from `hello.o` to that definition and apply the necessary relocation. If it is
provided by a dynamic library, the linker records a dependency and the loader
participates in making the symbol available at launch or first use.

## Common mistakes and misconceptions

1. **“The operating system is just the user interface.”** A shell or desktop
   is an interface program. The OS also schedules CPUs, maps memory, enforces
   permissions, manages files and devices, and isolates processes when no user
   interface is visible.
2. **“A system call is an ordinary function call.”** An ordinary call stays in
   user mode. A system call crosses a processor-enforced privilege boundary and
   enters a kernel dispatch path with validation and OS-specific conventions.
3. **“The linker runs every time the program starts.”** The linker normally
   runs during the build. The loader performs launch-time mapping and
   load-time work; the linker is not recompiling the program on every start.
4. **“A runtime library is the kernel.”** Runtime code normally runs in user
   mode and requests protected operations through system calls. The kernel is
   the privileged OS component that validates and performs those operations.
5. **“The loader compiles source code.”** The loader consumes a binary
   executable and maps its already-produced machine code and data. Parsing and
   code generation belong to the compiler.
6. **“The kernel resolves every source-level symbol.”** The linker resolves
   build-time object-file symbols; the loader may resolve binary dynamic
   dependencies. Neither needs to understand the source language's grammar.
7. **“Every library call crosses into the kernel.”** Pure computation,
   formatting, memory copies, and buffered operations can stay in user mode.
   Only the portions needing kernel-managed resources require a system call or
   another OS boundary.
8. **“If a program has a `main`, the loader jumps directly to it.”** Startup
   code and runtime initialization commonly run between the loader's entry
   point and the source-level `main` function.
9. **“A successful link proves the program will start everywhere.”** The
   executable format, ABI, dynamic-library availability, permissions, and
   operating-system policy still affect launch and execution.

## Knowledge-check questions and answers

1. **Question:** What is the main role of the operating system?

   **Answer:** The operating system coordinates hardware-backed resources and
   provides protected abstractions—such as processes, virtual memory, files,
   devices, and communication—through which programs run safely.

2. **Question:** What is the kernel's relationship to user-mode code?

   **Answer:** The kernel is the privileged operating-system core. User-mode
   code requests protected services through defined boundaries, and the kernel
   validates the request and manages the resource.

3. **Question:** What is a system call?

   **Answer:** A system call is a controlled user-to-kernel request for an
   operating-system service, such as reading a file or writing a stream, with a
   platform-defined entry and return convention.

4. **Question:** What is the difference between an ordinary function call and
   a system call?

   **Answer:** An ordinary function call transfers control within the current
   privilege level, while a system call crosses from user mode into a
   kernel-managed privileged path and back.

5. **Question:** What does a linker combine?

   **Answer:** A linker combines relocatable object files and libraries,
   resolves or records binary symbol references, applies or prepares
   relocations, and emits an executable or another linkable library.

6. **Question:** What does a loader prepare?

   **Answer:** A loader prepares a process by validating and mapping the
   executable and required libraries, establishing memory protections and
   startup state, and transferring control to the binary entry point.

7. **Question:** Why is the entry point usually not the source-level `main`?

   **Answer:** The loader first enters low-level startup code, and runtime
   libraries may initialize arguments, streams, thread state, allocators, and
   other language support before calling `main`.

8. **Question:** What are runtime libraries responsible for?

   **Answer:** Runtime libraries provide execution support such as startup and
   shutdown, allocation, I/O buffering, failure handling, threading, compiler
   helpers, and language-specific services between application code and the OS.

9. **Question:** Why might a library call not produce a system call?

   **Answer:** A library call can complete in user mode when it performs local
   computation or uses an existing buffer; it crosses into the kernel only when
   it needs a protected OS-managed resource or service.

10. **Question:** At which stages do the compiler, linker, loader, and kernel
    primarily act?

    **Answer:** The compiler and linker primarily act at build time, the loader
    acts at process launch, and the kernel manages protected operations during
    process execution.

## Evidence coverage matrix

| Exact Task 6 topic | Where this record teaches it | Relationship or practical evidence | Public verification |
|---|---|---|---|
| Operating system | “The role of an operating system”; service table | resource management, isolation, process/file/device examples | `tests/test_learning_task_6.py::test_task_006_record_covers_exact_definition_and_all_required_topics` |
| Kernel | “The kernel and protection boundary” | user mode/kernel mode diagram, permissions, scheduler, VM, VFS, drivers | same topic/relationship test |
| System calls | “System calls: the controlled request to the kernel” | `openat`, `read(0, ...)`, `write(1, ...)`, system-call boundary diagram | same topic/relationship test and example assertions |
| Loaders | “Loaders: turning an executable file into a process” | executable mapping, dynamic libraries, entry point, startup sequence | same topic/relationship test and loader example assertions |
| Linkers | “Linkers: combining object files and resolving symbols” | `hello.o`, `ld`, symbol resolution, relocation, object-file diagram | same topic/relationship test and linker example assertions |
| Runtime libraries | “Runtime libraries: support between `main` and the OS” | `libc`, startup/shutdown, allocation, I/O, language support | same topic/relationship test and answered-check assertions |
| Relationships among all six roles | “Program-to-process path” and “Relationships and distinctions” | compiler -> object -> linker -> executable -> loader -> runtime -> syscall -> kernel | `test_task_006_record_has_diagrams_examples_and_misconceptions` |
| Misconceptions and self-check | “Common mistakes and misconceptions” and “Knowledge-check questions and answers” | answered distinctions for build time, launch time, and execution time | `test_task_006_record_has_answered_checks_and_coverage_evidence` |

## Verification record

The required test-first sequence began with the public verification test before
this record existed. The intentional red result was:

```text
python -m unittest tests.test_learning_task_6 -v
Ran 3 tests ...
FAILED (errors=3)
FileNotFoundError: ... docs\learning\task-006-operating-system-and-runtime-foundations.md
```

After adding this record, the same focused test is the green check for the
public artifact. The full test count and audit-generator result are recorded in
the repository tracker and project memory after the complete verification gate.

The evidence is deliberately limited to Task 6. It does not inspect a native
executable or claim static/dynamic-linking completion for Task 7, and it does
not change compiler source, the Python Stage 0 boundary, the separate reference
evaluator, the Task 812 out-of-sequence classification, or self-hosting status.
