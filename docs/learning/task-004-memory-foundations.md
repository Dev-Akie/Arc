# Global Task 4 — Memory foundations

## Exact roadmap requirement

The authoritative global roadmap in `Arc.md` defines Task 4 as:

> Learn stack memory, heap memory, virtual memory, address spaces, pages, alignment, and memory protection.

This record is the Task 4 learning deliverable. It is intentionally a learning
artifact, not a claim that Arc's compiler has native memory management,
allocation, or executable generation. The existing Python Stage 0 compiler and
the separate reference evaluator are unchanged.

## 1. Stack memory

Stack memory is a region of an execution thread's address space used for
short-lived, nested call state. It follows a last-in, first-out (LIFO) pattern:
the most recently entered call normally finishes before the caller resumes.

A call can create a stack frame, sometimes called an activation record. A frame
can contain:

- the return address or equivalent return-control state;
- incoming arguments that are not kept in registers;
- local variables whose addresses are needed;
- saved registers and temporary spill slots;
- bookkeeping required by the calling convention and debugger.

The exact frame layout is controlled by the target ABI and compiler. A compiler
may keep a local entirely in a register, eliminate it, or place it in a frame;
the source-level fact that a variable is local does not guarantee a particular
physical stack slot.

Entering a function usually reserves frame space, and returning makes that
space available for reuse. Stack storage is therefore normally reclaimed
implicitly when its owning call returns. A recursive function creates a new
frame for each active invocation. Deep recursion, very large local arrays, or
unbounded nested calls can exhaust the thread's stack and trigger a stack
overflow or access violation. Operating systems commonly place a guard page
near a stack boundary so that an overrun faults instead of silently corrupting
an unrelated mapping.

The stack is not defined by a universal growth direction. Many ABIs and
diagrams show it growing toward lower addresses, while a conceptual model or a
different target can use another arrangement. “The stack always grows down” is
an implementation-specific assumption, not a memory law.

## 2. Heap memory

Heap memory is storage obtained dynamically while a process is running. An
allocator manages free and occupied regions, returns suitably sized blocks, and
later reclaims blocks when the program releases them or when a garbage
collector determines that they are unreachable.

Heap allocation has a lifetime that is independent of one particular function
return. A function can allocate an object and return a pointer to it; the object
can remain alive for a caller or another owner. The longer lifetime is useful
for arrays, trees, buffers, closures, and other data structures whose size or
duration is not known at compile time.

Allocation has costs and hazards:

- allocator metadata and alignment can add overhead;
- repeated allocation and release can fragment available space;
- a leak keeps storage reachable from the allocator even when the program no
  longer needs it;
- a use-after-free accesses storage after its ownership ended;
- a double free releases the same allocation more than once;
- a dangling pointer keeps an invalid address after the allocation is gone.

The heap is not necessarily physically one contiguous region. An allocator can
obtain multiple mappings, arenas, or pages from the operating system. “Heap”
describes a dynamic-allocation role and policy, not one guaranteed physical
shape.

## 3. Virtual memory

Virtual memory gives a process a private-looking address space whose addresses
are translated to physical memory or another backing store. A CPU-generated
virtual address is divided conceptually into a virtual page number and an
offset within that page. The memory-management unit (MMU) and page tables use
the page number to find a physical frame; the offset is preserved.

For example, with a 4 KiB page size, the low 12 address bits are the page
offset because 4 KiB is `2^12`. The remaining higher bits select a virtual
page. A page-table entry can identify a physical frame and permissions, or mark
the page absent, read-only, copy-on-write, executable, or otherwise restricted.

A translation-lookaside buffer (TLB) caches recent page-table translations so
that every load and store does not need to walk the full page-table hierarchy.
When a needed translation is missing or disallowed, the CPU raises a page
fault. The operating system may create a lazy mapping, load data from a file or
swap, perform copy-on-write, or report an access violation. A page fault is
therefore not always a bug, although a protection fault or an invalid access is
usually a program error.

Virtual memory provides isolation and flexibility:

- two processes can use the same virtual address while referring to different
  physical frames;
- a shared library or shared memory segment can map selected physical pages
  into multiple processes;
