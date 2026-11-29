# Arc global implementation task tracker

Date: 2026-11-29

This tracker follows the latest supplied [`Arc.md`](../Arc.md). Tasks are
global and never restart. Part XXXI preserves Tasks 1–529, Parts XXXVI–XXXVIII
preserve Tasks 530–710, Part XXXIX preserves Tasks 711–770, and Part XL adds
official Tasks 771–860. The complete conservative audit of Tasks 1–770 is in
[`task-audit-1-770.md`](task-audit-1-770.md).

## Status vocabulary

`not_started` means no implementation evidence exists.
`in_progress` means source work is underway.
`implemented` means a source or project artifact exists but acceptance
evidence is incomplete.
`verified` means the required source/artifact and applicable tests/checks pass
for the stated scope.
`blocked` and `deferred` include a reason. `superseded` links to a replacement
task. A preserved roadmap sentence is never evidence of implementation.

## Tasks 1–770

Tasks 1–770 remain authoritative and retain their original numbers. They are
not marked complete by this tracker. See the audit matrix for each task range,
the evidence found, and the limitations:

- [`docs/task-audit-1-770.md`](task-audit-1-770.md)
- Git commits `604d118` and `0f5e6ec`
- source seams under `compiler/stage0/arc0`
- the 2026-11-29 test and CLI evidence recorded below and in the project note

In particular, authoritative global Task 1 is the binary/hexadecimal/bits/
bytes/signed/unsigned/two's-complement learning prerequisite. It remains
`not_started` / `unevidenced`; the historical starter-queue repository task
numbered 1 was implemented by `604d118` but is not the authoritative global
Task 1.

## Official Part XL tasks 771–860

