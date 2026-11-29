# ADR 0009: Bootstrap selection, supported host, and native backend boundary

- Status: accepted for the current bootstrap milestone; native emission remains incomplete
- Date: 2026-11-29
- Authority: `Arc.md`, Part XL, Tasks 775–780

## Selected bootstrap

The temporary bootstrap uses Python 3.13.17 and the Python standard library,
including `unittest`. The first supported development host for this milestone
is the available Windows host. This is a bootstrap-host statement, not the
first native target statement.

The first intended native target remains x86-64 Linux with the System V AMD64
ABI and ELF object/executable conventions, as recorded in the earlier target
decision. The current Windows host does not provide the required Linux/ELF
assembler-linker path, so no native executable is claimed here.

## Native backend decision

Arc owns the language semantics, front end, type system, typed HIR/MIR, IR
verification, lowering contracts, runtime ABI, and target contract. The first
native backend may use a documented low-level assembler/linker or LLVM-like
infrastructure as an implementation backend, but it must not delegate Arc
semantics to a foreign high-level compiler or translate Arc source into a
foreign high-level language. The backend boundary is therefore:

`Arc source -> Arc-owned checked AST -> Arc-owned typed HIR/MIR -> Arc-owned verified lowering -> declared low-level backend -> native object/executable`

At this milestone only the front end, reference evaluator, and compiler-owned
IR are implemented. The low-level backend, object emission, linker
integration, and executable tests remain later roadmap work.

## Exit criteria

The bootstrap exception cannot end until the Arc-written compiler replaces the
registered Python components, the first native target is reproducibly emitted,
and the bootstrap/self-hosted generations pass the shared conformance and
verification suites.