- a process can reserve address ranges before all backing memory is committed;
- copy-on-write can let parent and child initially share pages safely;
- address-space layout randomization (ASLR) can vary mappings to make attacks
  less predictable.

Virtual memory is not the same thing as “using the disk as extra RAM.” Paging
can use disk or another backing store, but virtual memory also provides
translation, isolation, permissions, sparse mappings, sharing, and lazy
commitment even when all active pages fit in RAM.

## 4. Address spaces

An address space is the set of addresses and mapping rules visible to a
program. The important distinction is between a virtual address, which a
program or CPU instruction uses, and a physical address, which identifies a
location in physical memory hardware.

Normally each process has its own user address space. The same numerical
virtual address in two processes need not identify the same physical bytes.
This separation is why one ordinary process cannot directly read another
process's private data. The operating system and hardware also distinguish
user-accessible mappings from privileged kernel mappings. Some operating
systems keep kernel mappings out of a process's user-visible range; others map
them with supervisor-only permissions. The exact split is platform-specific.

Mappings can also be deliberately shared. Shared libraries, shared memory,
memory-mapped files, and a process's own shared pages allow multiple address
spaces to refer to the same underlying physical frames with controlled
permissions.

A conceptual process virtual address space is often drawn like this. The
arrows show a common teaching layout, not an ABI promise:

```text
                 higher virtual addresses
    +---------------------------------------------+
    | stack: call frames and locals                |
    |            grows toward lower addresses  <-  |
    +---------------------------------------------+
    | shared libraries / memory mappings            |
    +---------------------------------------------+
    |                 unused address gap            |
    +---------------------------------------------+
    | heap: dynamic allocations                     |
    |            commonly grows upward          ->  |
    +---------------------------------------------+
    | data / BSS: writable globals                   |
    +---------------------------------------------+
    | read-only data                                |
    +---------------------------------------------+
    | code / text: executable instructions          |
    +---------------------------------------------+
                 lower virtual addresses
```

Real layouts vary with the operating system, ABI, loader, ASLR, thread count,
large mappings, and allocator. The diagram is useful for relationships, not
for predicting an exact address.

## 5. Memory pages

A memory page is a fixed-size unit of virtual-memory management. The operating
system maps virtual pages to physical frames of the same size. Common systems
use 4 KiB pages, but page sizes are architecture- and configuration-dependent;
large or huge pages can reduce translation overhead for suitable workloads.

Pages make several operations manageable:

- page tables record mapping and protection at page granularity;
- a page fault identifies a missing or forbidden page access;
- demand paging can load only the pages that are actually touched;
- copy-on-write can initially share pages and copy only on a write;
- guard pages can remain inaccessible next to stacks or buffers;
- memory-mapped files can associate file ranges with page-sized mappings.

The offset within a page is not translated independently. For a 4 KiB page,
virtual address `0x12345` has virtual page number `0x12` and offset `0x345`
when expressed using a simple 16-bit teaching address model; the exact number
of page-number bits depends on the address width. The page table translates the
page number to a physical frame number and preserves `0x345` as the offset.

## 6. Memory alignment

Alignment means placing a value at an address that is a multiple of the value's
required alignment. If a four-byte value is four-byte aligned, its starting
address is divisible by four. Alignment requirements can come from the data
type, ABI, instruction set, atomicity rules, or vector instructions.

For example:

- `0x1004` is aligned for a four-byte value because `0x1004 mod 4 = 0`;
- `0x1002` is not aligned for that same four-byte requirement because
  `0x1002 mod 4 = 2`.

An architecture may support an unaligned access by performing extra work, may
make it slower, or may trap. Portable code should follow the declared
alignment rather than assuming that every target handles misalignment the same
way.

Alignment also explains padding in aggregates. Consider a conceptual layout
with a one-byte field followed by a four-byte field:

```text
offset 0: byte flag
offset 1: padding bytes 1..3
offset 4: four-byte count
```

The padding preserves the four-byte field's alignment. A compiler may add tail
padding as well so that every element of an array of the aggregate starts at a
valid alignment boundary. Reordering fields can change padding and size, but
that is an ABI/layout decision and must not violate the language's layout
contract.

