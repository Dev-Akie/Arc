# Global Task 2 — CPU and memory foundations

Status: `verified`

Exact authoritative definition from [`Arc.md`](../../Arc.md:7922):

> Learn how CPU registers, arithmetic logic units, instruction sets, memory
> buses, caches, and RAM work at a high level.

Evidence record date: 2026-11-29

## High-level model

### CPU registers

Registers are small, very fast storage locations directly visible to the CPU
instruction set. General-purpose registers hold operands and intermediate
values. Special-purpose registers commonly include a program counter or
instruction pointer, a stack pointer, and status/flags registers. The exact
register names and count are architecture-specific.

Registers are not the same thing as RAM: they are part of the processor's
architectural execution state, have very low access latency, and are addressed
by instruction operands rather than ordinary memory addresses.

### Arithmetic logic unit

The arithmetic logic unit, or ALU, performs integer arithmetic and logical
operations such as addition, subtraction, comparisons, bitwise AND/OR/XOR,
and shifts. An operation consumes input values, produces a result, and may
update flags such as zero, negative, carry, or overflow. Floating-point
operations may use a separate floating-point or vector execution unit; “ALU”
is the high-level integer/logical concept here.

### Instruction set

An instruction set architecture, or ISA, is the contract between software and
the processor. It specifies instruction encodings, registers, operand forms,
memory access rules, control-flow instructions, and observable flags or traps.
Assembly is a human-readable representation of those ISA instructions;
machine code is their encoded bit pattern.

### Memory buses and interconnects

A memory bus is the conceptual communication path carrying an address, data,
and control information between the CPU and memory system. An address selects
where data is read or written; data carries the value; control signals
describe operations such as read, write, or completion. Modern systems use
multiple layered interconnects and controllers rather than one literal shared
bus, but the address/data/control model remains useful.

### Caches

Caches are smaller, faster storage layers between CPU execution and RAM. They
move data in cache lines and exploit:

- **Temporal locality:** recently used data is likely to be reused.
- **Spatial locality:** nearby addresses are likely to be used soon.

L1 caches are typically smaller and faster than L2, and L2 is typically
smaller/faster than a shared L3. A cache hit avoids a slower lower-level
access; a cache miss fetches a line from a lower level. Caches improve average
latency but do not change the program's architectural memory values.

### RAM

Random-access memory is the volatile working storage used by running programs.
It holds instructions and data that are not currently kept in registers or
caches. RAM is much larger than registers and caches but slower to access.
When a process uses an address, the virtual-memory system maps that virtual
address through pages to physical memory or other backing storage; the
details of virtual memory are a later roadmap task, but the distinction is
important.

## Worked execution example

Consider the conceptual sequence:

```text
load   R1, [address A]
add    R1, R2
store  [address B], R1
```

1. The CPU decodes the `load` instruction using the ISA.
2. The address-generation hardware forms the address for `A`.
3. The cache hierarchy is checked. On a hit, the value reaches `R1` quickly;
   on a miss, a cache line is requested from a lower level and eventually RAM.
4. The ALU adds the values in `R1` and `R2`, producing a result and possibly
   updating flags.
5. The `store` writes the result through the cache/memory system to location
   `B`.

This example distinguishes the roles: registers hold operands, the ALU
computes, the ISA defines the instructions, and caches/RAM provide storage.

## Worked cache-locality example

For an array stored contiguously in memory, iterating from element zero upward
usually has good spatial locality: fetching one cache line brings nearby
elements into the cache. Accessing one element per very large stride may use
only a small part of each fetched line and cause more misses. The algorithm's
values are the same, but average performance differs because the memory access
pattern interacts with the cache hierarchy.

## Verification questions and answers

1. **Where does an integer addition occur conceptually?** In an ALU or
   equivalent integer execution unit, using register or memory-supplied
   operands according to the ISA.
2. **Is a cache a second kind of RAM visible to the language?** No. It is a
   hardware performance layer that preserves the architectural memory model.
3. **What determines the meaning of a machine instruction?** The target ISA,
   including its opcode encoding, operand rules, register set, and memory
   behavior.
4. **Why are registers faster than RAM?** They are small processor-local
   storage resources with shorter access paths and tighter coupling to the
   execution units.
5. **What is the difference between a cache hit and miss?** A hit finds the
   requested line at the checked cache level; a miss requires fetching it from
   a lower cache, RAM, or another backing source.
6. **What does locality mean?** Programs tend to reuse recently accessed data
   and nearby addresses, enabling caches to reduce average latency.

## Arc/compiler relevance

This foundation explains why later Arc native code generation must choose an
ISA and ABI, why IR lowering separates values from storage locations, and why
target-aware optimization cannot be described as merely “running the
evaluator.” It does not claim that Arc has a native backend yet.