| Task | Title | Status | Evidence and limitation |
|---:|---|---|---|
| 771 | Adopt mandatory self-hosting requirement | `verified` | `Arc.md` Part XL and `decisions/0007-self-hosting-policy.md`; the policy is explicit and no self-hosting claim is made. |
| 772 | Define temporary bootstrap exception and termination criteria | `verified` | `decisions/0007-self-hosting-policy.md`, `decisions/0010-initial-subset-target-and-stage-plan.md`, and the dependency register. |
| 773 | Create host-language dependency register and assign component ownership | `verified` | `docs/bootstrap-dependency-register.json`; `tests/test_bootstrap_register.py`; the final full suite passed 36 tests on 2026-11-29. |
| 774 | Evaluate bootstrap host-language candidates | `verified` | `decisions/0008-bootstrap-candidates.md`; criteria include safety, ergonomics, native integration, portability, debugging, maturity, and replacement cost. |
| 775 | Record selected bootstrap language/toolchain/hosts/rationale | `verified` | `decisions/0009-bootstrap-selection-and-backend.md`; Python 3.13.17 is selected only for Stage 0 on the current Windows host. |
| 776 | Decide initial native backend and dependency boundary | `verified` | `decisions/0009-bootstrap-selection-and-backend.md`; Arc owns semantics/IR/lowering, while low-level backend infrastructure may be used behind a declared boundary. Native emission is not implemented. |
| 777 | Define first useful Arc subset | `implemented` | `decisions/0010-initial-subset-target-and-stage-plan.md`, `spec/`, examples, fixtures, and tests define the tested Arc 0.1 subset; full Arc is not implemented. |
| 778 | Define first host/target/OS/ABI | `implemented` | `decisions/0002-target-and-bootstrap.md`, `0009`, and `0010`; bootstrap host is Windows/Python, intended native target is x86-64 Linux/ELF/System V AMD64. |
| 779 | Define compiler ownership boundaries and replacement rules | `implemented` | `decisions/0001-bootstrap-policy.md`, `0006`, `0007`, `0009`, and the dependency register. |
| 780 | Approve bootstrap-to-self-hosting stage plan and exit criteria | `implemented` | `decisions/0007` and `0010`; measurable replacement, self-compilation, reproducibility, and clean-build criteria are recorded. |
| 781 | Create canonical compiler repository layout | `implemented` | `docs/compiler-repository-layout.md` and the versioned `compiler/`, `runtime/`, `stdlib/`, `spec/`, `tests/`, `tools/`, `docs/`, `decisions/`, and `generated/` boundaries. |
| 782 | Separate compiler/runtime/stdlib/tests/docs/tools/generated artifacts | `implemented` | Directory boundary README files and `tests/test_repository_layout.py`; the runtime and standard library are reserved, not falsely marked implemented. |
| 783 | Deterministic build-system entry point | `verified` | `scripts/build_stage0.py --check` parses the bootstrap source and emits a sorted SHA-256 manifest; `docs/build-stage0.md` documents the command; `tests/test_build_stage0.py` proves repeated output is identical. |
| 784 | Pin compiler/linker/backend/build-tool versions | `verified` | `docs/toolchain-lock.json` pins Python 3.13.17 and explicitly records the unavailable native assembler/linker; `tests/test_toolchain_config.py` checks disclosure. |
| 785 | Host detection and explicit target selection | `implemented` | `docs/target-config.json` distinguishes the Windows bootstrap host from the intended x86-64 Linux/ELF/System V AMD64 target; dynamic CLI target detection is still incomplete. |
| 786 | Continuous integration | `implemented` | `.github/workflows/arc-bootstrap.yml` declares Python 3.13, diff/build/unit/byte-compile/example/fixture gates; `tests/test_ci_config.py` validates the workflow. No hosted CI run has been observed, so it is not `verified`. |
| 787 | Source provenance and dependency inventory | `implemented` | The bootstrap dependency register records source paths, owners, boundaries, and removal criteria. |
| 788 | Clean/reproducible bootstrap checks | `verified` | `scripts/check_reproducible_stage0.py` reproduces the sorted manifest in a clean temporary copy and runs the clean-copy suite; `tests/test_reproducible_stage0.py` passes. |
| 789 | Compiler version/target/features/build reporting | `verified` | `compiler/stage0/arc0/config.py` and the CLI `version` command report bootstrap status, Python version, host, intended target/ABI, features, and native-backend/build status; JSON and human-readable tests pass. |
| 790 | Contributor/review/triage/release workflow | `verified` | `CONTRIBUTING.md` now defines pull-request/review/triage/release-branching gates and exact local commands; `tests/test_governance_docs.py` passes. |
| 791 | Canonical source loader/encoding validation | `implemented` | `source.py` and tests implement UTF-8 source loading; complete conformance evidence is still limited. |
| 792 | Source buffers/file identities/line maps/spans | `implemented` | `source.py` provides source files and spans; full module/file identity work is later. |
| 793 | Canonical token inventory/representation | `implemented` | `tokens.py` and `lexer.py` exist for the initial subset. |
| 794 | Lexer for initial syntax subset | `implemented` | `lexer.py` and lexer tests pass for the declared subset. |
| 795 | Lexer malformed-literal/escape/comment/character diagnostics | `partially_implemented` | Core diagnostics and unterminated literal coverage exist; complete malformed corpus is absent. |
| 796 | Parser infrastructure and initial grammar | `implemented` | `parser.py` covers the tested initial subset and recovery paths. |
| 797 | AST nodes with spans | `implemented` | `ast.py` defines the source AST and `ast_to_data`; span preservation is used by diagnostics. |
| 798 | Parser diagnostics/synchronization/recovery | `implemented` | Parser recovery and obsolete-syntax diagnostics are covered by source and tests; adversarial completeness is later. |
| 799 | Golden lexer/parser valid/invalid/adversarial tests | `partially_implemented` | Focused tests and fixtures exist, but no complete golden/adversarial corpus. |
| 800 | Verify front end follows Part XXXV syntax authority | `implemented` | `spec/` extracts, README, parser, and tests use the authoritative type-first subset; full edition conformance remains incomplete. |
| 801 | Module identity/import/dependency cycles | `not_started` / `deferred` | Modules are outside the Stage 0 subset. |
| 802 | Scopes/symbol tables/name resolution | `implemented` | `semantics.py` checks lexical scopes and names for the initial subset. |
| 803 | Canonical type identities/built-ins | `partially_implemented` | Primitive `ArcType` identities exist; full canonical type inventory is absent. |
| 804 | Type checking declarations/expressions/calls/returns | `implemented` | `semantics.py` and compile-fail tests cover the initial subset. |
| 805 | Explicit conversion checking | `implemented` | `expression -> Type` is parsed, checked, evaluated, and lowered to `convert` for the supported types. |
| 806 | Access-control/declaration validation | `partially_implemented` | Function visibility and `main` validation exist; full access-control rules do not. |
| 807 | Definite initialization/control-flow validation | `partially_implemented` | Basic return/break/continue/switch validation exists; full definite initialization is not implemented. |
| 808 | Reference evaluator | `implemented` | `evaluator.py` executes the supported subset as a separate oracle; it is not native compilation. |
| 809 | Compile-fail tests and stable diagnostic IDs | `implemented` | Invalid fixtures and unit tests pass for the initial subset; complete conformance corpus is later. |
| 810 | Differential evaluator/native comparison | `blocked` / `not_started` | No native executable exists; current tests compare verified IR structure and evaluator behavior only, explicitly not native output. |
| 811 | Typed HIR construction | `not_started` | Current Python IR is compiler-owned target-independent IR, not the complete typed HIR milestone. |
| 812 | MIR construction with explicit CFG blocks/terminators | `implemented` | `lowering.py` constructs CFGs for `if`/`else`, `switch`, `while`, `do while`, `repeat`, and `repeat each`; the initial subset is verifier-tested. Full HIR/MIR separation remains. |
| 813 | IR type/dominance/CFG/operand verification | `partially_implemented` | `IRVerifier` checks operand types, return types, terminator targets, branch booleans, reachability, and missing terminators; dominance/ownership/lifetime proofs remain later work. |
| 814–820 | Native lowering through no-transpilation executable path | `blocked` / `not_started` | No native backend, object emission, linker integration, `.arcbin`, or runnable native executable exists. |
| 821–830 | Runtime and first native program | `blocked` / `not_started` | Native target toolchain and Arc-owned runtime are absent. |
| 831–840 | Arc-written compiler foundation | `not_started` | No Arc-written compiler source exists; Python remains temporary. |
| 841–850 | Self-compilation and bootstrap replacement | `not_started` | No self-compilation generation exists. |
| 851–860 | Self-hosted assurance and release integration | `not_started` | No self-hosted compiler, safety/conformance release evidence, or release gate exists. |