Alignment is not the same as page alignment. A value can be four-byte aligned
without starting at a page boundary; a page-aligned address is aligned for any
power-of-two requirement no larger than the page size, subject to the platform
model.

## 7. Memory protection

Memory protection restricts which operations are permitted for a mapping. The
common page permissions are read (`R`), write (`W`), and execute (`X`). A code
page is commonly read/executable but not writable; data is commonly readable
and writable but not executable. The exact policy depends on the platform and
loader.

Other protection dimensions include user versus supervisor access, present or
absent mappings, copy-on-write state, and guard pages. A non-executable (`NX`)
stack or heap page prevents ordinary instruction fetches from that mapping.
Write-XOR-execute (W^X) policies try not to make a page writable and
executable at the same time, reducing a common class of code-injection risks.

An attempted operation that violates a page's protection normally raises a
fault. For example, writing to read-only code or executing from a non-executable
data page should not silently succeed. Memory protection is a defense boundary,
not a substitute for correct ownership: a read-write page can still contain a
leak, stale pointer, or data race.

## Relationships and comparisons

### Stack versus heap

| Property | Stack memory | Heap memory |
|---|---|---|
| Typical lifetime | Enclosing call/frame | Explicit owner, allocator, or collector lifetime |
| Allocation pattern | Nested LIFO | Arbitrary allocation and release order |
| Common use | Call state and short-lived locals | Dynamic arrays, objects, trees, buffers |
| Management cost | Usually frame-pointer/stack-pointer movement | Allocator or garbage-collector work and metadata |
| Main risks | Stack overflow, excessive frame size | Leaks, fragmentation, use-after-free, double free |
| Physical guarantee | Neither stack nor heap is guaranteed contiguous in physical RAM | Neither stack nor heap is guaranteed contiguous in physical RAM |

Stack and heap are roles in a process address space. Virtual memory pages can
back either role, and protection can apply to both. “Stack” does not mean
physical RAM and “heap” does not mean disk.

### From a pointer to physical memory

The following relationship connects the concepts:

```text
program load/store
      |
      v
virtual address = virtual page number + page offset
      |
      v   TLB hit, or page-table walk by the MMU
page-table entry: physical frame + R/W/X and other flags
      |
      v
physical address = physical frame number + same page offset
      |
      v
RAM or a fault handled by the operating system
```

Stack frames, heap blocks, code, globals, and mapped files occupy virtual
pages. Page tables and protection flags determine whether each access is
translated and permitted. Alignment is checked within that address model and
can affect whether a value spans one or more pages.

## Practical examples

### Example 1: recursive calls use multiple frames

Suppose `factorial(3)` calls `factorial(2)`, which calls `factorial(1)`. While
the deepest call is active, three logical call frames coexist. Each frame has
its own argument value and return continuation. Returning from `factorial(1)`
reclaims only that frame; the caller's frame remains until its own return.

### Example 2: a dynamic array uses heap storage

An initially empty dynamic array may allocate capacity for four elements. When
the fifth element arrives, the allocator can provide a larger block, copy the
elements, and release the old block. The array's logical lifetime is not tied
to the function that performed an insertion. A stale pointer to the old block
would be a use-after-free if the old storage has been released.

### Example 3: a virtual page maps to a physical frame

Assume a 4 KiB page and a virtual address `0x12345`. The page offset is
`0x345`. A page-table entry might map virtual page `0x12` to physical frame
`0x8A`, producing a physical address consisting of frame `0x8A` plus offset
`0x345`. If the entry is absent, the access causes a page fault instead of
reading an arbitrary physical location.

### Example 4: alignment adds padding

For a record with a one-byte `flag` followed by a four-byte `count`, placing
`count` at offset 1 would violate its four-byte alignment. A compiler can put
three padding bytes after `flag`, placing `count` at offset 4. The record is
larger, but accesses follow the target's alignment and ABI rules.

### Example 5: protection rejects an invalid operation

If the loader maps program text as read-execute and a bug attempts to write
into that page, the hardware permission check raises a protection fault. If a
heap page is mapped read-write and non-executable, reading and writing may be
allowed while instruction fetch is rejected. The exact diagnostic is supplied
by the operating system, but the underlying rule is the page's protection
metadata.

