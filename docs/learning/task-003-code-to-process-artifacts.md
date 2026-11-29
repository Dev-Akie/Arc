# Global Task 3 — From source code to a running process

Status: `verified`

Exact authoritative definition from [`Arc.md`](../../Arc.md:7923):

> Learn the difference between source code, assembly, machine code, object
> files, executable files, libraries, and processes.

Evidence record date: 2026-11-29

## Artifact definitions

| Artifact | Meaning | Typical producer/consumer |
|---|---|---|
| Source code | Human-authored text in a programming language such as Arc. | Compiler front end reads it. |
| Assembly | Human-readable text spelling instructions and directives for a target ISA. | Compiler backend emits it; assembler reads it. |
| Machine code | Encoded instruction bytes and data understood by a target processor. | Assembler or object writer emits it; CPU executes it after loading. |
| Object file | A relocatable binary containing machine-code sections, data, symbols, relocation records, and metadata for one compilation unit. | Compiler/assembler emits it; linker consumes it. |
| Executable file | A linked binary with a loadable layout, entry information, and resolved or dynamically described references. | Linker emits it; operating-system loader maps it. |
| Library | Reusable code/data packaged for linking or runtime loading. A static library is copied into a final link; a dynamic/shared library is loaded or linked through a runtime mechanism. | Linker and loader use it. |
| Process | A running instance with an address space, execution state, resources, and at least one thread. | Operating system creates and manages it. |

These categories are related but not interchangeable. Source code is not
machine code. An object file is not necessarily runnable by itself because it
may contain unresolved symbols or relocations. A library is reusable code,
not automatically a process. An executable file is a stored artifact; a
process is the running operating-system state created from it.

## Conceptual pipeline

```text
Arc source
   │ compiler front end and semantic checks
   ▼
compiler-owned IR / target lowering
   │ optional assembly emission or direct object writing
   ▼
assembly ── assembler ──► relocatable object file
                              │
                              ├── static libraries may be selected here
                              └── linker resolves symbols and relocations
                                         │
                                         ▼
                                  executable file
                                         │ operating-system loader
                                         ▼
                                       process
```

The exact pipeline may vary. A compiler can write object files directly
without producing assembly, and a modern linker may use shared libraries and
dynamic relocation. The conceptual distinction remains valid.

## Worked example

Suppose an Arc source file contains a public `int main()` declaration and a
return statement. At the source stage, it is text whose meaning is defined by
the Arc grammar and type system. A compiler could lower its validated meaning
to target instructions such as a process-entry sequence and an integer return.

An assembly representation would spell those target instructions using names
and directives. An assembler would encode them into machine-code bytes inside
an object file. The object file might still refer to a runtime or library
symbol. A linker would resolve that reference, assign final addresses, and
produce an executable file. The operating-system loader would map the
executable's code/data segments, resolve required dynamic libraries if any,
establish the initial process state, and transfer control to the entry point.

This is a conceptual native pipeline only. The current Arc repository does not
claim that its Stage 0 compiler performs native code generation.

## Static versus dynamic libraries

A static library is an archive of object files. The linker selects needed
objects and incorporates their code/data into the final executable. A dynamic
or shared library remains a separately loadable artifact; the executable
records the dependency and the loader/runtime resolves it at load or call
time. Static linking can make deployment more self-contained, while dynamic
linking can share code and update a library independently, subject to ABI and
version compatibility.

## Verification questions and answers

1. **Can an object file usually run by itself?** No. It commonly contains
   unresolved symbols or relocations and needs linking or a compatible loader.
2. **Does an executable file equal a process?** No. An executable is stored
   bytes; a process is the operating-system-managed running instance.
3. **What does an assembler do?** It converts assembly syntax and directives
   into target object-file sections and machine-code encodings.
4. **What does a linker do?** It combines object files/libraries, resolves
   symbols, applies relocations, lays out the final image, and records the
   executable's entry/load information.
5. **What is a library?** Reusable code/data packaged for static linking or
   dynamic loading; it is not automatically an executable or process.
6. **Can a compiler skip assembly text?** Yes. It may write object files
   directly, but it still has to produce target machine code and the required
   object metadata.
7. **What is the role of the loader?** It maps an executable and its required
   libraries into a process address space, performs required runtime setup,
   and transfers control to the entry point.

## Arc/compiler relevance

These distinctions prevent the common error of calling a reference evaluator
or an IR dump a native executable. They define the evidence required for the
later Arc tasks: native object generation, linking, executable packaging,
runtime startup, and clean-machine process execution.