## User-requested CFG milestone mapping

The user's phrase “Task 773: verified control-flow lowering” conflicts with the
latest attached specification. The repository does not rename official Task
773. The requested deliverable is implemented as the initial subset of
official Task 812, with the relevant verifier obligations from Task 813.

Evidence:

- `compiler/stage0/arc0/lowering.py` emits `branch`, `jump`, and `return`.
- `compiler/stage0/arc0/ir.py` verifies target existence, operand types,
  terminators, and reachability.
- `tests/test_ir.py` has positive tests for every requested construct and
  negative tests for missing terminators, missing targets, unreachable blocks,
  non-boolean branches, and wrong return types.
- `python -m compiler.stage0.arc0 ir examples/control_flow/Main.Arc` exits 0
  and ends with `verified arc-ir-v1`.
- The separate reference evaluator still owns runtime observations; this IR
  path does not execute Arc source or claim native compilation.

## Verification gate

The 2026-11-29 final verification command is:

```text
python -m unittest discover -s tests -v
```

The tracker is updated only after that command, the example CLI checks, and
the invalid-fixture checks pass. Native code generation, Arc-written compiler
source, self-hosting, and memory-safety claims remain incomplete.

## Next incomplete sequence

After the verified policy, layout, deterministic-build, toolchain-lock,
clean-copy, version-reporting, and governance tasks, and the implemented CI
workflow, the next incomplete official task is **791: implement the canonical
source-file loader and encoding validation**. Existing loader code is partial
evidence; the full official acceptance corpus remains to be completed.