## Common mistakes and misconceptions

1. **“The stack always grows downward.”** Many common targets draw it that way,
   but growth direction is an ABI and implementation detail.
2. **“The heap is physically one contiguous region.”** A heap can use many
   virtual mappings and physical frames; it is a dynamic-allocation role.
3. **“Virtual memory is just swap.”** Paging to disk is one possible backing
   mechanism; translation, isolation, sharing, permissions, and lazy mapping
   are also central parts of virtual memory.
4. **“A pointer value is a physical address.”** In an ordinary process it is
   normally a virtual address interpreted through page tables.
5. **“A page is always 4 KiB.”** 4 KiB is common, not universal; large pages
   and target-specific page sizes exist.
6. **“Alignment means page alignment.”** A four-byte object generally needs an
   address divisible by four, not an entire page boundary.
7. **“Read-only means inaccessible.”** A read-only page can be read; it simply
   rejects writes, and it may also have separate execute permission.
8. **“Memory protection prevents all memory bugs.”** Protection catches some
   invalid accesses; leaks, stale logical references, races, and incorrect
   bounds can remain within a permitted page.

## Knowledge-check questions and answers

1. **Question:** What happens to a normal stack frame when its function returns?

   **Answer:** Stack storage is normally reclaimed or made available for reuse
   by moving the stack state back; the frame's lifetime is tied to that call.

2. **Question:** Why can a heap object outlive the function that allocated it?

   **Answer:** Heap lifetime is controlled by an owner, allocator release, or
   garbage collector rather than by the allocating function's return.

3. **Question:** What does the MMU translate?

   **Answer:** It translates a virtual page number to a physical frame number
   while preserving the page offset, subject to page-table permissions.

4. **Question:** Why can two processes use the same virtual address safely?

   **Answer:** Their address spaces can map that numerical virtual address to
   different physical frames and permissions.

5. **Question:** What is a page fault?

   **Answer:** It is a hardware-raised event for a missing, not-yet-resident,
   or disallowed page access; the operating system may handle it or report an
   error.

6. **Question:** Is `0x1004` aligned for a four-byte value?

   **Answer:** Alignment means the address is a multiple of the required
   alignment. `0x1004 mod 4 = 0`, so it is four-byte aligned; `0x1002` is not.

7. **Question:** Why might a compiler insert padding between fields?

   **Answer:** Padding preserves the next field's alignment and can ensure that
   every element of an array has a valid starting alignment.

8. **Question:** What does a non-executable page protect against?

   **Answer:** Its protection flags reject instruction fetches from that page;
   this helps prevent treating writable data as executable code.

9. **Question:** Can a read-write page still contain a memory bug?

   **Answer:** Yes. Permitted access does not prevent leaks, stale pointers,
   out-of-bounds access within the mapping, or data races.

## Evidence coverage matrix

| Required Task 4 topic | Record evidence | Verification evidence |
|---|---|---|
| Stack memory | Section 1; frames, LIFO lifetime, recursion, overflow, guard pages | `test_task_004_record_covers_the_exact_definition_and_all_topics`; `test_task_004_record_has_diagram_examples_and_misconceptions` |
| Heap memory | Section 2; dynamic lifetime, allocator, fragmentation, leaks, use-after-free | Same topic and misconception tests |
| Virtual memory | Section 3; virtual addresses, MMU, TLB, page tables, faults, copy-on-write | Topic/relationship assertions and knowledge-check assertions |
| Address spaces | Section 4; process isolation, user/kernel distinction, shared mappings, layout diagram | Diagram and relationship assertions |
| Memory pages | Section 5; page/frame units, offsets, demand paging, guard pages | Topic/relationship assertions and worked-address example |
| Memory alignment | Section 6; modular examples, padding, aggregate layout, page distinction | `0x1004`/`0x1002` and padding assertions |
| Memory protection | Section 7; R/W/X, NX, W^X, user/supervisor, faults | Protection example and knowledge-check assertions |

The independent verification test checks the exact Task 4 wording, all seven
required topics, cross-concept relationships, both diagrams, practical
examples, misconception corrections, answered knowledge checks, and this
coverage matrix. Task 4 is verified only when that test passes.
