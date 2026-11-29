<!-- SPDX-License-Identifier: Apache-2.0 -->

# Global Task 27 — architecture decision records

## Authoritative requirement

> 27. Create architecture decision records for bootstrap, initial target,
> compiler architecture, language edition, license, and package trust model.

This is the exact Global Task 27 definition from `Arc.md` Part XXXI. The
records decide boundaries and future contracts; they do not by themselves
claim that the compiler, native backend, package manager, or self-hosted
compiler already exists.

## Decision-record map

| Required scope | Decision record | Current decision | Implementation boundary |
|---|---|---|---|
| Bootstrap | `decisions/0001-bootstrap-strategy.md` and `decisions/0007-self-hosting-policy.md` | Python 3.13.17 is temporary Stage 0 only; Arc must replace it | The current bootstrap compiler is not permanent and does not translate Arc into another high-level language. |
| Initial target | `decisions/0002-first-target.md` | x86-64 Linux, ELF, System V AMD64 is the first intended native target | The current Windows host has no verified Linux/ELF assembler-linker path; native output is not claimed. |
| Compiler architecture | `decisions/0011-compiler-architecture.md` | Arc-owned source/AST/semantic/type/HIR/MIR/IR contracts feed a separated backend boundary | The current implementation reaches a tested Stage 0 front end/evaluator/IR subset; typed HIR, native emission, and self-hosting remain future work. |
| Language edition | `decisions/0012-language-edition.md` and `decisions/0003-arc-0.1-language-subset.md` | Arc 1.6 is the authoritative syntax/type-system edition; Arc 0.1 is the bounded first implementation subset | Historical syntax is not silently accepted, and current subset support is not full Arc 1.6 conformance. |
| License | `decisions/0005-license-status.md` | Apache License, Version 2.0 for Arc-owned content | Third-party tools, packages, and dependencies retain their upstream licenses and notices. |
| Package trust model | `decisions/0013-package-trust-model.md` | Signed metadata, content digests, lockfiles, explicit trust tiers, and capability-gated builds | No public registry/package manager or cryptographic implementation is claimed by this task. |

## Cross-cutting constraints

- Python remains only the temporary Stage 0 bootstrap; it is not Arc's
  permanent compiler, an Arc application runtime, or a translation target.
- The reference evaluator remains a separate semantic oracle and is never
  described as native compilation.
- Compiler-owned IR/CFG evidence is target-independent and does not imply
  native code generation.
- The authoritative syntax and type-system rules remain in `Arc.md`; these
  ADRs record decisions and boundaries without superseding that specification.
- Every later implementation status still requires actual source and passing
  tests. A design decision is not implementation evidence.

## Evidence and verification

The focused public verification is
`tests/test_task_27_architecture_decisions.py`. It checks the exact roadmap
definition, all six required decision scopes, the new compiler/language/package
records, the preserved bootstrap/target/license records, and the explicit
temporary-Python, separate-evaluator, native, and self-hosting boundaries.

Status after verification: `verified`. The focused Task 27 suite passed 4
tests; the roadmap-audit suite passed 4 tests; the complete repository suite
passed 146 tests; the audit generator emitted 770 records; the documentation
link checker passed for 93 Markdown files and 51 local links with zero errors;
the deterministic Stage 0 manifest check passed; the toolchain validator
reported `lock_valid=true` with native status `blocked`; and `git diff --check`
passed. These checks verify the decision artifacts and their boundaries, not
typed HIR, native compilation, a public package registry, full Arc 1.6
conformance, or self-hosting.
