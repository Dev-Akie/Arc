<!-- SPDX-License-Identifier: Apache-2.0 -->

# Arc project board

This repository-controlled board is generated from the authoritative `Arc.md` roadmap.
It contains all 64 roadmap phases and all 860 global task IDs. Each task is a separate
card under its phase lane; the project is not represented as one issue.

No external hosted project board is claimed by this artifact. GitHub repository governance
is recorded separately in `docs/task-025-governance-configuration.md`; this board does not
invent or imply GitHub Projects permissions, a hosted board URL, or external credentials.

Status values are imported from `docs/task-audit-1-770.json` and `docs/task-tracker.md`.
Tasks without implementation evidence retain the roadmap's documented `not_started`
default. The task definition and source line remain authoritative in `Arc.md`.

## Board index

| Phase | Task IDs | Cards | Source |
|---|---:|---:|---|
| Phase A — Learn the prerequisites and establish the engineering environment | 1–30 | 30 | Part XXXI, `Arc.md:7915` |
| Phase B — Freeze Arc 0.1: the first implementable language edition | 31–73 | 43 | Part XXXI, `Arc.md:7962` |
| Phase C — Build the Stage 0 compiler foundation | 74–86 | 13 | Part XXXI, `Arc.md:8025` |
| Phase D — Implement and verify the lexer | 87–101 | 15 | Part XXXI, `Arc.md:8047` |
| Phase E — Implement the parser and AST | 102–121 | 20 | Part XXXI, `Arc.md:8071` |
| Phase F — Diagnostics, formatter, and source tooling | 122–132 | 11 | Part XXXI, `Arc.md:8100` |
| Phase G — Name resolution and semantic analysis | 133–147 | 15 | Part XXXI, `Arc.md:8120` |
| Phase H — Implement the Arc 0.1 type checker | 148–163 | 16 | Part XXXI, `Arc.md:8144` |
| Phase I — Build the reference evaluator | 164–175 | 12 | Part XXXI, `Arc.md:8169` |
| Phase J — Design Arc IR and the verified lowering pipeline | 176–190 | 15 | Part XXXI, `Arc.md:8190` |
| Phase K — Build the first native backend and executable | 191–208 | 18 | Part XXXI, `Arc.md:8214` |
| Phase L — Runtime, memory safety, and execution guarantees | 209–225 | 17 | Part XXXI, `Arc.md:8241` |
| Phase M — Core standard library, complete method catalogue, and I/O | 226–240 | 15 | Part XXXI, `Arc.md:8267` |
| Phase N — Imports, modules, project manifests, and build system | 241–256 | 16 | Part XXXI, `Arc.md:8291` |
| Phase O — Testing, debugging, profiling, and developer productivity | 257–273 | 17 | Part XXXI, `Arc.md:8316` |
| Phase P — Pacman, package format, registry, and ecosystem trust | 274–291 | 18 | Part XXXI, `Arc.md:8342` |
| Phase Q — VS Code extension and editor ecosystem | 292–305 | 14 | Part XXXI, `Arc.md:8369` |
| Phase R — Advanced language features, introduced by edition | 306–324 | 19 | Part XXXI, `Arc.md:8392` |
| Phase S — Advanced memory, concurrency, and low-level systems capabilities | 325–340 | 16 | Part XXXI, `Arc.md:8420` |
| Phase T — Self-hosting, compiler optimization, and compiler independence | 341–356 | 16 | Part XXXI, `Arc.md:8445` |
| Phase U — Expand native platforms and architectures | 357–367 | 11 | Part XXXI, `Arc.md:8470` |
| Phase V — Web, browser, and full-stack application SDK | 368–395 | 28 | Part XXXI, `Arc.md:8490` |
| Phase W — Database and data-engineering SDK | 396–408 | 13 | Part XXXI, `Arc.md:8527` |
| Phase X — Desktop and mobile application SDKs | 409–422 | 14 | Part XXXI, `Arc.md:8549` |
| Phase Y — AI, machine learning, and scientific-computing SDK | 423–437 | 15 | Part XXXI, `Arc.md:8572` |
| Phase Z — Game, graphics, audio, video, AR, and VR SDKs | 438–452 | 15 | Part XXXI, `Arc.md:8596` |
| Phase AA — Networking, distributed systems, cloud, and DevOps SDKs | 453–468 | 16 | Part XXXI, `Arc.md:8620` |
| Phase AB — Operating systems, embedded systems, IoT, and robotics | 469–483 | 15 | Part XXXI, `Arc.md:8645` |
| Phase AC — Cybersecurity, cryptography, blockchain, and trusted-computing SDKs | 484–497 | 14 | Part XXXI, `Arc.md:8669` |
| Phase AD — Documentation, education, community, and public governance | 498–512 | 15 | Part XXXI, `Arc.md:8692` |
| Phase AE — Release engineering and production readiness | 513–529 | 17 | Part XXXI, `Arc.md:8716` |
| Phase AF — Optimization architecture and pass manager | 530–539 | 10 | Part XXXVI, `Arc.md:11046` |
| Phase AG — Correctness-first scalar optimizations | 540–549 | 10 | Part XXXVI, `Arc.md:11063` |
| Phase AH — Optimization profiles and native code quality | 550–559 | 10 | Part XXXVI, `Arc.md:11080` |
| Phase AI — Runtime and memory optimization | 560–569 | 10 | Part XXXVI, `Arc.md:11097` |
| Phase AJ — Advanced interprocedural and loop optimization | 570–579 | 10 | Part XXXVI, `Arc.md:11114` |
| Phase AK — LTO, PGO, reproducibility, and release hardening | 580–590 | 11 | Part XXXVI, `Arc.md:11131` |
| Phase AL — ownership and borrow-checker specification | 591–600 | 10 | Part XXXVII, `Arc.md:11669` |
| Phase AM — safe concurrency and interior mutability | 601–610 | 10 | Part XXXVII, `Arc.md:11686` |
| Phase AN — unsafe, FFI, and platform hardening | 611–620 | 10 | Part XXXVII, `Arc.md:11703` |
| Phase AO — secure standard library and supply chain | 621–630 | 10 | Part XXXVII, `Arc.md:11720` |
| Phase AP — safety-preserving optimizer assurance | 631–640 | 10 | Part XXXVII, `Arc.md:11737` |
| Phase AQ — security assurance and release readiness | 641–650 | 10 | Part XXXVII, `Arc.md:11754` |
| Phase AR — type-system formalization and implementation | 651–660 | 10 | Part XXXVIII, `Arc.md:12380` |
| Phase AS — typed IR, MIR, and SSA verification | 661–670 | 10 | Part XXXVIII, `Arc.md:12394` |
| Phase AT — effect model and optimizer correctness | 671–680 | 10 | Part XXXVIII, `Arc.md:12408` |
| Phase AU — advanced scalar and interprocedural optimization | 681–690 | 10 | Part XXXVIII, `Arc.md:12422` |
| Phase AV — loop, SIMD, and memory optimization | 691–700 | 10 | Part XXXVIII, `Arc.md:12436` |
| Phase AW — performance automation and release assurance | 701–710 | 10 | Part XXXVIII, `Arc.md:12450` |
| Phase AX — master roadmap integration and project tracking | 711–720 | 10 | Part XXXIX, `Arc.md:12841` |
| Phase AY — analysis manager and pass infrastructure | 721–730 | 10 | Part XXXIX, `Arc.md:12855` |
| Phase AZ — baseline optimization engine | 731–740 | 10 | Part XXXIX, `Arc.md:12869` |
| Phase BA — interprocedural and specialization engine | 741–750 | 10 | Part XXXIX, `Arc.md:12883` |
| Phase BB — loop, memory, and target-aware engine | 751–760 | 10 | Part XXXIX, `Arc.md:12897` |
| Phase BC — cache, benchmarking, and Arc 2.0 integration | 761–770 | 10 | Part XXXIX, `Arc.md:12911` |
| Phase BD — self-hosting policy and architecture decisions | 771–780 | 10 | Part XL, `Arc.md:13124` |
| Phase BE — bootstrap repository and build foundation | 781–790 | 10 | Part XL, `Arc.md:13138` |
| Phase BF — bootstrap front end | 791–800 | 10 | Part XL, `Arc.md:13152` |
| Phase BG — semantic core and reference behavior | 801–810 | 10 | Part XL, `Arc.md:13166` |
| Phase BH — IR, verifier, and native executable path | 811–820 | 10 | Part XL, `Arc.md:13180` |
| Phase BI — minimal runtime and first working Arc program | 821–830 | 10 | Part XL, `Arc.md:13194` |
| Phase BJ — Arc-written compiler foundation | 831–840 | 10 | Part XL, `Arc.md:13208` |
| Phase BK — self-compilation and bootstrap replacement | 841–850 | 10 | Part XL, `Arc.md:13222` |
| Phase BL — self-hosted compiler assurance and release integration | 851–860 | 10 | Part XL, `Arc.md:13236` |

## Phase A — Learn the prerequisites and establish the engineering environment

Source: Part XXXI, `Arc.md:7915`. Task cards 1–30; 30 cards.

### Task 1: `verified`

- Definition: Learn binary, hexadecimal, bits, bytes, signed numbers, unsigned numbers, and two's-complement representation.
- Source: `Arc.md:7921`
- Status source: `docs/task-audit-1-770.json`

### Task 2: `verified`

- Definition: Learn how CPU registers, arithmetic logic units, instruction sets, memory buses, caches, and RAM work at a high level.
- Source: `Arc.md:7922`
- Status source: `docs/task-audit-1-770.json`

### Task 3: `verified`

- Definition: Learn the difference between source code, assembly, machine code, object files, executable files, libraries, and processes.
- Source: `Arc.md:7923`
- Status source: `docs/task-audit-1-770.json`

### Task 4: `verified`

- Definition: Learn stack memory, heap memory, virtual memory, address spaces, pages, alignment, and memory protection.
- Source: `Arc.md:7924`
- Status source: `docs/task-audit-1-770.json`

### Task 5: `verified`

- Definition: Learn process startup, environment variables, arguments, standard input, standard output, standard error, and exit codes.
- Source: `Arc.md:7925`
- Status source: `docs/task-audit-1-770.json`

### Task 6: `verified`

- Definition: Learn the role of an operating system, kernel, system calls, loaders, linkers, and runtime libraries.
- Source: `Arc.md:7926`
- Status source: `docs/task-audit-1-770.json`

### Task 7: `verified`

- Definition: Learn the difference between static linking and dynamic linking, and inspect a native executable on the chosen host.
- Source: `Arc.md:7927`
- Status source: `docs/task-audit-1-770.json`

### Task 8: `verified`

- Definition: Learn basic terminal use, filesystem paths, permissions, processes, and shell pipelines.
- Source: `Arc.md:7928`
- Status source: `docs/task-audit-1-770.json`

### Task 9: `verified`

- Definition: Study propositional logic, truth tables, predicates, sets, relations, functions, and basic proof techniques.
- Source: `Arc.md:7932`
- Status source: `docs/task-audit-1-770.json`

### Task 10: `verified`

- Definition: Study binary arithmetic, modular arithmetic, bitwise operations, and integer overflow.
- Source: `Arc.md:7933`
- Status source: `docs/task-audit-1-770.json`

### Task 11: `verified`

- Definition: Study functions, recursion, induction, invariants, and termination arguments.
- Source: `Arc.md:7934`
- Status source: `docs/task-audit-1-770.json`

### Task 12: `verified`

- Definition: Study data structures: arrays, linked lists, stacks, queues, hash tables, trees, heaps, graphs, and tries.
- Source: `Arc.md:7935`
- Status source: `docs/task-audit-1-770.json`

### Task 13: `verified`

- Definition: Study algorithm analysis, Big-O, Big-Theta, Big-Omega, time complexity, and space complexity.
- Source: `Arc.md:7936`
- Status source: `docs/task-audit-1-770.json`

### Task 14: `verified`

- Definition: Study sorting, searching, graph traversal, shortest paths, dynamic programming, greedy methods, and amortized analysis.
- Source: `Arc.md:7937`
- Status source: `docs/task-audit-1-770.json`

### Task 15: `verified`

- Definition: Study concurrency basics: race conditions, atomicity, mutual exclusion, deadlocks, starvation, and data races.
- Source: `Arc.md:7938`
- Status source: `docs/task-audit-1-770.json`

### Task 16: `verified`

- Definition: Study floating-point representation, rounding, precision, NaN, infinities, and numerical error.
- Source: `Arc.md:7939`
- Status source: `docs/task-audit-1-770.json`

### Task 17: `verified`

- Definition: Choose and document the first host environment and first target. Keep the first target to x86-64 Linux unless a documented constraint requires another choice.
- Source: `Arc.md:7943`
- Status source: `docs/task-audit-1-770.json`

### Task 18: `verified`

- Definition: Install and pin the selected host compiler/toolchain, assembler, linker, debugger, build utilities, and test tools used only for bootstrapping.
- Source: `Arc.md:7944`
- Status source: `docs/task-audit-1-770.json`

### Task 19: `verified`

- Definition: Create the `arc` source repository and place the canonical `Arc.md` at its root.
- Source: `Arc.md:7945`
- Status source: `docs/task-audit-1-770.json`

### Task 20: `verified`

- Definition: Create `README.md` describing Arc's goals, non-goals, current status, bootstrap approach, and supported host/target.
- Source: `Arc.md:7946`
- Status source: `docs/task-audit-1-770.json`

### Task 21: `verified`

- Definition: Choose and record the project license after considering compiler, runtime, SDK, package-registry, documentation, and contribution goals.
- Source: `Arc.md:7947`
- Status source: `docs/task-audit-1-770.json`

### Task 22: `verified`

- Definition: Create `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`, `SUPPORT.md`, and `CHANGELOG.md`.
- Source: `Arc.md:7948`
- Status source: `docs/task-audit-1-770.json`

### Task 23: `verified`

- Definition: Create the directory structure in Section 196 and add a short `README.md` inside each major subsystem directory.
- Source: `Arc.md:7949`
- Status source: `docs/task-audit-1-770.json`

### Task 24: `verified`

- Definition: Add `.gitignore` rules for generated binaries, build caches, local IDE state, temporary files, downloaded packages, and secrets.
- Source: `Arc.md:7950`
- Status source: `docs/task-audit-1-770.json`

### Task 25: `verified`

- Definition: Configure branch protection, pull-request review, code ownership, issue templates, and release tagging policy.
- Source: `Arc.md:7951`
- Status source: `docs/task-audit-1-770.json`

### Task 26: `verified`

- Definition: Create a continuous-integration skeleton that checks formatting, documentation links, repository structure, and later compiler tests.
- Source: `Arc.md:7952`
- Status source: `docs/task-audit-1-770.json`

### Task 27: `verified`

- Definition: Create architecture decision records for bootstrap, initial target, compiler architecture, language edition, license, and package trust model.
- Source: `Arc.md:7953`
- Status source: `docs/task-audit-1-770.json`

### Task 28: `implemented_not_verified`

- Definition: Create a project board with all phases and task IDs from this roadmap; do not track the whole project as one issue.
- Source: `Arc.md:7954`
- Status source: `docs/task-audit-1-770.json`

### Task 29: `partially_implemented`

- Definition: Create a decision log explaining every deliberate deviation from this roadmap.
- Source: `Arc.md:7955`
- Status source: `docs/task-audit-1-770.json`

### Task 30: `implemented_not_verified`

- Definition: Verify that a new contributor can clone the repository and reproduce all currently available checks without hidden local files.
- Source: `Arc.md:7956`
- Status source: `docs/task-audit-1-770.json`

## Phase B — Freeze Arc 0.1: the first implementable language edition

Source: Part XXXI, `Arc.md:7962`. Task cards 31–73; 43 cards.

### Task 31: `verified`

- Definition: Freeze the language name as `Arc`, case-sensitive identifiers/keywords, and `.Arc` source extension.
- Source: `Arc.md:7968`
- Status source: `docs/task-audit-1-770.json`

### Task 32: `implemented_not_verified`

- Definition: Freeze the source encoding and newline policy; recommended source encoding is UTF-8.
- Source: `Arc.md:7969`
- Status source: `docs/task-audit-1-770.json`

### Task 33: `partially_implemented`

- Definition: Freeze whitespace, indentation significance (not significant), comments, documentation comments, and block-comment behavior.
- Source: `Arc.md:7970`
- Status source: `docs/task-audit-1-770.json`

### Task 34: `verified`

- Definition: Freeze the mandatory semicolon rules for statements, declarations, and completed block constructs. Ensure examples and grammar use the same rule.
- Source: `Arc.md:7971`
- Status source: `docs/task-audit-1-770.json`

### Task 35: `partially_implemented`

- Definition: Freeze identifier start/continuation rules, Unicode identifier policy, reserved words, contextual keywords, and naming conventions.
- Source: `Arc.md:7972`
- Status source: `docs/task-audit-1-770.json`

### Task 36: `partially_implemented`

- Definition: Freeze string literal quoting, escape sequences, raw strings if supported, interpolation rules, and Unicode indexing semantics.
- Source: `Arc.md:7973`
- Status source: `docs/task-audit-1-770.json`

### Task 37: `partially_implemented`

- Definition: Freeze numeric literal syntax, bases, separators, suffixes, exponents, and invalid literal diagnostics.
- Source: `Arc.md:7974`
- Status source: `docs/task-audit-1-770.json`

### Task 38: `verified`

- Definition: Freeze the exact `main` entry-point signature and the process exit-code contract.
- Source: `Arc.md:7975`
- Status source: `docs/task-audit-1-770.json`

### Task 39: `partially_implemented`

- Definition: Freeze primitive types for Arc 0.1: `bool`, fixed-width signed integers, fixed-width unsigned integers, `f32`, `f64`, and `string`.
- Source: `Arc.md:7979`
- Status source: `docs/task-audit-1-770.json`

### Task 40: `implemented_not_verified`

- Definition: Decide whether `char`, byte, void/unit, and null are part of 0.1 or deferred; document each decision.
- Source: `Arc.md:7980`
- Status source: `docs/task-audit-1-770.json`

### Task 41: `partially_implemented`

- Definition: Freeze variable declarations (`var`) and immutable bindings (`const`), initialization, reassignment, and shadowing.
- Source: `Arc.md:7981`
- Status source: `docs/task-audit-1-770.json`

### Task 42: `partially_implemented`

- Definition: Freeze explicit type annotations and the limited type-inference rules available in 0.1.
- Source: `Arc.md:7982`
- Status source: `docs/task-audit-1-770.json`

### Task 43: `partially_implemented`

- Definition: Freeze arithmetic, comparison, equality, logical, bitwise, shift, assignment, and compound-assignment operators supported in 0.1.
- Source: `Arc.md:7983`
- Status source: `docs/task-audit-1-770.json`

### Task 44: `partially_implemented`

- Definition: Publish a complete operator-precedence and associativity table. Include `**` only if its exact precedence and associativity are defined.
- Source: `Arc.md:7984`
- Status source: `docs/task-audit-1-770.json`

### Task 45: `verified`

- Definition: Freeze left-to-right or other exact evaluation order for operands, arguments, field access, and calls.
- Source: `Arc.md:7985`
- Status source: `docs/task-audit-1-770.json`

### Task 46: `verified`

- Definition: Freeze short-circuit semantics for `&&` and `||`, and semantics of unary `!`.
- Source: `Arc.md:7986`
- Status source: `docs/task-audit-1-770.json`

### Task 47: `partially_implemented`

- Definition: Freeze integer overflow behavior, division/remainder behavior, divide-by-zero behavior, and checked versus wrapping arithmetic policy.
- Source: `Arc.md:7987`
- Status source: `docs/task-audit-1-770.json`

### Task 48: `partially_implemented`

- Definition: Freeze floating-point behavior, conversions, comparisons, and the handling of NaN and infinities.
- Source: `Arc.md:7988`
- Status source: `docs/task-audit-1-770.json`

### Task 49: `partially_implemented`

- Definition: Freeze assignment rules, lvalue rules, mutability, definite initialization, and reading-before-initialization diagnostics.
- Source: `Arc.md:7989`
- Status source: `docs/task-audit-1-770.json`

### Task 50: `partially_implemented`

- Definition: Freeze scope nesting, visibility, declaration-before-use rules, and name-resolution precedence.
- Source: `Arc.md:7990`
- Status source: `docs/task-audit-1-770.json`

### Task 51: `implemented_not_verified`

- Definition: Freeze block syntax using `{` and `}`, including nested blocks.
- Source: `Arc.md:7994`
- Status source: `docs/task-audit-1-770.json`

### Task 52: `implemented_not_verified`

- Definition: Freeze `if`, `else if`, `else`, nested conditionals, and the required semicolon after the complete conditional.
- Source: `Arc.md:7995`
- Status source: `docs/task-audit-1-770.json`

### Task 53: `implemented_not_verified`

- Definition: Freeze `switch`, `option`, `default`, matching rules, duplicate-option errors, and no-implicit-fallthrough behavior.
- Source: `Arc.md:7996`
- Status source: `docs/task-audit-1-770.json`

### Task 54: `implemented_not_verified`

- Definition: Freeze `repeat` counting, `repeat each`, `while`, `do while`, `break`, and `continue` syntax and exact boundary behavior.
- Source: `Arc.md:7997`
- Status source: `docs/task-audit-1-770.json`

### Task 55: `implemented_not_verified`

- Definition: Freeze function declaration syntax, parameter order, return types, calls, and `return` behavior.
- Source: `Arc.md:7998`
- Status source: `docs/task-audit-1-770.json`

### Task 56: `deferred`

- Definition: Freeze function overloading policy for 0.1; defer it if deterministic resolution is not yet fully specified.
- Source: `Arc.md:7999`
- Status source: `docs/task-audit-1-770.json`

### Task 57: `partially_implemented`

- Definition: Freeze recursion behavior and define a predictable stack-exhaustion outcome.
- Source: `Arc.md:8000`
- Status source: `docs/task-audit-1-770.json`

### Task 58: `partially_implemented`

- Definition: Freeze output and the smallest supported input API, including their error behavior.
- Source: `Arc.md:8001`
- Status source: `docs/task-audit-1-770.json`

### Task 59: `implemented_not_verified`

- Definition: Freeze compile-time errors versus runtime errors and their exit/reporting conventions.
- Source: `Arc.md:8002`
- Status source: `docs/task-audit-1-770.json`

### Task 60: `deferred`

- Definition: Freeze source module boundaries and whether multiple source files are accepted in 0.1.
- Source: `Arc.md:8003`
- Status source: `docs/task-audit-1-770.json`

### Task 61: `implemented_not_verified`

- Definition: Write `spec/Arc.ebnf` for the complete Arc 0.1 grammar.
- Source: `Arc.md:8007`
- Status source: `docs/task-audit-1-770.json`

### Task 62: `implemented_not_verified`

- Definition: Write `spec/lexical-rules.md` with token definitions and examples.
- Source: `Arc.md:8008`
- Status source: `docs/task-audit-1-770.json`

### Task 63: `implemented_not_verified`

- Definition: Write `spec/type-system.md` with every 0.1 type and conversion rule.
- Source: `Arc.md:8009`
- Status source: `docs/task-audit-1-770.json`

### Task 64: `implemented_not_verified`

- Definition: Write `spec/evaluation-order.md` with operator precedence and expression sequencing.
- Source: `Arc.md:8010`
- Status source: `docs/task-audit-1-770.json`

### Task 65: `implemented_not_verified`

- Definition: Write `spec/numeric-semantics.md` with fixed-width arithmetic and floating-point policy.
- Source: `Arc.md:8011`
- Status source: `docs/task-audit-1-770.json`

### Task 66: `implemented_not_verified`

- Definition: Write `spec/runtime-semantics.md` with startup, output, exit status, and runtime failure behavior.
- Source: `Arc.md:8012`
- Status source: `docs/task-audit-1-770.json`

### Task 67: `not_started`

- Definition: Create at least 100 valid source fixtures that cover every 0.1 grammar production.
- Source: `Arc.md:8013`
- Status source: `docs/task-audit-1-770.json`

### Task 68: `not_started`

- Definition: Create at least 100 invalid fixtures with the exact expected diagnostic category and source span.
- Source: `Arc.md:8014`
- Status source: `docs/task-audit-1-770.json`

### Task 69: `partially_implemented`

- Definition: Create test cases for every operator-precedence pair and every associativity rule.
- Source: `Arc.md:8015`
- Status source: `docs/task-audit-1-770.json`

### Task 70: `partially_implemented`

- Definition: Create nested conditional, nested loop, switch, recursion, and scope fixtures.
- Source: `Arc.md:8016`
- Status source: `docs/task-audit-1-770.json`

### Task 71: `partially_implemented`

- Definition: Create a language decision record for every disputed or deferred syntax/semantics point.
- Source: `Arc.md:8017`
- Status source: `docs/task-audit-1-770.json`

### Task 72: `partially_implemented`

- Definition: Review the grammar for ambiguity and verify that the parser can implement it deterministically.
- Source: `Arc.md:8018`
- Status source: `docs/task-audit-1-770.json`

### Task 73: `deferred`

- Definition: Freeze the Arc 0.1 language edition and reject unreviewed syntax additions until the first conformance suite passes.
- Source: `Arc.md:8019`
- Status source: `docs/task-audit-1-770.json`

## Phase C — Build the Stage 0 compiler foundation

Source: Part XXXI, `Arc.md:8025`. Task cards 74–86; 13 cards.

### Task 74: `verified`

- Definition: Finalize the documented bootstrap choice: temporary implementation-language seed compiler, or a deliberately larger assembly seed compiler.
- Source: `Arc.md:8029`
- Status source: `docs/task-audit-1-770.json`

### Task 75: `verified`

- Definition: Pin the Stage 0 toolchain version and record its exact installation/build procedure.
- Source: `Arc.md:8030`
- Status source: `docs/task-audit-1-770.json`

### Task 76: `verified`

- Definition: Define the boundary between Stage 0 and Arc: Stage 0 may implement the compiler, but must not transpile Arc source into another high-level language.
- Source: `Arc.md:8031`
- Status source: `docs/task-audit-1-770.json`

### Task 77: `implemented_not_verified`

- Definition: Create the `compiler/stage0` project and its build script.
- Source: `Arc.md:8032`
- Status source: `docs/task-audit-1-770.json`

### Task 78: `implemented_not_verified`

- Definition: Implement command-line argument parsing for `check`, `tokens`, `ast`, `build`, `run` (only when safe/available), and `version` commands.
- Source: `Arc.md:8033`
- Status source: `docs/task-audit-1-770.json`

### Task 79: `verified`

- Definition: Implement source-file loading with UTF-8 validation and clear file-read errors.
- Source: `Arc.md:8034`
- Status source: `docs/task-audit-1-770.json`

### Task 80: `verified`

- Definition: Implement source file identity, line/column tracking, byte offsets, and source-span data structures.
- Source: `Arc.md:8035`
- Status source: `docs/task-audit-1-770.json`

### Task 81: `verified`

- Definition: Implement diagnostic categories, severity levels, error codes, and stable error-message formatting.
- Source: `Arc.md:8036`
- Status source: `docs/task-audit-1-770.json`

### Task 82: `verified`

- Definition: Implement internal compiler result/error types; avoid uncontrolled process termination for ordinary source errors.
- Source: `Arc.md:8037`
- Status source: `docs/task-audit-1-770.json`

### Task 83: `partially_implemented`

- Definition: Implement a compiler configuration object for edition, target, optimization mode, output path, and diagnostics format.
- Source: `Arc.md:8038`
- Status source: `docs/task-audit-1-770.json`

### Task 84: `partially_implemented`

- Definition: Implement deterministic build logs and machine-readable diagnostic output for editor integration.
- Source: `Arc.md:8039`
- Status source: `docs/task-audit-1-770.json`

### Task 85: `verified`

- Definition: Add unit tests for command-line parsing, file loading, source mapping, and diagnostic formatting.
- Source: `Arc.md:8040`
- Status source: `docs/task-audit-1-770.json`

### Task 86: `implemented_not_verified`

- Definition: Add a clean-checkout build test for the Stage 0 executable.
- Source: `Arc.md:8041`
- Status source: `docs/task-audit-1-770.json`

## Phase D — Implement and verify the lexer

Source: Part XXXI, `Arc.md:8047`. Task cards 87–101; 15 cards.

### Task 87: `implemented_not_verified`

- Definition: Define the complete token enum from `Arc.ebnf`.
- Source: `Arc.md:8051`
- Status source: `docs/task-audit-1-770.json`

### Task 88: `implemented_not_verified`

- Definition: Implement whitespace and newline scanning while preserving source positions.
- Source: `Arc.md:8052`
- Status source: `docs/task-audit-1-770.json`

### Task 89: `implemented_not_verified`

- Definition: Implement single-line comments and block comments, including unterminated-comment diagnostics.
- Source: `Arc.md:8053`
- Status source: `docs/task-audit-1-770.json`

### Task 90: `implemented_not_verified`

- Definition: Implement identifiers and case-sensitive keyword recognition.
- Source: `Arc.md:8054`
- Status source: `docs/task-audit-1-770.json`

### Task 91: `partially_implemented`

- Definition: Implement numeric literals: decimal integers, other approved bases, floating-point numbers, exponents, and suffixes.
- Source: `Arc.md:8055`
- Status source: `docs/task-audit-1-770.json`

### Task 92: `partially_implemented`

- Definition: Implement string literals, escape sequences, invalid escape diagnostics, and unterminated-string diagnostics.
- Source: `Arc.md:8056`
- Status source: `docs/task-audit-1-770.json`

### Task 93: `implemented_not_verified`

- Definition: Implement all punctuation and grouping symbols.
- Source: `Arc.md:8057`
- Status source: `docs/task-audit-1-770.json`

### Task 94: `implemented_not_verified`

- Definition: Implement all arithmetic, comparison, logical, bitwise, shift, assignment, and compound-assignment tokens selected for 0.1.
- Source: `Arc.md:8058`
- Status source: `docs/task-audit-1-770.json`

### Task 95: `implemented_not_verified`

- Definition: Implement token spans and a lossless or sufficiently precise source mapping for every token.
- Source: `Arc.md:8059`
- Status source: `docs/task-audit-1-770.json`

### Task 96: `not_started`

- Definition: Implement token-stream snapshots for golden tests.
- Source: `Arc.md:8060`
- Status source: `docs/task-audit-1-770.json`

### Task 97: `partially_implemented`

- Definition: Implement tests for keywords, identifiers, case sensitivity, numbers, strings, comments, operators, and semicolons.
- Source: `Arc.md:8061`
- Status source: `docs/task-audit-1-770.json`

### Task 98: `partially_implemented`

- Definition: Implement negative tests for malformed characters, literals, comments, and invalid escape sequences.
- Source: `Arc.md:8062`
- Status source: `docs/task-audit-1-770.json`

### Task 99: `not_started`

- Definition: Add fuzz tests for arbitrary byte and Unicode input; lexer must never panic or read outside bounds.
- Source: `Arc.md:8063`
- Status source: `docs/task-audit-1-770.json`

### Task 100: `verified`

- Definition: Add a `tokens` CLI view that displays token kind, lexeme, and source span.
- Source: `Arc.md:8064`
- Status source: `docs/task-audit-1-770.json`

### Task 101: `not_started`

- Definition: Verify that tokenizing the entire valid and invalid fixture corpus is deterministic.
- Source: `Arc.md:8065`
- Status source: `docs/task-audit-1-770.json`

## Phase E — Implement the parser and AST

Source: Part XXXI, `Arc.md:8071`. Task cards 102–121; 20 cards.

### Task 102: `implemented_not_verified`

- Definition: Define AST node types for compilation units, declarations, functions, types, blocks, statements, and expressions.
- Source: `Arc.md:8075`
- Status source: `docs/task-audit-1-770.json`

### Task 103: `implemented_not_verified`

- Definition: Define AST source-span storage and parent/child ownership rules.
- Source: `Arc.md:8076`
- Status source: `docs/task-audit-1-770.json`

### Task 104: `implemented_not_verified`

- Definition: Implement primary expressions: literals, names, and parenthesized expressions.
- Source: `Arc.md:8077`
- Status source: `docs/task-audit-1-770.json`

### Task 105: `implemented_not_verified`

- Definition: Implement unary expressions.
- Source: `Arc.md:8078`
- Status source: `docs/task-audit-1-770.json`

### Task 106: `implemented_not_verified`

- Definition: Implement binary expressions using the frozen precedence and associativity table.
- Source: `Arc.md:8079`
- Status source: `docs/task-audit-1-770.json`

### Task 107: `implemented_not_verified`

- Definition: Implement assignments and compound assignments.
- Source: `Arc.md:8080`
- Status source: `docs/task-audit-1-770.json`

### Task 108: `implemented_not_verified`

- Definition: Implement function calls and argument lists.
- Source: `Arc.md:8081`
- Status source: `docs/task-audit-1-770.json`

### Task 109: `implemented_not_verified`

- Definition: Implement variable and constant declarations.
- Source: `Arc.md:8082`
- Status source: `docs/task-audit-1-770.json`

### Task 110: `implemented_not_verified`

- Definition: Implement function declarations, parameters, and return annotations.
- Source: `Arc.md:8083`
- Status source: `docs/task-audit-1-770.json`

### Task 111: `implemented_not_verified`

- Definition: Implement blocks and expression/statement termination rules.
- Source: `Arc.md:8084`
- Status source: `docs/task-audit-1-770.json`

### Task 112: `implemented_not_verified`

- Definition: Implement `if`, `else if`, and `else` parsing, including nested conditionals.
- Source: `Arc.md:8085`
- Status source: `docs/task-audit-1-770.json`

### Task 113: `implemented_not_verified`

- Definition: Implement `switch`, `option`, and `default` parsing.
- Source: `Arc.md:8086`
- Status source: `docs/task-audit-1-770.json`

### Task 114: `implemented_not_verified`

- Definition: Implement `repeat` counting, `repeat each`, `while`, and `do while` parsing.
- Source: `Arc.md:8087`
- Status source: `docs/task-audit-1-770.json`

### Task 115: `implemented_not_verified`

- Definition: Implement `break`, `continue`, and `return` parsing.
- Source: `Arc.md:8088`
- Status source: `docs/task-audit-1-770.json`

### Task 116: `implemented_not_verified`

- Definition: Implement syntax error recovery at semicolons and block boundaries without infinite loops.
- Source: `Arc.md:8089`
- Status source: `docs/task-audit-1-770.json`

### Task 117: `implemented_not_verified`

- Definition: Implement AST pretty-print/debug output.
- Source: `Arc.md:8090`
- Status source: `docs/task-audit-1-770.json`

### Task 118: `partially_implemented`

- Definition: Add positive parser tests for every grammar production.
- Source: `Arc.md:8091`
- Status source: `docs/task-audit-1-770.json`

### Task 119: `partially_implemented`

- Definition: Add negative parser tests for missing semicolons, missing braces, malformed declarations, malformed calls, and malformed control flow.
- Source: `Arc.md:8092`
- Status source: `docs/task-audit-1-770.json`

### Task 120: `not_started`

- Definition: Add parser fuzzing and enforce recursion/depth limits for hostile source input.
- Source: `Arc.md:8093`
- Status source: `docs/task-audit-1-770.json`

### Task 121: `implemented_not_verified`

- Definition: Verify parser determinism and AST equivalence across repeated runs.
- Source: `Arc.md:8094`
- Status source: `docs/task-audit-1-770.json`

## Phase F — Diagnostics, formatter, and source tooling

Source: Part XXXI, `Arc.md:8100`. Task cards 122–132; 11 cards.

### Task 122: `implemented_not_verified`

- Definition: Define stable diagnostic codes for lexer and parser errors.
- Source: `Arc.md:8104`
- Status source: `docs/task-audit-1-770.json`

### Task 123: `implemented_not_verified`

- Definition: Render source snippets with line/column indicators and underline spans.
- Source: `Arc.md:8105`
- Status source: `docs/task-audit-1-770.json`

### Task 124: `not_started`

- Definition: Add hints and suggestions only when the compiler can justify them safely.
- Source: `Arc.md:8106`
- Status source: `docs/task-audit-1-770.json`

### Task 125: `not_started`

- Definition: Support terminal color with a plain-text fallback.
- Source: `Arc.md:8107`
- Status source: `docs/task-audit-1-770.json`

### Task 126: `verified`

- Definition: Support JSON diagnostics with file, range, code, severity, and message.
- Source: `Arc.md:8108`
- Status source: `docs/task-audit-1-770.json`

### Task 127: `implemented_not_verified`

- Definition: Implement a canonical formatter for whitespace, indentation, braces, and semicolon placement.
- Source: `Arc.md:8109`
- Status source: `docs/task-audit-1-770.json`

### Task 128: `implemented_not_verified`

- Definition: Ensure formatting preserves program semantics and does not silently alter string contents.
- Source: `Arc.md:8110`
- Status source: `docs/task-audit-1-770.json`

### Task 129: `implemented_not_verified`

- Definition: Add formatter idempotence tests: formatting an already formatted file changes nothing.
- Source: `Arc.md:8111`
- Status source: `docs/task-audit-1-770.json`

### Task 130: `implemented_not_verified`

- Definition: Add formatter round-trip tests: formatting and reparsing preserves the AST.
- Source: `Arc.md:8112`
- Status source: `docs/task-audit-1-770.json`

### Task 131: `implemented_not_verified`

- Definition: Add `arc fmt --check` and `arc fmt` commands.
- Source: `Arc.md:8113`
- Status source: `docs/task-audit-1-770.json`

### Task 132: `not_started`

- Definition: Add a diagnostic regression corpus and prevent message changes from hiding diagnostic categories.
- Source: `Arc.md:8114`
- Status source: `docs/task-audit-1-770.json`

## Phase G — Name resolution and semantic analysis

Source: Part XXXI, `Arc.md:8120`. Task cards 133–147; 15 cards.

### Task 133: `implemented_not_verified`

- Definition: Implement symbol tables and lexical scope stacks.
- Source: `Arc.md:8124`
- Status source: `docs/task-audit-1-770.json`

### Task 134: `partially_implemented`

- Definition: Implement module-level and function-level declaration registration.
- Source: `Arc.md:8125`
- Status source: `docs/task-audit-1-770.json`

### Task 135: `verified`

- Definition: Detect duplicate declarations in the same scope.
- Source: `Arc.md:8126`
- Status source: `docs/task-audit-1-770.json`

### Task 136: `verified`

- Definition: Detect unknown names and unknown functions.
- Source: `Arc.md:8127`
- Status source: `docs/task-audit-1-770.json`

### Task 137: `partially_implemented`

- Definition: Enforce declaration-before-use if that is the frozen language rule.
- Source: `Arc.md:8128`
- Status source: `docs/task-audit-1-770.json`

### Task 138: `implemented_not_verified`

- Definition: Enforce `var` mutability and `const` reassignment restrictions.
- Source: `Arc.md:8129`
- Status source: `docs/task-audit-1-770.json`

### Task 139: `implemented_not_verified`

- Definition: Implement parameter binding and argument-count checking.
- Source: `Arc.md:8130`
- Status source: `docs/task-audit-1-770.json`

### Task 140: `implemented_not_verified`

- Definition: Implement return-path analysis for non-unit functions.
- Source: `Arc.md:8131`
- Status source: `docs/task-audit-1-770.json`

### Task 141: `not_started`

- Definition: Implement definite initialization analysis for local variables.
- Source: `Arc.md:8132`
- Status source: `docs/task-audit-1-770.json`

### Task 142: `not_started`

- Definition: Implement unreachable-code warnings and invalid control-flow errors.
- Source: `Arc.md:8133`
- Status source: `docs/task-audit-1-770.json`

### Task 143: `implemented_not_verified`

- Definition: Validate `break` and `continue` only inside loop contexts; reject them when used merely to terminate a switch or switch option.
- Source: `Arc.md:8134`
- Status source: `docs/task-audit-1-770.json`

### Task 144: `implemented_not_verified`

- Definition: Validate `return` only inside function bodies and match the declared return type.
- Source: `Arc.md:8135`
- Status source: `docs/task-audit-1-770.json`

### Task 145: `implemented_not_verified`

- Definition: Validate switch options, duplicates, default count, and option value compatibility.
- Source: `Arc.md:8136`
- Status source: `docs/task-audit-1-770.json`

### Task 146: `partially_implemented`

- Definition: Add semantic positive and negative fixtures for every rule.
- Source: `Arc.md:8137`
- Status source: `docs/task-audit-1-770.json`

### Task 147: `not_started`

- Definition: Add property-based tests for scope and symbol-table invariants.
- Source: `Arc.md:8138`
- Status source: `docs/task-audit-1-770.json`

## Phase H — Implement the Arc 0.1 type checker

Source: Part XXXI, `Arc.md:8144`. Task cards 148–163; 16 cards.

### Task 148: `implemented_not_verified`

- Definition: Define canonical internal representations for every primitive type.
- Source: `Arc.md:8148`
- Status source: `docs/task-audit-1-770.json`

### Task 149: `implemented_not_verified`

- Definition: Implement type equality and compatibility rules.
- Source: `Arc.md:8149`
- Status source: `docs/task-audit-1-770.json`

### Task 150: `implemented_not_verified`

- Definition: Implement type inference for local initializers only where specified.
- Source: `Arc.md:8150`
- Status source: `docs/task-audit-1-770.json`

### Task 151: `implemented_not_verified`

- Definition: Implement explicit type annotation checking.
- Source: `Arc.md:8151`
- Status source: `docs/task-audit-1-770.json`

### Task 152: `implemented_not_verified`

- Definition: Implement arithmetic operator typing.
- Source: `Arc.md:8152`
- Status source: `docs/task-audit-1-770.json`

### Task 153: `implemented_not_verified`

- Definition: Implement comparison and equality typing.
- Source: `Arc.md:8153`
- Status source: `docs/task-audit-1-770.json`

### Task 154: `implemented_not_verified`

- Definition: Implement logical operator typing; conditions must be `bool` unless the specification explicitly states otherwise.
- Source: `Arc.md:8154`
- Status source: `docs/task-audit-1-770.json`

### Task 155: `implemented_not_verified`

- Definition: Implement assignment and compound-assignment type checking.
- Source: `Arc.md:8155`
- Status source: `docs/task-audit-1-770.json`

### Task 156: `implemented_not_verified`

- Definition: Implement function parameter and return type checking.
- Source: `Arc.md:8156`
- Status source: `docs/task-audit-1-770.json`

### Task 157: `deferred`

- Definition: Implement call argument validation and overload resolution only if 0.1 includes overloading.
- Source: `Arc.md:8157`
- Status source: `docs/task-audit-1-770.json`

### Task 158: `implemented_not_verified`

- Definition: Implement numeric conversion rules and reject implicit narrowing unless expressly allowed.
- Source: `Arc.md:8158`
- Status source: `docs/task-audit-1-770.json`

### Task 159: `not_started`

- Definition: Implement integer literal range validation.
- Source: `Arc.md:8159`
- Status source: `docs/task-audit-1-770.json`

### Task 160: `implemented_not_verified`

- Definition: Implement string concatenation/interpolation type rules if supported in 0.1.
- Source: `Arc.md:8160`
- Status source: `docs/task-audit-1-770.json`

### Task 161: `partially_implemented`

- Definition: Implement a typed AST or equivalent typed semantic IR.
- Source: `Arc.md:8161`
- Status source: `docs/task-audit-1-770.json`

### Task 162: `partially_implemented`

- Definition: Add compile-pass and compile-fail type fixtures for all rules.
- Source: `Arc.md:8162`
- Status source: `docs/task-audit-1-770.json`

### Task 163: `partially_implemented`

- Definition: Add tests ensuring rejected programs never reach native code generation.
- Source: `Arc.md:8163`
- Status source: `docs/task-audit-1-770.json`

## Phase I — Build the reference evaluator

Source: Part XXXI, `Arc.md:8169`. Task cards 164–175; 12 cards.

### Task 164: `implemented_not_verified`

- Definition: Define a reference execution model for Arc 0.1.
- Source: `Arc.md:8173`
- Status source: `docs/task-audit-1-770.json`

### Task 165: `implemented_not_verified`

- Definition: Implement runtime values for each primitive type.
- Source: `Arc.md:8174`
- Status source: `docs/task-audit-1-770.json`

### Task 166: `implemented_not_verified`

- Definition: Implement expression evaluation and exact evaluation order.
- Source: `Arc.md:8175`
- Status source: `docs/task-audit-1-770.json`

### Task 167: `implemented_not_verified`

- Definition: Implement variable environments and nested scopes.
- Source: `Arc.md:8176`
- Status source: `docs/task-audit-1-770.json`

### Task 168: `implemented_not_verified`

- Definition: Implement functions, parameters, calls, and returns.
- Source: `Arc.md:8177`
- Status source: `docs/task-audit-1-770.json`

### Task 169: `implemented_not_verified`

- Definition: Implement conditional and switch execution.
- Source: `Arc.md:8178`
- Status source: `docs/task-audit-1-770.json`

### Task 170: `implemented_not_verified`

- Definition: Implement loop execution and break/continue behavior.
- Source: `Arc.md:8179`
- Status source: `docs/task-audit-1-770.json`

### Task 171: `implemented_not_verified`

- Definition: Implement output capture for automated tests.
- Source: `Arc.md:8180`
- Status source: `docs/task-audit-1-770.json`

### Task 172: `partially_implemented`

- Definition: Implement runtime error values for defined failure cases.
- Source: `Arc.md:8181`
- Status source: `docs/task-audit-1-770.json`

### Task 173: `verified`

- Definition: Add a step limit and recursion-depth limit for test safety.
- Source: `Arc.md:8182`
- Status source: `docs/task-audit-1-770.json`

### Task 174: `partially_implemented`

- Definition: Compare evaluator results against hand-authored expected results for the full small-program corpus.
- Source: `Arc.md:8183`
- Status source: `docs/task-audit-1-770.json`

### Task 175: `verified`

- Definition: Use the evaluator as a semantic reference for later native backend tests; do not ship it as the required production runtime unless that becomes an explicit product decision.
- Source: `Arc.md:8184`
- Status source: `docs/task-audit-1-770.json`

## Phase J — Design Arc IR and the verified lowering pipeline

Source: Part XXXI, `Arc.md:8190`. Task cards 176–190; 15 cards.

### Task 176: `implemented_not_verified`

- Definition: Define the initial typed Arc IR and its versioning policy.
- Source: `Arc.md:8194`
- Status source: `docs/task-audit-1-770.json`

### Task 177: `implemented_not_verified`

- Definition: Define basic blocks, terminators, values, instructions, and control-flow edges.
- Source: `Arc.md:8195`
- Status source: `docs/task-audit-1-770.json`

### Task 178: `implemented_not_verified`

- Definition: Define function signatures, calling convention metadata, and global data representation.
- Source: `Arc.md:8196`
- Status source: `docs/task-audit-1-770.json`

### Task 179: `implemented_not_verified`

- Definition: Define local variable lowering and storage decisions.
- Source: `Arc.md:8197`
- Status source: `docs/task-audit-1-770.json`

### Task 180: `implemented_not_verified`

- Definition: Lower arithmetic and logical expressions into IR.
- Source: `Arc.md:8198`
- Status source: `docs/task-audit-1-770.json`

### Task 181: `partially_implemented`

- Definition: Lower branches, switch, and loops into control-flow graphs.
- Source: `Arc.md:8199`
- Status source: `docs/task-audit-1-770.json`

### Task 182: `implemented_not_verified`

- Definition: Lower function calls, returns, and parameters.
- Source: `Arc.md:8200`
- Status source: `docs/task-audit-1-770.json`

### Task 183: `implemented_not_verified`

- Definition: Define explicit conversion and overflow operations in IR.
- Source: `Arc.md:8201`
- Status source: `docs/task-audit-1-770.json`

### Task 184: `not_started`

- Definition: Define runtime checks and trap operations.
- Source: `Arc.md:8202`
- Status source: `docs/task-audit-1-770.json`

### Task 185: `partially_implemented`

- Definition: Implement an IR verifier for operand types, block terminators, control-flow edges, dominance requirements where applicable, and function signatures.
- Source: `Arc.md:8203`
- Status source: `docs/task-audit-1-770.json`

### Task 186: `verified`

- Definition: Implement readable IR dumps for debugging.
- Source: `Arc.md:8204`
- Status source: `docs/task-audit-1-770.json`

### Task 187: `partially_implemented`

- Definition: Add golden IR tests for representative Arc programs.
- Source: `Arc.md:8205`
- Status source: `docs/task-audit-1-770.json`

### Task 188: `verified`

- Definition: Add verifier negative tests using deliberately malformed IR.
- Source: `Arc.md:8206`
- Status source: `docs/task-audit-1-770.json`

### Task 189: `not_started`

- Definition: Define pass interfaces so optimization passes cannot mutate unverified IR silently.
- Source: `Arc.md:8207`
- Status source: `docs/task-audit-1-770.json`

### Task 190: `implemented_not_verified`

- Definition: Implement a no-optimization lowering pipeline first; optimize only after correctness tests pass.
- Source: `Arc.md:8208`
- Status source: `docs/task-audit-1-770.json`

## Phase K — Build the first native backend and executable

Source: Part XXXI, `Arc.md:8214`. Task cards 191–208; 18 cards.

### Task 191: `implemented_not_verified`

- Definition: Freeze the x86-64 Linux target triple, ELF output, and System V AMD64 ABI assumptions.
- Source: `Arc.md:8218`
- Status source: `docs/task-audit-1-770.json`

### Task 192: `blocked`

- Definition: Document register use, stack alignment, argument passing, return values, callee/caller-saved registers, and symbol naming.
- Source: `Arc.md:8219`
- Status source: `docs/task-audit-1-770.json`

### Task 193: `blocked`

- Definition: Implement target data layout and primitive type sizes/alignments.
- Source: `Arc.md:8220`
- Status source: `docs/task-audit-1-770.json`

### Task 194: `blocked`

- Definition: Implement instruction selection for integer arithmetic and comparisons.
- Source: `Arc.md:8221`
- Status source: `docs/task-audit-1-770.json`

### Task 195: `blocked`

- Definition: Implement boolean operations and conditional branches.
- Source: `Arc.md:8222`
- Status source: `docs/task-audit-1-770.json`

### Task 196: `blocked`

- Definition: Implement function prologues, epilogues, calls, and returns.
- Source: `Arc.md:8223`
- Status source: `docs/task-audit-1-770.json`

### Task 197: `blocked`

- Definition: Implement stack slots and basic register allocation; start with a simple correct allocator.
- Source: `Arc.md:8224`
- Status source: `docs/task-audit-1-770.json`

### Task 198: `blocked`

- Definition: Implement global/string constant storage.
- Source: `Arc.md:8225`
- Status source: `docs/task-audit-1-770.json`

### Task 199: `blocked`

- Definition: Emit assembly or object code using the Arc-owned backend; temporary assembler/linker use is permitted during bootstrap and must be documented.
- Source: `Arc.md:8226`
- Status source: `docs/task-audit-1-770.json`

### Task 200: `blocked`

- Definition: Implement object-file and executable linking for the first target.
- Source: `Arc.md:8227`
- Status source: `docs/task-audit-1-770.json`

### Task 201: `blocked`

- Definition: Implement native startup and the `main` entry-point bridge.
- Source: `Arc.md:8228`
- Status source: `docs/task-audit-1-770.json`

### Task 202: `blocked`

- Definition: Implement process exit-code propagation.
- Source: `Arc.md:8229`
- Status source: `docs/task-audit-1-770.json`

### Task 203: `blocked`

- Definition: Implement the minimal output path required by `print`.
- Source: `Arc.md:8230`
- Status source: `docs/task-audit-1-770.json`

### Task 204: `blocked`

- Definition: Compile and run `Hello.Arc` from a clean checkout.
- Source: `Arc.md:8231`
- Status source: `docs/task-audit-1-770.json`

### Task 205: `blocked`

- Definition: Compare native program results with the reference evaluator for the test corpus.
- Source: `Arc.md:8232`
- Status source: `docs/task-audit-1-770.json`

### Task 206: `blocked`

- Definition: Inspect generated binaries and verify correct architecture, symbols, relocations, and entry behavior.
- Source: `Arc.md:8233`
- Status source: `docs/task-audit-1-770.json`

### Task 207: `blocked`

- Definition: Add compile-fail, link-fail, and runtime-fail tests.
- Source: `Arc.md:8234`
- Status source: `docs/task-audit-1-770.json`

### Task 208: `blocked`

- Definition: Add deterministic code-generation tests where deterministic output is part of the build contract.
- Source: `Arc.md:8235`
- Status source: `docs/task-audit-1-770.json`

## Phase L — Runtime, memory safety, and execution guarantees

Source: Part XXXI, `Arc.md:8241`. Task cards 209–225; 17 cards.

### Task 209: `not_started`

- Definition: Define runtime startup/shutdown and platform abstraction interfaces.
- Source: `Arc.md:8245`
- Status source: `docs/task-audit-1-770.json`

### Task 210: `not_started`

- Definition: Implement panic/trap reporting and controlled process termination.
- Source: `Arc.md:8246`
- Status source: `docs/task-audit-1-770.json`

### Task 211: `not_started`

- Definition: Define the initial memory model and ownership rules for Arc 0.1/0.2.
- Source: `Arc.md:8247`
- Status source: `docs/task-audit-1-770.json`

### Task 212: `not_started`

- Definition: Implement safe stack allocation for local values.
- Source: `Arc.md:8248`
- Status source: `docs/task-audit-1-770.json`

### Task 213: `not_started`

- Definition: Define heap allocation API and allocator ownership.
- Source: `Arc.md:8249`
- Status source: `docs/task-audit-1-770.json`

### Task 214: `not_started`

- Definition: Implement a minimal allocator or a clearly documented system allocator boundary for the initial host.
- Source: `Arc.md:8250`
- Status source: `docs/task-audit-1-770.json`

### Task 215: `not_started`

- Definition: Define object lifetime and destruction order.
- Source: `Arc.md:8251`
- Status source: `docs/task-audit-1-770.json`

### Task 216: `not_started`

- Definition: Design the ownership/borrowing checker and aliasing rules before exposing references broadly.
- Source: `Arc.md:8252`
- Status source: `docs/task-audit-1-770.json`

### Task 217: `not_started`

- Definition: Implement immutable borrows and mutable exclusive borrows in a gated language edition.
- Source: `Arc.md:8253`
- Status source: `docs/task-audit-1-770.json`

### Task 218: `not_started`

- Definition: Implement lifetime/region analysis and reject dangling references.
- Source: `Arc.md:8254`
- Status source: `docs/task-audit-1-770.json`

### Task 219: `not_started`

- Definition: Implement deterministic destruction and resource cleanup.
- Source: `Arc.md:8255`
- Status source: `docs/task-audit-1-770.json`

### Task 220: `not_started`

- Definition: Implement bounds checks for arrays/slices where applicable.
- Source: `Arc.md:8256`
- Status source: `docs/task-audit-1-770.json`

### Task 221: `not_started`

- Definition: Implement integer overflow checks or documented wrapping operations.
- Source: `Arc.md:8257`
- Status source: `docs/task-audit-1-770.json`

### Task 222: `not_started`

- Definition: Add memory safety tests: use-after-free, double free, invalid borrow, dangling reference, out-of-bounds access, and aliasing violations.
- Source: `Arc.md:8258`
- Status source: `docs/task-audit-1-770.json`

### Task 223: `not_started`

- Definition: Add runtime sanitizer/debug modes for development builds.
- Source: `Arc.md:8259`
- Status source: `docs/task-audit-1-770.json`

### Task 224: `not_started`

- Definition: Audit every `unsafe` or raw-pointer boundary and require a documented safety invariant.
- Source: `Arc.md:8260`
- Status source: `docs/task-audit-1-770.json`

### Task 225: `not_started`

- Definition: Publish what Arc guarantees statically, what it checks dynamically, and what remains unsafe.
- Source: `Arc.md:8261`
- Status source: `docs/task-audit-1-770.json`

## Phase M — Core standard library, complete method catalogue, and I/O

Source: Part XXXI, `Arc.md:8267`. Task cards 226–240; 15 cards.

### Task 226: `not_started`

- Definition: Define `Arc.Core` public API naming, versioning, error conventions, and compatibility rules.
- Source: `Arc.md:8271`
- Status source: `docs/task-audit-1-770.json`

### Task 227: `not_started`

- Definition: Implement core primitive utilities and conversions.
- Source: `Arc.md:8272`
- Status source: `docs/task-audit-1-770.json`

### Task 228: `not_started`

- Definition: Implement `Arc.Text` string operations, Unicode-safe traversal, formatting, splitting, searching, and replacement.
- Source: `Arc.md:8273`
- Status source: `docs/task-audit-1-770.json`

### Task 229: `not_started`

- Definition: Implement `Arc.Collections` dynamic arrays/lists, slices, maps, sets, tuples, and iterators in staged editions.
- Source: `Arc.md:8274`
- Status source: `docs/task-audit-1-770.json`

### Task 230: `not_started`

- Definition: Implement collection methods: `add`, `insert`, `remove`, `clear`, `contains`, `count`, `first`, `last`, `map`, `filter`, `reduce`, `sort`, and `find` with exact behavior.
- Source: `Arc.md:8275`
- Status source: `docs/task-audit-1-770.json`

### Task 231: `not_started`

- Definition: Implement `Arc.Math` integer, floating-point, rounding, range, statistics, and mathematical functions.
- Source: `Arc.md:8276`
- Status source: `docs/task-audit-1-770.json`

### Task 232: `not_started`

- Definition: Implement `Arc.IO` terminal output/input, streams, buffering, and error handling.
- Source: `Arc.md:8277`
- Status source: `docs/task-audit-1-770.json`

### Task 233: `not_started`

- Definition: Implement `Arc.Files` file open/read/write/append/copy/move/delete and path operations.
- Source: `Arc.md:8278`
- Status source: `docs/task-audit-1-770.json`

### Task 234: `not_started`

- Definition: Implement safe resource scopes for files and other closeable resources.
- Source: `Arc.md:8279`
- Status source: `docs/task-audit-1-770.json`

### Task 235: `not_started`

- Definition: Implement `Arc.Time` clocks, dates, durations, calendars, and time-zone-aware APIs.
- Source: `Arc.md:8280`
- Status source: `docs/task-audit-1-770.json`

### Task 236: `not_started`

- Definition: Implement `Arc.Serialization` JSON, CSV, and binary serialization with schema and error handling.
- Source: `Arc.md:8281`
- Status source: `docs/task-audit-1-770.json`

### Task 237: `not_started`

- Definition: Implement `Arc.Logging` structured logs, levels, fields, sinks, rotation, and filtering.
- Source: `Arc.md:8282`
- Status source: `docs/task-audit-1-770.json`

### Task 238: `not_started`

- Definition: Implement `Arc.Process` process creation, exit status, environment access, and signals where supported.
- Source: `Arc.md:8283`
- Status source: `docs/task-audit-1-770.json`

### Task 239: `not_started`

- Definition: Document every method's signature, ownership, errors, complexity, allocation, thread-safety, and target availability.
- Source: `Arc.md:8284`
- Status source: `docs/task-audit-1-770.json`

### Task 240: `not_started`

- Definition: Add unit, property-based, fuzz, and cross-platform tests for every stable standard-library module.
- Source: `Arc.md:8285`
- Status source: `docs/task-audit-1-770.json`

## Phase N — Imports, modules, project manifests, and build system

Source: Part XXXI, `Arc.md:8291`. Task cards 241–256; 16 cards.

### Task 241: `not_started`

- Definition: Freeze import syntax, module naming, module visibility, and import cycle rules.
- Source: `Arc.md:8295`
- Status source: `docs/task-audit-1-770.json`

### Task 242: `not_started`

- Definition: Implement `import Arc.Math;` and local module imports.
- Source: `Arc.md:8296`
- Status source: `docs/task-audit-1-770.json`

### Task 243: `not_started`

- Definition: Implement `export` visibility and private-by-default or explicitly chosen visibility rules.
- Source: `Arc.md:8297`
- Status source: `docs/task-audit-1-770.json`

### Task 244: `not_started`

- Definition: Implement module discovery and source file resolution.
- Source: `Arc.md:8298`
- Status source: `docs/task-audit-1-770.json`

### Task 245: `not_started`

- Definition: Implement dependency graph construction and cycle diagnostics.
- Source: `Arc.md:8299`
- Status source: `docs/task-audit-1-770.json`

### Task 246: `not_started`

- Definition: Implement compilation-unit caching and invalidation.
- Source: `Arc.md:8300`
- Status source: `docs/task-audit-1-770.json`

### Task 247: `not_started`

- Definition: Define `Arc.project` manifest schema and validate unknown/missing fields.
- Source: `Arc.md:8301`
- Status source: `docs/task-audit-1-770.json`

### Task 248: `not_started`

- Definition: Implement project creation with `arc new ProjectName`.
- Source: `Arc.md:8302`
- Status source: `docs/task-audit-1-770.json`

### Task 249: `not_started`

- Definition: Implement `arc check`, `arc build`, `arc run`, `arc test`, and `arc clean` for projects.
- Source: `Arc.md:8303`
- Status source: `docs/task-audit-1-770.json`

### Task 250: `not_started`

- Definition: Implement build profiles such as debug, release, size, and speed with frozen semantics.
- Source: `Arc.md:8304`
- Status source: `docs/task-audit-1-770.json`

### Task 251: `not_started`

- Definition: Implement target selection and output directory conventions.
- Source: `Arc.md:8305`
- Status source: `docs/task-audit-1-770.json`

### Task 252: `not_started`

- Definition: Implement lockfiles and deterministic dependency/build inputs before remote package installation.
- Source: `Arc.md:8306`
- Status source: `docs/task-audit-1-770.json`

### Task 253: `not_started`

- Definition: Implement incremental builds based on content hashes and dependency changes.
- Source: `Arc.md:8307`
- Status source: `docs/task-audit-1-770.json`

### Task 254: `not_started`

- Definition: Implement parallel compilation only after deterministic single-thread builds pass.
- Source: `Arc.md:8308`
- Status source: `docs/task-audit-1-770.json`

### Task 255: `not_started`

- Definition: Implement reproducibility checks from clean environments.
- Source: `Arc.md:8309`
- Status source: `docs/task-audit-1-770.json`

### Task 256: `not_started`

- Definition: Add example multi-module projects and import-cycle tests.
- Source: `Arc.md:8310`
- Status source: `docs/task-audit-1-770.json`

## Phase O — Testing, debugging, profiling, and developer productivity

Source: Part XXXI, `Arc.md:8316`. Task cards 257–273; 17 cards.

### Task 257: `not_started`

- Definition: Implement `arc test` with test discovery, filtering, reporting, and exit codes.
- Source: `Arc.md:8320`
- Status source: `docs/task-audit-1-770.json`

### Task 258: `not_started`

- Definition: Implement unit test APIs and assertions.
- Source: `Arc.md:8321`
- Status source: `docs/task-audit-1-770.json`

### Task 259: `not_started`

- Definition: Implement integration and end-to-end test project conventions.
- Source: `Arc.md:8322`
- Status source: `docs/task-audit-1-770.json`

### Task 260: `not_started`

- Definition: Implement property-based test generation and shrinking.
- Source: `Arc.md:8323`
- Status source: `docs/task-audit-1-770.json`

### Task 261: `not_started`

- Definition: Implement fuzz-test targets for parser, compiler, runtime, and libraries.
- Source: `Arc.md:8324`
- Status source: `docs/task-audit-1-770.json`

### Task 262: `not_started`

- Definition: Implement benchmark definitions and stable benchmark reporting.
- Source: `Arc.md:8325`
- Status source: `docs/task-audit-1-770.json`

### Task 263: `not_started`

- Definition: Implement source maps and debug information in native binaries.
- Source: `Arc.md:8326`
- Status source: `docs/task-audit-1-770.json`

### Task 264: `not_started`

- Definition: Implement debugger hooks and a machine-readable debug protocol.
- Source: `Arc.md:8327`
- Status source: `docs/task-audit-1-770.json`

### Task 265: `not_started`

- Definition: Implement breakpoints, stepping, variable inspection, stack traces, and thread inspection.
- Source: `Arc.md:8328`
- Status source: `docs/task-audit-1-770.json`

### Task 266: `not_started`

- Definition: Implement `arc profile` with CPU and allocation profiling where supported.
- Source: `Arc.md:8329`
- Status source: `docs/task-audit-1-770.json`

### Task 267: `not_started`

- Definition: Implement `arc trace` for structured execution and event tracing.
- Source: `Arc.md:8330`
- Status source: `docs/task-audit-1-770.json`

### Task 268: `not_started`

- Definition: Implement `arc inspect` for AST, IR, object files, symbols, and package metadata.
- Source: `Arc.md:8331`
- Status source: `docs/task-audit-1-770.json`

### Task 269: `not_started`

- Definition: Implement `arc lint` for correctness, style, suspicious code, and configured policies.
- Source: `Arc.md:8332`
- Status source: `docs/task-audit-1-770.json`

### Task 270: `not_started`

- Definition: Implement `arc doc` and API documentation generation from source comments and signatures.
- Source: `Arc.md:8333`
- Status source: `docs/task-audit-1-770.json`

### Task 271: `not_started`

- Definition: Implement `arc doctor` for environment, toolchain, SDK, and configuration diagnostics.
- Source: `Arc.md:8334`
- Status source: `docs/task-audit-1-770.json`

### Task 272: `not_started`

- Definition: Implement stable machine-readable output for all developer tools.
- Source: `Arc.md:8335`
- Status source: `docs/task-audit-1-770.json`

### Task 273: `not_started`

- Definition: Add regression tests for every fixed bug and keep a published known-issues list.
- Source: `Arc.md:8336`
- Status source: `docs/task-audit-1-770.json`

## Phase P — Pacman, package format, registry, and ecosystem trust

Source: Part XXXI, `Arc.md:8342`. Task cards 274–291; 18 cards.

### Task 274: `not_started`

- Definition: Define the Arc package file format and package metadata schema.
- Source: `Arc.md:8346`
- Status source: `docs/task-audit-1-770.json`

### Task 275: `not_started`

- Definition: Define package identity, version rules, namespacing, ownership, and transfer rules.
- Source: `Arc.md:8347`
- Status source: `docs/task-audit-1-770.json`

### Task 276: `not_started`

- Definition: Define semantic versioning compatibility policy and dependency constraints.
- Source: `Arc.md:8348`
- Status source: `docs/task-audit-1-770.json`

### Task 277: `not_started`

- Definition: Implement local path dependencies and local package caching first.
- Source: `Arc.md:8349`
- Status source: `docs/task-audit-1-770.json`

### Task 278: `not_started`

- Definition: Implement `pacman add`, `install`, `remove`, `update`, `list`, `search`, `info`, `verify`, and `publish` commands.
- Source: `Arc.md:8350`
- Status source: `docs/task-audit-1-770.json`

### Task 279: `not_started`

- Definition: Generate and verify `pacman.lock` deterministically.
- Source: `Arc.md:8351`
- Status source: `docs/task-audit-1-770.json`

### Task 280: `not_started`

- Definition: Implement dependency graph resolution with conflict reporting.
- Source: `Arc.md:8352`
- Status source: `docs/task-audit-1-770.json`

### Task 281: `not_started`

- Definition: Implement package download retries, cache integrity, and safe extraction.
- Source: `Arc.md:8353`
- Status source: `docs/task-audit-1-770.json`

### Task 282: `not_started`

- Definition: Implement package signing and publisher identity verification.
- Source: `Arc.md:8354`
- Status source: `docs/task-audit-1-770.json`

### Task 283: `not_started`

- Definition: Implement trusted signing-key rotation, revocation, and recovery policy.
- Source: `Arc.md:8355`
- Status source: `docs/task-audit-1-770.json`

### Task 284: `not_started`

- Definition: Implement package checksum verification and registry TLS validation.
- Source: `Arc.md:8356`
- Status source: `docs/task-audit-1-770.json`

### Task 285: `not_started`

- Definition: Implement vulnerability reporting and dependency audit commands.
- Source: `Arc.md:8357`
- Status source: `docs/task-audit-1-770.json`

### Task 286: `not_started`

- Definition: Implement package permission/capability manifests and review prompts.
- Source: `Arc.md:8358`
- Status source: `docs/task-audit-1-770.json`

### Task 287: `not_started`

- Definition: Implement private registries and offline package installation.
- Source: `Arc.md:8359`
- Status source: `docs/task-audit-1-770.json`

### Task 288: `not_started`

- Definition: Implement registry API, search, package pages, ownership verification, and abuse reporting.
- Source: `Arc.md:8360`
- Status source: `docs/task-audit-1-770.json`

### Task 289: `not_started`

- Definition: Implement publishing checks for malware, secrets, invalid metadata, and unsupported binaries.
- Source: `Arc.md:8361`
- Status source: `docs/task-audit-1-770.json`

### Task 290: `not_started`

- Definition: Add registry backup, disaster recovery, rate limits, and package takedown process.
- Source: `Arc.md:8362`
- Status source: `docs/task-audit-1-770.json`

### Task 291: `not_started`

- Definition: Test malicious archives, path traversal, dependency confusion, compromised signatures, and rollback attacks.
- Source: `Arc.md:8363`
- Status source: `docs/task-audit-1-770.json`

## Phase Q — VS Code extension and editor ecosystem

Source: Part XXXI, `Arc.md:8369`. Task cards 292–305; 14 cards.

### Task 292: `not_started`

- Definition: Define the Arc language-server protocol contract and capabilities.
- Source: `Arc.md:8373`
- Status source: `docs/task-audit-1-770.json`

### Task 293: `not_started`

- Definition: Implement the language server using Arc where practical after the core compiler/runtime is stable; keep any editor-specific client adapter thin.
- Source: `Arc.md:8374`
- Status source: `docs/task-audit-1-770.json`

### Task 294: `not_started`

- Definition: Implement syntax highlighting from the canonical grammar.
- Source: `Arc.md:8375`
- Status source: `docs/task-audit-1-770.json`

### Task 295: `not_started`

- Definition: Implement diagnostics, code ranges, and error explanations.
- Source: `Arc.md:8376`
- Status source: `docs/task-audit-1-770.json`

### Task 296: `not_started`

- Definition: Implement autocomplete and completion from symbols, types, imports, and standard-library metadata.
- Source: `Arc.md:8377`
- Status source: `docs/task-audit-1-770.json`

### Task 297: `not_started`

- Definition: Implement hover documentation and type information.
- Source: `Arc.md:8378`
- Status source: `docs/task-audit-1-770.json`

### Task 298: `not_started`

- Definition: Implement go-to-definition, find references, rename, and document symbols.
- Source: `Arc.md:8379`
- Status source: `docs/task-audit-1-770.json`

### Task 299: `not_started`

- Definition: Implement automatic imports and safe quick fixes.
- Source: `Arc.md:8380`
- Status source: `docs/task-audit-1-770.json`

### Task 300: `not_started`

- Definition: Implement formatting and format-on-save integration.
- Source: `Arc.md:8381`
- Status source: `docs/task-audit-1-770.json`

### Task 301: `not_started`

- Definition: Implement project-aware configuration and target selection.
- Source: `Arc.md:8382`
- Status source: `docs/task-audit-1-770.json`

### Task 302: `not_started`

- Definition: Implement debugger integration and launch configurations.
- Source: `Arc.md:8383`
- Status source: `docs/task-audit-1-770.json`

### Task 303: `not_started`

- Definition: Implement test discovery and test explorer support.
- Source: `Arc.md:8384`
- Status source: `docs/task-audit-1-770.json`

### Task 304: `not_started`

- Definition: Package, sign, publish, update, and support the VS Code extension.
- Source: `Arc.md:8385`
- Status source: `docs/task-audit-1-770.json`

### Task 305: `not_started`

- Definition: Verify that `arc build` and other CLI tools work without VS Code installed.
- Source: `Arc.md:8386`
- Status source: `docs/task-audit-1-770.json`

## Phase R — Advanced language features, introduced by edition

Source: Part XXXI, `Arc.md:8392`. Task cards 306–324; 19 cards.

### Task 306: `not_started`

- Definition: Add arrays, slices, tuples, maps, sets, and collection literals beyond the 0.1 subset.
- Source: `Arc.md:8396`
- Status source: `docs/task-audit-1-770.json`

### Task 307: `not_started`

- Definition: Add structs and records with exact construction, copying, equality, and layout rules.
- Source: `Arc.md:8397`
- Status source: `docs/task-audit-1-770.json`

### Task 308: `not_started`

- Definition: Add enums and tagged unions with exhaustive structured pattern selection.
- Source: `Arc.md:8398`
- Status source: `docs/task-audit-1-770.json`

### Task 309: `not_started`

- Definition: Add classes, constructors, methods, properties, and access modifiers.
- Source: `Arc.md:8399`
- Status source: `docs/task-audit-1-770.json`

### Task 310: `not_started`

- Definition: Add interfaces/protocols and implementation checking.
- Source: `Arc.md:8400`
- Status source: `docs/task-audit-1-770.json`

### Task 311: `not_started`

- Definition: Add inheritance only if the object model and dispatch costs are explicitly justified; define composition as the default recommendation.
- Source: `Arc.md:8401`
- Status source: `docs/task-audit-1-770.json`

### Task 312: `not_started`

- Definition: Add generics, type constraints, monomorphization or another documented implementation model, and variance rules.
- Source: `Arc.md:8402`
- Status source: `docs/task-audit-1-770.json`

### Task 313: `not_started`

- Definition: Add closures, lambdas, captures, and capture ownership rules.
- Source: `Arc.md:8403`
- Status source: `docs/task-audit-1-770.json`

### Task 314: `not_started`

- Definition: Add iterators, generators, `yield`, and lazy sequences.
- Source: `Arc.md:8404`
- Status source: `docs/task-audit-1-770.json`

### Task 315: `not_started`

- Definition: Add exceptions or a Result-based error model; define interoperability between them if both exist.
- Source: `Arc.md:8405`
- Status source: `docs/task-audit-1-770.json`

### Task 316: `not_started`

- Definition: Add optional/null types and safe access without implicit null unsafety.
- Source: `Arc.md:8406`
- Status source: `docs/task-audit-1-770.json`

### Task 317: `not_started`

- Definition: Add macros or compile-time metaprogramming only after a secure expansion model and diagnostic model exist.
- Source: `Arc.md:8407`
- Status source: `docs/task-audit-1-770.json`

### Task 318: `not_started`

- Definition: Add reflection only with clear limits and performance/security guarantees.
- Source: `Arc.md:8408`
- Status source: `docs/task-audit-1-770.json`

### Task 319: `not_started`

- Definition: Add annotations/attributes and define whether they are compile-time metadata, runtime metadata, or both.
- Source: `Arc.md:8409`
- Status source: `docs/task-audit-1-770.json`

### Task 320: `not_started`

- Definition: Add operator customization only with strict precedence and overload rules.
- Source: `Arc.md:8410`
- Status source: `docs/task-audit-1-770.json`

### Task 321: `not_started`

- Definition: Add compile-time evaluation and conditional compilation with resource limits.
- Source: `Arc.md:8411`
- Status source: `docs/task-audit-1-770.json`

### Task 322: `not_started`

- Definition: Add contracts, invariants, and effect/capability declarations.
- Source: `Arc.md:8412`
- Status source: `docs/task-audit-1-770.json`

### Task 323: `not_started`

- Definition: Add FFI and unsafe features behind explicit boundaries and audited declarations.
- Source: `Arc.md:8413`
- Status source: `docs/task-audit-1-770.json`

### Task 324: `not_started`

- Definition: Add language edition migration tooling and compatibility tests for every new edition.
- Source: `Arc.md:8414`
- Status source: `docs/task-audit-1-770.json`

## Phase S — Advanced memory, concurrency, and low-level systems capabilities

Source: Part XXXI, `Arc.md:8420`. Task cards 325–340; 16 cards.

### Task 325: `not_started`

- Definition: Complete ownership, borrowing, lifetimes, pinning, and aliasing diagnostics.
- Source: `Arc.md:8424`
- Status source: `docs/task-audit-1-770.json`

### Task 326: `not_started`

- Definition: Implement arenas, pools, region allocators, and custom allocators with explicit ownership.
- Source: `Arc.md:8425`
- Status source: `docs/task-audit-1-770.json`

### Task 327: `not_started`

- Definition: Implement zero-copy buffers and memory-mapped files with lifetime-safe APIs.
- Source: `Arc.md:8426`
- Status source: `docs/task-audit-1-770.json`

### Task 328: `not_started`

- Definition: Implement atomics and define their memory-order model.
- Source: `Arc.md:8427`
- Status source: `docs/task-audit-1-770.json`

### Task 329: `not_started`

- Definition: Implement threads and a stable thread API.
- Source: `Arc.md:8428`
- Status source: `docs/task-audit-1-770.json`

### Task 330: `not_started`

- Definition: Implement structured concurrency and task scopes.
- Source: `Arc.md:8429`
- Status source: `docs/task-audit-1-770.json`

### Task 331: `not_started`

- Definition: Implement async/await and define cancellation behavior.
- Source: `Arc.md:8430`
- Status source: `docs/task-audit-1-770.json`

### Task 332: `not_started`

- Definition: Implement channels, mutexes, read/write locks, condition variables, and semaphores.
- Source: `Arc.md:8431`
- Status source: `docs/task-audit-1-770.json`

### Task 333: `not_started`

- Definition: Add data-race detection modes and stress tests.
- Source: `Arc.md:8432`
- Status source: `docs/task-audit-1-770.json`

### Task 334: `not_started`

- Definition: Add deterministic scheduling/test facilities where practical.
- Source: `Arc.md:8433`
- Status source: `docs/task-audit-1-770.json`

### Task 335: `not_started`

- Definition: Implement SIMD abstractions and runtime CPU-feature detection.
- Source: `Arc.md:8434`
- Status source: `docs/task-audit-1-770.json`

### Task 336: `not_started`

- Definition: Implement cache-aware data structures and alignment APIs.
- Source: `Arc.md:8435`
- Status source: `docs/task-audit-1-770.json`

### Task 337: `not_started`

- Definition: Implement process management, signals, and system integration.
- Source: `Arc.md:8436`
- Status source: `docs/task-audit-1-770.json`

### Task 338: `not_started`

- Definition: Add raw pointers and inline assembly only as explicit unsafe capabilities with target-specific documentation.
- Source: `Arc.md:8437`
- Status source: `docs/task-audit-1-770.json`

### Task 339: `not_started`

- Definition: Add kernel/bare-metal no-standard-library mode only after target and runtime boundaries support it.
- Source: `Arc.md:8438`
- Status source: `docs/task-audit-1-770.json`

### Task 340: `not_started`

- Definition: Test deadlocks, starvation, cancellation safety, allocator misuse, and cross-thread ownership.
- Source: `Arc.md:8439`
- Status source: `docs/task-audit-1-770.json`

## Phase T — Self-hosting, compiler optimization, and compiler independence

Source: Part XXXI, `Arc.md:8445`. Task cards 341–356; 16 cards.

### Task 341: `not_started`

- Definition: Port compiler components to Arc in dependency order: diagnostics, source handling, lexer, parser, AST, semantic analysis, type checker, IR, backend, linker driver.
- Source: `Arc.md:8449`
- Status source: `docs/task-audit-1-770.json`

### Task 342: `not_started`

- Definition: Build the Arc-written compiler with the Stage 0 seed compiler.
- Source: `Arc.md:8450`
- Status source: `docs/task-audit-1-770.json`

### Task 343: `not_started`

- Definition: Run the full language conformance suite against both Stage 0 and Stage 1.
- Source: `Arc.md:8451`
- Status source: `docs/task-audit-1-770.json`

### Task 344: `not_started`

- Definition: Use Stage 1 to rebuild itself as Stage 2.
- Source: `Arc.md:8452`
- Status source: `docs/task-audit-1-770.json`

### Task 345: `not_started`

- Definition: Compare Stage 1 and Stage 2 outputs and behavior according to the reproducibility policy.
- Source: `Arc.md:8453`
- Status source: `docs/task-audit-1-770.json`

### Task 346: `not_started`

- Definition: Document any expected nondeterministic sections and eliminate them where practical.
- Source: `Arc.md:8454`
- Status source: `docs/task-audit-1-770.json`

### Task 347: `not_started`

- Definition: Add bootstrap recovery instructions and preserve a trusted seed compiler release.
- Source: `Arc.md:8455`
- Status source: `docs/task-audit-1-770.json`

### Task 348: `not_started`

- Definition: Implement constant folding and constant propagation with semantic tests.
- Source: `Arc.md:8456`
- Status source: `docs/task-audit-1-770.json`

### Task 349: `not_started`

- Definition: Implement dead-code elimination and unreachable-block elimination.
- Source: `Arc.md:8457`
- Status source: `docs/task-audit-1-770.json`

### Task 350: `not_started`

- Definition: Implement common-subexpression elimination and value numbering.
- Source: `Arc.md:8458`
- Status source: `docs/task-audit-1-770.json`

### Task 351: `not_started`

- Definition: Implement function inlining with size and recursion controls.
- Source: `Arc.md:8459`
- Status source: `docs/task-audit-1-770.json`

### Task 352: `not_started`

- Definition: Implement escape analysis and scalar replacement where supported.
- Source: `Arc.md:8460`
- Status source: `docs/task-audit-1-770.json`

### Task 353: `not_started`

- Definition: Implement loop-invariant code motion, loop simplification, and vectorization.
- Source: `Arc.md:8461`
- Status source: `docs/task-audit-1-770.json`

### Task 354: `not_started`

- Definition: Implement register-allocation improvements and instruction scheduling.
- Source: `Arc.md:8462`
- Status source: `docs/task-audit-1-770.json`

### Task 355: `not_started`

- Definition: Implement link-time optimization and profile-guided optimization only after build reproducibility and debug mapping are reliable.
- Source: `Arc.md:8463`
- Status source: `docs/task-audit-1-770.json`

### Task 356: `not_started`

- Definition: Benchmark compile time, runtime, startup, memory, and binary size against defined baselines.
- Source: `Arc.md:8464`
- Status source: `docs/task-audit-1-770.json`

## Phase U — Expand native platforms and architectures

Source: Part XXXI, `Arc.md:8470`. Task cards 357–367; 11 cards.

### Task 357: `not_started`

- Definition: Abstract target triple, data layout, ABI, object format, linker, runtime, and system API boundaries.
- Source: `Arc.md:8474`
- Status source: `docs/task-audit-1-770.json`

### Task 358: `not_started`

- Definition: Add AArch64 Linux native code generation and CI.
- Source: `Arc.md:8475`
- Status source: `docs/task-audit-1-770.json`

### Task 359: `not_started`

- Definition: Add x86-64 Windows object format, ABI, process startup, and runtime.
- Source: `Arc.md:8476`
- Status source: `docs/task-audit-1-770.json`

### Task 360: `not_started`

- Definition: Add AArch64 Windows if support and toolchain requirements are met.
- Source: `Arc.md:8477`
- Status source: `docs/task-audit-1-770.json`

### Task 361: `not_started`

- Definition: Add x86-64 macOS target and runtime.
- Source: `Arc.md:8478`
- Status source: `docs/task-audit-1-770.json`

### Task 362: `not_started`

- Definition: Add AArch64 macOS target and runtime.
- Source: `Arc.md:8479`
- Status source: `docs/task-audit-1-770.json`

### Task 363: `not_started`

- Definition: Add debug symbols, stack traces, unwinding, and crash reporting for each stable platform.
- Source: `Arc.md:8480`
- Status source: `docs/task-audit-1-770.json`

### Task 364: `not_started`

- Definition: Add cross-compilation from supported host systems.
- Source: `Arc.md:8481`
- Status source: `docs/task-audit-1-770.json`

### Task 365: `not_started`

- Definition: Add target-specific standard-library capability declarations.
- Source: `Arc.md:8482`
- Status source: `docs/task-audit-1-770.json`

### Task 366: `not_started`

- Definition: Publish target support levels: experimental, beta, stable, or unsupported.
- Source: `Arc.md:8483`
- Status source: `docs/task-audit-1-770.json`

### Task 367: `not_started`

- Definition: Add per-target CI, conformance, ABI, and release artifact checks.
- Source: `Arc.md:8484`
- Status source: `docs/task-audit-1-770.json`

## Phase V — Web, browser, and full-stack application SDK

Source: Part XXXI, `Arc.md:8490`. Task cards 368–395; 28 cards.

### Task 368: `not_started`

- Definition: Implement URL, URI, query-string, MIME, and HTTP header types in Arc libraries.
- Source: `Arc.md:8494`
- Status source: `docs/task-audit-1-770.json`

### Task 369: `not_started`

- Definition: Implement HTTP client with TLS verification, timeouts, redirects, pooling, and cancellation.
- Source: `Arc.md:8495`
- Status source: `docs/task-audit-1-770.json`

### Task 370: `not_started`

- Definition: Implement HTTP server listener, routing, middleware, request parsing, and response generation.
- Source: `Arc.md:8496`
- Status source: `docs/task-audit-1-770.json`

### Task 371: `not_started`

- Definition: Implement REST route declarations and typed request/response contracts.
- Source: `Arc.md:8497`
- Status source: `docs/task-audit-1-770.json`

### Task 372: `not_started`

- Definition: Implement JSON serialization/deserialization and schema validation.
- Source: `Arc.md:8498`
- Status source: `docs/task-audit-1-770.json`

### Task 373: `not_started`

- Definition: Implement cookies, sessions, CSRF protections, secure headers, and authentication primitives.
- Source: `Arc.md:8499`
- Status source: `docs/task-audit-1-770.json`

### Task 374: `not_started`

- Definition: Implement authorization policies, roles, permissions, and audit events.
- Source: `Arc.md:8500`
- Status source: `docs/task-audit-1-770.json`

### Task 375: `not_started`

- Definition: Implement WebSocket server/client APIs and reconnection/backpressure rules.
- Source: `Arc.md:8501`
- Status source: `docs/task-audit-1-770.json`

### Task 376: `not_started`

- Definition: Implement streaming request/response bodies and file uploads with size limits.
- Source: `Arc.md:8502`
- Status source: `docs/task-audit-1-770.json`

### Task 377: `not_started`

- Definition: Implement rate limiting, request limits, timeouts, and safe error pages.
- Source: `Arc.md:8503`
- Status source: `docs/task-audit-1-770.json`

### Task 378: `not_started`

- Definition: Implement database connectivity, connection pools, transactions, migrations, and typed query interfaces.
- Source: `Arc.md:8504`
- Status source: `docs/task-audit-1-770.json`

### Task 379: `not_started`

- Definition: Implement relational database adapters through documented wire protocols or native drivers.
- Source: `Arc.md:8505`
- Status source: `docs/task-audit-1-770.json`

### Task 380: `not_started`

- Definition: Implement cache abstractions and caching policy APIs.
- Source: `Arc.md:8506`
- Status source: `docs/task-audit-1-770.json`

### Task 381: `not_started`

- Definition: Implement background jobs, scheduled tasks, queues, retries, and dead-letter handling.
- Source: `Arc.md:8507`
- Status source: `docs/task-audit-1-770.json`

### Task 382: `not_started`

- Definition: Implement full-stack project layout and route-to-UI integration.
- Source: `Arc.md:8508`
- Status source: `docs/task-audit-1-770.json`

### Task 383: `not_started`

- Definition: Implement Arc page, component, layout, form, state, event, and routing model.
- Source: `Arc.md:8509`
- Status source: `docs/task-audit-1-770.json`

### Task 384: `not_started`

- Definition: Implement styling/layout primitives equivalent to the capabilities developers need from CSS: box model, flex, grid, responsive breakpoints, typography, colors, themes, and animation.
- Source: `Arc.md:8510`
- Status source: `docs/task-audit-1-770.json`

### Task 385: `not_started`

- Definition: Implement accessibility roles, keyboard navigation, focus management, semantic output, and localization support.
- Source: `Arc.md:8511`
- Status source: `docs/task-audit-1-770.json`

### Task 386: `not_started`

- Definition: Implement browser host bridge for DOM, storage, fetch, history, clipboard, files, notifications, and permissions.
- Source: `Arc.md:8512`
- Status source: `docs/task-audit-1-770.json`

### Task 387: `not_started`

- Definition: Implement Arc-to-WebAssembly compilation and define supported WebAssembly features and browser-host APIs.
- Source: `Arc.md:8513`
- Status source: `docs/task-audit-1-770.json`

### Task 388: `not_started`

- Definition: Implement server-side rendering, streaming rendering, hydration, and static site generation.
- Source: `Arc.md:8514`
- Status source: `docs/task-audit-1-770.json`

### Task 389: `not_started`

- Definition: Implement client-side routing, forms, validation, state management, and data loading.
- Source: `Arc.md:8515`
- Status source: `docs/task-audit-1-770.json`

### Task 390: `not_started`

- Definition: Implement SEO metadata, sitemap generation, canonical URLs, and structured metadata.
- Source: `Arc.md:8516`
- Status source: `docs/task-audit-1-770.json`

### Task 391: `not_started`

- Definition: Implement service-worker/PWA support, offline storage, background sync where supported, and update policy.
- Source: `Arc.md:8517`
- Status source: `docs/task-audit-1-770.json`

### Task 392: `not_started`

- Definition: Implement web workers and safe worker messaging.
- Source: `Arc.md:8518`
- Status source: `docs/task-audit-1-770.json`

### Task 393: `not_started`

- Definition: Implement CORS, CSP, XSS, CSRF, SSRF, open-redirect, clickjacking, and request-smuggling defenses in the framework and docs.
- Source: `Arc.md:8519`
- Status source: `docs/task-audit-1-770.json`

### Task 394: `not_started`

- Definition: Add complete reference projects: static site, dashboard, authenticated portal, REST API, real-time app, and e-commerce sample.
- Source: `Arc.md:8520`
- Status source: `docs/task-audit-1-770.json`

### Task 395: `not_started`

- Definition: Run browser compatibility, accessibility, security, performance, and end-to-end tests.
- Source: `Arc.md:8521`
- Status source: `docs/task-audit-1-770.json`

## Phase W — Database and data-engineering SDK

Source: Part XXXI, `Arc.md:8527`. Task cards 396–408; 13 cards.

### Task 396: `not_started`

- Definition: Define connection configuration, secrets handling, and connection lifecycle APIs.
- Source: `Arc.md:8531`
- Status source: `docs/task-audit-1-770.json`

### Task 397: `not_started`

- Definition: Implement relational database drivers/adapters for the first selected database.
- Source: `Arc.md:8532`
- Status source: `docs/task-audit-1-770.json`

### Task 398: `not_started`

- Definition: Implement parameterized queries and prohibit unsafe implicit string concatenation in safe query APIs.
- Source: `Arc.md:8533`
- Status source: `docs/task-audit-1-770.json`

### Task 399: `not_started`

- Definition: Implement transactions, isolation levels, rollback, and savepoints where supported.
- Source: `Arc.md:8534`
- Status source: `docs/task-audit-1-770.json`

### Task 400: `not_started`

- Definition: Implement schema migrations, migration locking, and rollback strategy.
- Source: `Arc.md:8535`
- Status source: `docs/task-audit-1-770.json`

### Task 401: `not_started`

- Definition: Implement a typed query builder and result decoding.
- Source: `Arc.md:8536`
- Status source: `docs/task-audit-1-770.json`

### Task 402: `not_started`

- Definition: Implement ORM/data-mapping features only after the lower-level database APIs are stable.
- Source: `Arc.md:8537`
- Status source: `docs/task-audit-1-770.json`

### Task 403: `not_started`

- Definition: Implement connection pooling, timeouts, retry policy, and observability.
- Source: `Arc.md:8538`
- Status source: `docs/task-audit-1-770.json`

### Task 404: `not_started`

- Definition: Implement NoSQL/document database adapters through separate modules.
- Source: `Arc.md:8539`
- Status source: `docs/task-audit-1-770.json`

### Task 405: `not_started`

- Definition: Implement CSV, JSON Lines, columnar/data interchange, and streaming data APIs.
- Source: `Arc.md:8540`
- Status source: `docs/task-audit-1-770.json`

### Task 406: `not_started`

- Definition: Implement data validation, transformation, batch operations, and pipeline composition.
- Source: `Arc.md:8541`
- Status source: `docs/task-audit-1-770.json`

### Task 407: `not_started`

- Definition: Implement index/plan inspection helpers and database benchmark tests.
- Source: `Arc.md:8542`
- Status source: `docs/task-audit-1-770.json`

### Task 408: `not_started`

- Definition: Add reference projects for CRUD, reporting, migrations, and data pipelines.
- Source: `Arc.md:8543`
- Status source: `docs/task-audit-1-770.json`

## Phase X — Desktop and mobile application SDKs

Source: Part XXXI, `Arc.md:8549`. Task cards 409–422; 14 cards.

### Task 409: `not_started`

- Definition: Define the common UI component model, layout engine, event loop, accessibility model, and rendering contract.
- Source: `Arc.md:8553`
- Status source: `docs/task-audit-1-770.json`

### Task 410: `not_started`

- Definition: Implement desktop window, menu, dialog, clipboard, file picker, notification, and system-tray APIs.
- Source: `Arc.md:8554`
- Status source: `docs/task-audit-1-770.json`

### Task 411: `not_started`

- Definition: Implement native desktop packaging, signing, installer/update, and uninstall workflows.
- Source: `Arc.md:8555`
- Status source: `docs/task-audit-1-770.json`

### Task 412: `not_started`

- Definition: Implement Windows desktop host integration.
- Source: `Arc.md:8556`
- Status source: `docs/task-audit-1-770.json`

### Task 413: `not_started`

- Definition: Implement macOS desktop host integration.
- Source: `Arc.md:8557`
- Status source: `docs/task-audit-1-770.json`

### Task 414: `not_started`

- Definition: Implement Linux desktop host integration and supported display backends.
- Source: `Arc.md:8558`
- Status source: `docs/task-audit-1-770.json`

### Task 415: `not_started`

- Definition: Define Android app lifecycle, permissions, activities, services, storage, notifications, and platform bridge.
- Source: `Arc.md:8559`
- Status source: `docs/task-audit-1-770.json`

### Task 416: `not_started`

- Definition: Implement Android packaging, signing, build, install, and release pipeline.
- Source: `Arc.md:8560`
- Status source: `docs/task-audit-1-770.json`

### Task 417: `not_started`

- Definition: Define iOS app lifecycle, permissions, storage, notifications, and platform bridge.
- Source: `Arc.md:8561`
- Status source: `docs/task-audit-1-770.json`

### Task 418: `not_started`

- Definition: Implement iOS packaging, signing, provisioning, build, and release pipeline.
- Source: `Arc.md:8562`
- Status source: `docs/task-audit-1-770.json`

### Task 419: `not_started`

- Definition: Implement device APIs only with permission prompts and documented user-consent behavior.
- Source: `Arc.md:8563`
- Status source: `docs/task-audit-1-770.json`

### Task 420: `not_started`

- Definition: Implement mobile navigation, lifecycle-aware state, background tasks, and offline data.
- Source: `Arc.md:8564`
- Status source: `docs/task-audit-1-770.json`

### Task 421: `not_started`

- Definition: Test accessibility, screen sizes, input methods, power usage, startup, and platform policies.
- Source: `Arc.md:8565`
- Status source: `docs/task-audit-1-770.json`

### Task 422: `not_started`

- Definition: Publish platform capability matrices and limitations for each stable SDK.
- Source: `Arc.md:8566`
- Status source: `docs/task-audit-1-770.json`

## Phase Y — AI, machine learning, and scientific-computing SDK

Source: Part XXXI, `Arc.md:8572`. Task cards 423–437; 15 cards.

### Task 423: `not_started`

- Definition: Implement linear algebra types and operations: vectors, matrices, tensors, decompositions, and numerical stability rules.
- Source: `Arc.md:8576`
- Status source: `docs/task-audit-1-770.json`

### Task 424: `not_started`

- Definition: Implement statistics, probability distributions, sampling, optimization, and random-number APIs.
- Source: `Arc.md:8577`
- Status source: `docs/task-audit-1-770.json`

### Task 425: `not_started`

- Definition: Define tensor memory layout, shape checking, dtype rules, device placement, and ownership.
- Source: `Arc.md:8578`
- Status source: `docs/task-audit-1-770.json`

### Task 426: `not_started`

- Definition: Implement CPU tensor kernels and correctness/reference tests first.
- Source: `Arc.md:8579`
- Status source: `docs/task-audit-1-770.json`

### Task 427: `not_started`

- Definition: Implement vectorized and parallel tensor operations.
- Source: `Arc.md:8580`
- Status source: `docs/task-audit-1-770.json`

### Task 428: `not_started`

- Definition: Implement GPU abstraction and capability detection for selected hardware backends.
- Source: `Arc.md:8581`
- Status source: `docs/task-audit-1-770.json`

### Task 429: `not_started`

- Definition: Implement automatic differentiation and gradient validation.
- Source: `Arc.md:8582`
- Status source: `docs/task-audit-1-770.json`

### Task 430: `not_started`

- Definition: Implement neural-network layers, loss functions, optimizers, and training loops.
- Source: `Arc.md:8583`
- Status source: `docs/task-audit-1-770.json`

### Task 431: `not_started`

- Definition: Implement dataset loading, shuffling, batching, transformations, and streaming.
- Source: `Arc.md:8584`
- Status source: `docs/task-audit-1-770.json`

### Task 432: `not_started`

- Definition: Implement model serialization, metadata, versioning, and integrity checking.
- Source: `Arc.md:8585`
- Status source: `docs/task-audit-1-770.json`

### Task 433: `not_started`

- Definition: Implement model inference APIs with quantization and batching where supported.
- Source: `Arc.md:8586`
- Status source: `docs/task-audit-1-770.json`

### Task 434: `not_started`

- Definition: Implement interoperability for documented model/data formats without making another language runtime required.
- Source: `Arc.md:8587`
- Status source: `docs/task-audit-1-770.json`

### Task 435: `not_started`

- Definition: Implement distributed training/inference only after single-machine correctness and profiling are stable.
- Source: `Arc.md:8588`
- Status source: `docs/task-audit-1-770.json`

### Task 436: `not_started`

- Definition: Implement reproducibility controls, deterministic modes where feasible, and experiment tracking.
- Source: `Arc.md:8589`
- Status source: `docs/task-audit-1-770.json`

### Task 437: `not_started`

- Definition: Add numerical benchmark suites and compare CPU/GPU results within documented tolerances.
- Source: `Arc.md:8590`
- Status source: `docs/task-audit-1-770.json`

## Phase Z — Game, graphics, audio, video, AR, and VR SDKs

Source: Part XXXI, `Arc.md:8596`. Task cards 438–452; 15 cards.

### Task 438: `not_started`

- Definition: Implement vector, matrix, quaternion, transform, and coordinate-space math.
- Source: `Arc.md:8600`
- Status source: `docs/task-audit-1-770.json`

### Task 439: `not_started`

- Definition: Implement window/input/event abstractions and a deterministic main loop.
- Source: `Arc.md:8601`
- Status source: `docs/task-audit-1-770.json`

### Task 440: `not_started`

- Definition: Implement 2D rendering, textures, sprites, fonts, cameras, and batching.
- Source: `Arc.md:8602`
- Status source: `docs/task-audit-1-770.json`

### Task 441: `not_started`

- Definition: Implement graphics-resource ownership, GPU synchronization, and device-loss handling.
- Source: `Arc.md:8603`
- Status source: `docs/task-audit-1-770.json`

### Task 442: `not_started`

- Definition: Implement shader compilation, validation, reflection, and pipeline creation.
- Source: `Arc.md:8604`
- Status source: `docs/task-audit-1-770.json`

### Task 443: `not_started`

- Definition: Implement 3D meshes, materials, cameras, lighting, depth, and render passes.
- Source: `Arc.md:8605`
- Status source: `docs/task-audit-1-770.json`

### Task 444: `not_started`

- Definition: Implement animation, skeletal animation, and asset import pipeline.
- Source: `Arc.md:8606`
- Status source: `docs/task-audit-1-770.json`

### Task 445: `not_started`

- Definition: Implement physics integration, collision detection, rigid-body simulation, and deterministic test scenes.
- Source: `Arc.md:8607`
- Status source: `docs/task-audit-1-770.json`

### Task 446: `not_started`

- Definition: Implement audio input/output, mixing, spatial audio, and streaming.
- Source: `Arc.md:8608`
- Status source: `docs/task-audit-1-770.json`

### Task 447: `not_started`

- Definition: Implement video decode/encode interfaces through documented platform/media capabilities.
- Source: `Arc.md:8609`
- Status source: `docs/task-audit-1-770.json`

### Task 448: `not_started`

- Definition: Implement resource streaming, asset bundles, and hot reload for development.
- Source: `Arc.md:8610`
- Status source: `docs/task-audit-1-770.json`

### Task 449: `not_started`

- Definition: Implement multiplayer transport, replication, prediction, interpolation, and server-authoritative patterns.
- Source: `Arc.md:8611`
- Status source: `docs/task-audit-1-770.json`

### Task 450: `not_started`

- Definition: Implement engine profiling, frame-time reporting, GPU profiling hooks, and memory budgets.
- Source: `Arc.md:8612`
- Status source: `docs/task-audit-1-770.json`

### Task 451: `not_started`

- Definition: Implement AR/VR device discovery, rendering, input, spatial anchors, and permission boundaries where supported.
- Source: `Arc.md:8613`
- Status source: `docs/task-audit-1-770.json`

### Task 452: `not_started`

- Definition: Publish sample 2D, 3D, audio, and multiplayer projects with performance tests.
- Source: `Arc.md:8614`
- Status source: `docs/task-audit-1-770.json`

## Phase AA — Networking, distributed systems, cloud, and DevOps SDKs

Source: Part XXXI, `Arc.md:8620`. Task cards 453–468; 16 cards.

### Task 453: `not_started`

- Definition: Implement DNS resolution, TCP sockets, UDP sockets, and TLS-backed transport APIs.
- Source: `Arc.md:8624`
- Status source: `docs/task-audit-1-770.json`

### Task 454: `not_started`

- Definition: Implement protocol framing, serialization, timeouts, cancellation, and backpressure.
- Source: `Arc.md:8625`
- Status source: `docs/task-audit-1-770.json`

### Task 455: `not_started`

- Definition: Implement HTTP/2 and HTTP/3 support only with tested protocol implementations and clear platform requirements.
- Source: `Arc.md:8626`
- Status source: `docs/task-audit-1-770.json`

### Task 456: `not_started`

- Definition: Implement RPC abstractions and gRPC-compatible interfaces where appropriate.
- Source: `Arc.md:8627`
- Status source: `docs/task-audit-1-770.json`

### Task 457: `not_started`

- Definition: Implement message broker adapters, queues, retries, acknowledgements, and dead-letter queues.
- Source: `Arc.md:8628`
- Status source: `docs/task-audit-1-770.json`

### Task 458: `not_started`

- Definition: Implement distributed cache adapters and cache invalidation patterns.
- Source: `Arc.md:8629`
- Status source: `docs/task-audit-1-770.json`

### Task 459: `not_started`

- Definition: Implement service discovery and configuration management.
- Source: `Arc.md:8630`
- Status source: `docs/task-audit-1-770.json`

### Task 460: `not_started`

- Definition: Implement load-balancer integration and health/readiness checks.
- Source: `Arc.md:8631`
- Status source: `docs/task-audit-1-770.json`

### Task 461: `not_started`

- Definition: Implement telemetry APIs for structured logs, metrics, traces, and correlation IDs.
- Source: `Arc.md:8632`
- Status source: `docs/task-audit-1-770.json`

### Task 462: `not_started`

- Definition: Implement secrets/configuration providers and secure environment handling.
- Source: `Arc.md:8633`
- Status source: `docs/task-audit-1-770.json`

### Task 463: `not_started`

- Definition: Implement deployment packaging, container-image generation, and runtime configuration.
- Source: `Arc.md:8634`
- Status source: `docs/task-audit-1-770.json`

### Task 464: `not_started`

- Definition: Implement CI/CD templates for Arc projects and reproducible deployment artifacts.
- Source: `Arc.md:8635`
- Status source: `docs/task-audit-1-770.json`

### Task 465: `not_started`

- Definition: Implement graceful shutdown, rolling updates, migrations, rollback, and zero-downtime deployment guidance.
- Source: `Arc.md:8636`
- Status source: `docs/task-audit-1-770.json`

### Task 466: `not_started`

- Definition: Implement autoscaling and resource metrics integrations.
- Source: `Arc.md:8637`
- Status source: `docs/task-audit-1-770.json`

### Task 467: `not_started`

- Definition: Implement distributed tracing and failure-injection test examples.
- Source: `Arc.md:8638`
- Status source: `docs/task-audit-1-770.json`

### Task 468: `not_started`

- Definition: Add system-design reference projects for monolith, modular monolith, queue worker, and microservice patterns.
- Source: `Arc.md:8639`
- Status source: `docs/task-audit-1-770.json`

## Phase AB — Operating systems, embedded systems, IoT, and robotics

Source: Part XXXI, `Arc.md:8645`. Task cards 469–483; 15 cards.

### Task 469: `not_started`

- Definition: Define no-standard-library and freestanding compilation modes.
- Source: `Arc.md:8649`
- Status source: `docs/task-audit-1-770.json`

### Task 470: `not_started`

- Definition: Define target-specific startup, memory layout, linker scripts, and entry points.
- Source: `Arc.md:8650`
- Status source: `docs/task-audit-1-770.json`

### Task 471: `not_started`

- Definition: Implement cross-compilation and object generation for the first embedded architecture.
- Source: `Arc.md:8651`
- Status source: `docs/task-audit-1-770.json`

### Task 472: `not_started`

- Definition: Implement `no_std`-style Arc core APIs and static allocation options.
- Source: `Arc.md:8652`
- Status source: `docs/task-audit-1-770.json`

### Task 473: `not_started`

- Definition: Implement volatile memory access and MMIO APIs behind documented unsafe capabilities.
- Source: `Arc.md:8653`
- Status source: `docs/task-audit-1-770.json`

### Task 474: `not_started`

- Definition: Implement interrupt-safe primitives and critical-section interfaces.
- Source: `Arc.md:8654`
- Status source: `docs/task-audit-1-770.json`

### Task 475: `not_started`

- Definition: Implement embedded logging, diagnostics, panic behavior, and firmware update hooks.
- Source: `Arc.md:8655`
- Status source: `docs/task-audit-1-770.json`

### Task 476: `not_started`

- Definition: Implement serial, GPIO, timer, and selected peripheral abstractions.
- Source: `Arc.md:8656`
- Status source: `docs/task-audit-1-770.json`

### Task 477: `not_started`

- Definition: Implement sensor and actuator interfaces with device capability descriptions.
- Source: `Arc.md:8657`
- Status source: `docs/task-audit-1-770.json`

### Task 478: `not_started`

- Definition: Implement embedded networking and secure device identity where supported.
- Source: `Arc.md:8658`
- Status source: `docs/task-audit-1-770.json`

### Task 479: `not_started`

- Definition: Implement robotics math, coordinate frames, motion planning interfaces, and control-loop timing.
- Source: `Arc.md:8659`
- Status source: `docs/task-audit-1-770.json`

### Task 480: `not_started`

- Definition: Implement hardware-in-the-loop test harnesses where equipment is available.
- Source: `Arc.md:8660`
- Status source: `docs/task-audit-1-770.json`

### Task 481: `not_started`

- Definition: Design an OS/kernel reference project with boot protocol, memory manager, scheduler, drivers, filesystem, and system-call boundaries.
- Source: `Arc.md:8661`
- Status source: `docs/task-audit-1-770.json`

### Task 482: `not_started`

- Definition: Keep kernel and driver APIs separate from ordinary user-space APIs.
- Source: `Arc.md:8662`
- Status source: `docs/task-audit-1-770.json`

### Task 483: `not_started`

- Definition: Add emulator/virtual-machine tests and documented hardware qualification for supported devices.
- Source: `Arc.md:8663`
- Status source: `docs/task-audit-1-770.json`

## Phase AC — Cybersecurity, cryptography, blockchain, and trusted-computing SDKs

Source: Part XXXI, `Arc.md:8669`. Task cards 484–497; 14 cards.

### Task 484: `not_started`

- Definition: Implement secure random-number APIs backed by operating-system or hardware entropy sources.
- Source: `Arc.md:8673`
- Status source: `docs/task-audit-1-770.json`

### Task 485: `not_started`

- Definition: Integrate reviewed cryptographic primitives and protocol implementations; do not invent production cryptographic algorithms.
- Source: `Arc.md:8674`
- Status source: `docs/task-audit-1-770.json`

### Task 486: `not_started`

- Definition: Implement key formats, secure key storage abstractions, rotation, revocation, and secret redaction.
- Source: `Arc.md:8675`
- Status source: `docs/task-audit-1-770.json`

### Task 487: `not_started`

- Definition: Implement secure password hashing APIs with current parameter guidance and upgrade support.
- Source: `Arc.md:8676`
- Status source: `docs/task-audit-1-770.json`

### Task 488: `not_started`

- Definition: Implement authentication/session/OAuth/OIDC interfaces and safe defaults.
- Source: `Arc.md:8677`
- Status source: `docs/task-audit-1-770.json`

### Task 489: `not_started`

- Definition: Implement certificate validation, TLS configuration, and trust-store management.
- Source: `Arc.md:8678`
- Status source: `docs/task-audit-1-770.json`

### Task 490: `not_started`

- Definition: Implement signed artifact verification and transparency metadata support.
- Source: `Arc.md:8679`
- Status source: `docs/task-audit-1-770.json`

### Task 491: `not_started`

- Definition: Implement secure serialization and canonical encoding rules for signed data.
- Source: `Arc.md:8680`
- Status source: `docs/task-audit-1-770.json`

### Task 492: `not_started`

- Definition: Implement static security analysis, dependency audit, and secret scanning for Arc projects.
- Source: `Arc.md:8681`
- Status source: `docs/task-audit-1-770.json`

### Task 493: `not_started`

- Definition: Implement sandbox/capability APIs and safe process isolation abstractions.
- Source: `Arc.md:8682`
- Status source: `docs/task-audit-1-770.json`

### Task 494: `not_started`

- Definition: Implement defensive network inspection and security testing APIs with clear authorization boundaries.
- Source: `Arc.md:8683`
- Status source: `docs/task-audit-1-770.json`

### Task 495: `not_started`

- Definition: Implement smart-contract target support only after deterministic execution, gas/cost accounting, and target VM rules are specified.
- Source: `Arc.md:8684`
- Status source: `docs/task-audit-1-770.json`

### Task 496: `not_started`

- Definition: Implement blockchain client, wallet, signing, and consensus interfaces as separate audited modules.
- Source: `Arc.md:8685`
- Status source: `docs/task-audit-1-770.json`

### Task 497: `not_started`

- Definition: Conduct external cryptographic and security audits before any stable security-sensitive release.
- Source: `Arc.md:8686`
- Status source: `docs/task-audit-1-770.json`

## Phase AD — Documentation, education, community, and public governance

Source: Part XXXI, `Arc.md:8692`. Task cards 498–512; 15 cards.

### Task 498: `not_started`

- Definition: Publish the Arc language reference from the frozen specification.
- Source: `Arc.md:8696`
- Status source: `docs/task-audit-1-770.json`

### Task 499: `not_started`

- Definition: Publish beginner tutorials from variables through functions, collections, and projects.
- Source: `Arc.md:8697`
- Status source: `docs/task-audit-1-770.json`

### Task 500: `not_started`

- Definition: Publish intermediate tutorials for OOP, functional programming, algorithms, testing, and modules.
- Source: `Arc.md:8698`
- Status source: `docs/task-audit-1-770.json`

### Task 501: `not_started`

- Definition: Publish compiler-building and systems-programming documentation for contributors.
- Source: `Arc.md:8699`
- Status source: `docs/task-audit-1-770.json`

### Task 502: `not_started`

- Definition: Publish complete full-stack tutorials: website, backend API, database, authentication, deployment, and monitoring.
- Source: `Arc.md:8700`
- Status source: `docs/task-audit-1-770.json`

### Task 503: `not_started`

- Definition: Publish mobile, desktop, AI, game, graphics, embedded, and OS tutorials as each SDK becomes available.
- Source: `Arc.md:8701`
- Status source: `docs/task-audit-1-770.json`

### Task 504: `not_started`

- Definition: Publish migration guides for every language edition that changes behavior.
- Source: `Arc.md:8702`
- Status source: `docs/task-audit-1-770.json`

### Task 505: `not_started`

- Definition: Publish standard-library documentation with signatures, examples, errors, complexity, and target support.
- Source: `Arc.md:8703`
- Status source: `docs/task-audit-1-770.json`

### Task 506: `not_started`

- Definition: Publish Pacman package-author and registry-maintainer guides.
- Source: `Arc.md:8704`
- Status source: `docs/task-audit-1-770.json`

### Task 507: `not_started`

- Definition: Publish VS Code setup and troubleshooting guides.
- Source: `Arc.md:8705`
- Status source: `docs/task-audit-1-770.json`

### Task 508: `not_started`

- Definition: Maintain a public RFC process for syntax, semantics, standard-library, compiler, and package changes.
- Source: `Arc.md:8706`
- Status source: `docs/task-audit-1-770.json`

### Task 509: `not_started`

- Definition: Define language governance, release managers, maintainers, code ownership, and decision escalation.
- Source: `Arc.md:8707`
- Status source: `docs/task-audit-1-770.json`

### Task 510: `not_started`

- Definition: Establish vulnerability disclosure, security advisory, and patch release processes.
- Source: `Arc.md:8708`
- Status source: `docs/task-audit-1-770.json`

### Task 511: `not_started`

- Definition: Establish community support channels and an issue triage process.
- Source: `Arc.md:8709`
- Status source: `docs/task-audit-1-770.json`

### Task 512: `not_started`

- Definition: Maintain official examples, templates, starter projects, and compatibility test suites.
- Source: `Arc.md:8710`
- Status source: `docs/task-audit-1-770.json`

## Phase AE — Release engineering and production readiness

Source: Part XXXI, `Arc.md:8716`. Task cards 513–529; 17 cards.

### Task 513: `not_started`

- Definition: Define release channels: nightly, alpha, beta, release candidate, stable, and long-term support.
- Source: `Arc.md:8720`
- Status source: `docs/task-audit-1-770.json`

### Task 514: `not_started`

- Definition: Define semantic versioning for compiler, language edition, SDK, standard libraries, and Pacman packages.
- Source: `Arc.md:8721`
- Status source: `docs/task-audit-1-770.json`

### Task 515: `not_started`

- Definition: Define ABI stability guarantees separately from source-language compatibility.
- Source: `Arc.md:8722`
- Status source: `docs/task-audit-1-770.json`

### Task 516: `not_started`

- Definition: Freeze the Arc 1.0 language edition only after its conformance suite passes.
- Source: `Arc.md:8723`
- Status source: `docs/task-audit-1-770.json`

### Task 517: `not_started`

- Definition: Run the full compile-pass, compile-fail, runtime, standard-library, integration, fuzz, and cross-platform test suites.
- Source: `Arc.md:8724`
- Status source: `docs/task-audit-1-770.json`

### Task 518: `not_started`

- Definition: Run independent security audits for compiler, runtime, package manager, registry, and security libraries.
- Source: `Arc.md:8725`
- Status source: `docs/task-audit-1-770.json`

### Task 519: `not_started`

- Definition: Run reproducible-build and bootstrap verification for release artifacts.
- Source: `Arc.md:8726`
- Status source: `docs/task-audit-1-770.json`

### Task 520: `not_started`

- Definition: Run performance benchmarks against documented baselines and comparable compiler configurations.
- Source: `Arc.md:8727`
- Status source: `docs/task-audit-1-770.json`

### Task 521: `not_started`

- Definition: Publish performance methodology, workload source, compiler flags, hardware, and raw results.
- Source: `Arc.md:8728`
- Status source: `docs/task-audit-1-770.json`

### Task 522: `not_started`

- Definition: Publish supported OS/CPU/ABI matrix and unsupported-feature list.
- Source: `Arc.md:8729`
- Status source: `docs/task-audit-1-770.json`

### Task 523: `not_started`

- Definition: Sign compiler, SDK, Pacman, registry metadata, and release artifacts.
- Source: `Arc.md:8730`
- Status source: `docs/task-audit-1-770.json`

### Task 524: `not_started`

- Definition: Test update, rollback, package revocation, and disaster recovery procedures.
- Source: `Arc.md:8731`
- Status source: `docs/task-audit-1-770.json`

### Task 525: `not_started`

- Definition: Prepare installation packages, checksums, signatures, SBOMs, provenance, and release notes.
- Source: `Arc.md:8732`
- Status source: `docs/task-audit-1-770.json`

### Task 526: `not_started`

- Definition: Prepare official documentation, tutorials, quick-start templates, and migration guidance.
- Source: `Arc.md:8733`
- Status source: `docs/task-audit-1-770.json`

### Task 527: `not_started`

- Definition: Complete a release-candidate period and resolve all release-blocking issues.
- Source: `Arc.md:8734`
- Status source: `docs/task-audit-1-770.json`

### Task 528: `not_started`

- Definition: Publish Arc 1.0 only when every Critical production gate passes.
- Source: `Arc.md:8735`
- Status source: `docs/task-audit-1-770.json`

### Task 529: `not_started`

- Definition: Begin the long-term maintenance process: security patches, bug fixes, compatibility, supported backports, and deprecation notices.
- Source: `Arc.md:8736`
- Status source: `docs/task-audit-1-770.json`

## Phase AF — Optimization architecture and pass manager

Source: Part XXXVI, `Arc.md:11046`. Task cards 530–539; 10 cards.

### Task 530: `partially_implemented`

- Definition: Freeze the initial IR layer boundaries and document the invariants of AST, HIR, MIR, SSA IR, Target IR, and Machine IR.
- Source: `Arc.md:11050`
- Status source: `docs/task-audit-1-770.json`

### Task 531: `not_started`

- Definition: Implement stable pass identifiers and pass descriptors.
- Source: `Arc.md:11051`
- Status source: `docs/task-audit-1-770.json`

### Task 532: `not_started`

- Definition: Implement a pass manager with declared dependencies and analysis invalidation.
- Source: `Arc.md:11052`
- Status source: `docs/task-audit-1-770.json`

### Task 533: `not_started`

- Definition: Implement verifier hooks before and after configured pass groups.
- Source: `Arc.md:11053`
- Status source: `docs/task-audit-1-770.json`

### Task 534: `not_started`

- Definition: Implement per-pass timing and IR-size reporting.
- Source: `Arc.md:11054`
- Status source: `docs/task-audit-1-770.json`

### Task 535: `not_started`

- Definition: Add pass enable/disable controls for compiler tests.
- Source: `Arc.md:11055`
- Status source: `docs/task-audit-1-770.json`

### Task 536: `not_started`

- Definition: Add deterministic pass ordering and pass-pipeline serialization.
- Source: `Arc.md:11056`
- Status source: `docs/task-audit-1-770.json`

### Task 537: `not_started`

- Definition: Add machine-readable optimization reports.
- Source: `Arc.md:11057`
- Status source: `docs/task-audit-1-770.json`

### Task 538: `not_started`

- Definition: Add negative tests for invalid pass ordering and missing required analyses.
- Source: `Arc.md:11058`
- Status source: `docs/task-audit-1-770.json`

### Task 539: `not_started`

- Definition: Document the first supported pass list per target and profile.
- Source: `Arc.md:11059`
- Status source: `docs/task-audit-1-770.json`

## Phase AG — Correctness-first scalar optimizations

Source: Part XXXVI, `Arc.md:11063`. Task cards 540–549; 10 cards.

### Task 540: `not_started`

- Definition: Implement canonicalization and trivial-block cleanup.
- Source: `Arc.md:11067`
- Status source: `docs/task-audit-1-770.json`

### Task 541: `not_started`

- Definition: Implement constant folding using exact Arc integer and floating-point semantics.
- Source: `Arc.md:11068`
- Status source: `docs/task-audit-1-770.json`

### Task 542: `not_started`

- Definition: Implement constant propagation and copy propagation.
- Source: `Arc.md:11069`
- Status source: `docs/task-audit-1-770.json`

### Task 543: `not_started`

- Definition: Implement local common-subexpression elimination.
- Source: `Arc.md:11070`
- Status source: `docs/task-audit-1-770.json`

### Task 544: `not_started`

- Definition: Implement sparse conditional constant propagation.
- Source: `Arc.md:11071`
- Status source: `docs/task-audit-1-770.json`

### Task 545: `not_started`

- Definition: Implement dead instruction and unreachable-block elimination.
- Source: `Arc.md:11072`
- Status source: `docs/task-audit-1-770.json`

### Task 546: `not_started`

- Definition: Implement safe dead-store elimination using alias/effect information.
- Source: `Arc.md:11073`
- Status source: `docs/task-audit-1-770.json`

### Task 547: `not_started`

- Definition: Add positive and negative tests for each pass.
- Source: `Arc.md:11074`
- Status source: `docs/task-audit-1-770.json`

### Task 548: `not_started`

- Definition: Compare optimized results with the reference evaluator and unoptimized native pipeline.
- Source: `Arc.md:11075`
- Status source: `docs/task-audit-1-770.json`

### Task 549: `not_started`

- Definition: Add pass-level regression corpus and miscompile bisection.
- Source: `Arc.md:11076`
- Status source: `docs/task-audit-1-770.json`

## Phase AH — Optimization profiles and native code quality

Source: Part XXXVI, `Arc.md:11080`. Task cards 550–559; 10 cards.

### Task 550: `not_started`

- Definition: Implement the `debug` profile with minimal optimization and rich debug metadata.
- Source: `Arc.md:11084`
- Status source: `docs/task-audit-1-770.json`

### Task 551: `not_started`

- Definition: Implement the `balanced` profile as the default release policy.
- Source: `Arc.md:11085`
- Status source: `docs/task-audit-1-770.json`

### Task 552: `not_started`

- Definition: Implement the `speed` profile with documented performance-oriented budgets.
- Source: `Arc.md:11086`
- Status source: `docs/task-audit-1-770.json`

### Task 553: `not_started`

- Definition: Implement the `size` profile with size-aware inlining and dead stripping.
- Source: `Arc.md:11087`
- Status source: `docs/task-audit-1-770.json`

### Task 554: `not_started`

- Definition: Implement the `maximum` profile with explicit compile-time/resource budgets.
- Source: `Arc.md:11088`
- Status source: `docs/task-audit-1-770.json`

### Task 555: `not_started`

- Definition: Implement profile configuration reporting and command-line validation.
- Source: `Arc.md:11089`
- Status source: `docs/task-audit-1-770.json`

### Task 556: `not_started`

- Definition: Implement baseline register allocation and spill diagnostics.
- Source: `Arc.md:11090`
- Status source: `docs/task-audit-1-770.json`

### Task 557: `not_started`

- Definition: Add machine-level verifier tests.
- Source: `Arc.md:11091`
- Status source: `docs/task-audit-1-770.json`

### Task 558: `not_started`

- Definition: Add executable-size, startup-time, and runtime benchmark collection.
- Source: `Arc.md:11092`
- Status source: `docs/task-audit-1-770.json`

### Task 559: `not_started`

- Definition: Document unsupported profile capabilities per backend.
- Source: `Arc.md:11093`
- Status source: `docs/task-audit-1-770.json`

## Phase AI — Runtime and memory optimization

Source: Part XXXVI, `Arc.md:11097`. Task cards 560–569; 10 cards.

### Task 560: `not_started`

- Definition: Establish allocator and collection performance baselines.
- Source: `Arc.md:11101`
- Status source: `docs/task-audit-1-770.json`

### Task 561: `not_started`

- Definition: Implement allocation counters and optional runtime profiling.
- Source: `Arc.md:11102`
- Status source: `docs/task-audit-1-770.json`

### Task 562: `not_started`

- Definition: Optimize array growth and reserve behavior with documented complexity.
- Source: `Arc.md:11103`
- Status source: `docs/task-audit-1-770.json`

### Task 563: `not_started`

- Definition: Optimize string construction and concatenation without changing semantics.
- Source: `Arc.md:11104`
- Status source: `docs/task-audit-1-770.json`

### Task 564: `not_started`

- Definition: Implement escape analysis for the supported safe subset.
- Source: `Arc.md:11105`
- Status source: `docs/task-audit-1-770.json`

### Task 565: `not_started`

- Definition: Implement stack allocation for proven non-escaping values.
- Source: `Arc.md:11106`
- Status source: `docs/task-audit-1-770.json`

### Task 566: `not_started`

- Definition: Implement scalar replacement and allocation elimination where object identity permits.
- Source: `Arc.md:11107`
- Status source: `docs/task-audit-1-770.json`

### Task 567: `not_started`

- Definition: Add ownership, destructor-order, and lifetime regression tests.
- Source: `Arc.md:11108`
- Status source: `docs/task-audit-1-770.json`

### Task 568: `not_started`

- Definition: Add allocator contention and multithreaded stress benchmarks.
- Source: `Arc.md:11109`
- Status source: `docs/task-audit-1-770.json`

### Task 569: `not_started`

- Definition: Publish runtime memory and allocation reports.
- Source: `Arc.md:11110`
- Status source: `docs/task-audit-1-770.json`

## Phase AJ — Advanced interprocedural and loop optimization

Source: Part XXXVI, `Arc.md:11114`. Task cards 570–579; 10 cards.

### Task 570: `not_started`

- Definition: Implement call-graph and interprocedural analysis.
- Source: `Arc.md:11118`
- Status source: `docs/task-audit-1-770.json`

### Task 571: `not_started`

- Definition: Implement safe devirtualization.
- Source: `Arc.md:11119`
- Status source: `docs/task-audit-1-770.json`

### Task 572: `not_started`

- Definition: Implement cost-based function inlining with recursion and code-size budgets.
- Source: `Arc.md:11120`
- Status source: `docs/task-audit-1-770.json`

### Task 573: `not_started`

- Definition: Implement induction-variable analysis and loop-invariant code motion.
- Source: `Arc.md:11121`
- Status source: `docs/task-audit-1-770.json`

### Task 574: `not_started`

- Definition: Implement strength reduction and proven bounds-check elimination.
- Source: `Arc.md:11122`
- Status source: `docs/task-audit-1-770.json`

### Task 575: `not_started`

- Definition: Implement loop unrolling behind a code-size-aware cost model.
- Source: `Arc.md:11123`
- Status source: `docs/task-audit-1-770.json`

### Task 576: `not_started`

- Definition: Implement dependence analysis for loop fusion/fission.
- Source: `Arc.md:11124`
- Status source: `docs/task-audit-1-770.json`

### Task 577: `not_started`

- Definition: Implement vectorization for a documented initial subset of operations and targets.
- Source: `Arc.md:11125`
- Status source: `docs/task-audit-1-770.json`

### Task 578: `not_started`

- Definition: Add strict floating-point and aliasing regression suites.
- Source: `Arc.md:11126`
- Status source: `docs/task-audit-1-770.json`

### Task 579: `not_started`

- Definition: Compare advanced optimization profiles on representative workloads.
- Source: `Arc.md:11127`
- Status source: `docs/task-audit-1-770.json`

## Phase AK — LTO, PGO, reproducibility, and release hardening

Source: Part XXXVI, `Arc.md:11131`. Task cards 580–590; 11 cards.

### Task 580: `not_started`

- Definition: Implement profile generation and profile file validation.
- Source: `Arc.md:11135`
- Status source: `docs/task-audit-1-770.json`

### Task 581: `not_started`

- Definition: Implement profile-use compatibility checks.
- Source: `Arc.md:11136`
- Status source: `docs/task-audit-1-770.json`

### Task 582: `not_started`

- Definition: Implement Thin LTO for the initial supported target.
- Source: `Arc.md:11137`
- Status source: `docs/task-audit-1-770.json`

### Task 583: `not_started`

- Definition: Add full LTO only after Thin LTO is stable and resource behavior is measured.
- Source: `Arc.md:11138`
- Status source: `docs/task-audit-1-770.json`

### Task 584: `not_started`

- Definition: Implement deterministic object and executable emission.
- Source: `Arc.md:11139`
- Status source: `docs/task-audit-1-770.json`

### Task 585: `not_started`

- Definition: Implement content-addressed optimization caches.
- Source: `Arc.md:11140`
- Status source: `docs/task-audit-1-770.json`

### Task 586: `not_started`

- Definition: Add cache poisoning, stale profile, and incompatible ABI tests.
- Source: `Arc.md:11141`
- Status source: `docs/task-audit-1-770.json`

### Task 587: `not_started`

- Definition: Add security regression tests for bounds checks, atomics, and constant-time contracts.
- Source: `Arc.md:11142`
- Status source: `docs/task-audit-1-770.json`

### Task 588: `not_started`

- Definition: Run the official benchmark suite on controlled hardware.
- Source: `Arc.md:11143`
- Status source: `docs/task-audit-1-770.json`

### Task 589: `not_started`

- Definition: Publish compiler version, target, profile, source revision, raw results, and methodology.
- Source: `Arc.md:11144`
- Status source: `docs/task-audit-1-770.json`

### Task 590: `not_started`

- Definition: Complete release review for every enabled optimization pass.
- Source: `Arc.md:11145`
- Status source: `docs/task-audit-1-770.json`

## Phase AL — ownership and borrow-checker specification

Source: Part XXXVII, `Arc.md:11669`. Task cards 591–600; 10 cards.

### Task 591: `not_started`

- Definition: Freeze the safe-code memory model and normative guarantees.
- Source: `Arc.md:11673`
- Status source: `docs/task-audit-1-770.json`

### Task 592: `not_started`

- Definition: Define copy, clone, move, and partial-move semantics.
- Source: `Arc.md:11674`
- Status source: `docs/task-audit-1-770.json`

### Task 593: `not_started`

- Definition: Define borrow creation, borrow use, mutation conflicts, and region endings.
- Source: `Arc.md:11675`
- Status source: `docs/task-audit-1-770.json`

### Task 594: `not_started`

- Definition: Define lifetime inference and explicit lifetime relationships for public APIs.
- Source: `Arc.md:11676`
- Status source: `docs/task-audit-1-770.json`

### Task 595: `not_started`

- Definition: Define field-sensitive move and borrow analysis.
- Source: `Arc.md:11677`
- Status source: `docs/task-audit-1-770.json`

### Task 596: `not_started`

- Definition: Define initialization tracking and partial initialization cleanup.
- Source: `Arc.md:11678`
- Status source: `docs/task-audit-1-770.json`

### Task 597: `not_started`

- Definition: Define destructor order and panic/abort interaction.
- Source: `Arc.md:11679`
- Status source: `docs/task-audit-1-770.json`

### Task 598: `not_started`

- Definition: Define closure capture and callback lifetime rules.
- Source: `Arc.md:11680`
- Status source: `docs/task-audit-1-770.json`

### Task 599: `not_started`

- Definition: Define async suspension and cancellation borrow restrictions.
- Source: `Arc.md:11681`
- Status source: `docs/task-audit-1-770.json`

### Task 600: `not_started`

- Definition: Create compile-fail conformance tests for invalid ownership and borrow patterns.
- Source: `Arc.md:11682`
- Status source: `docs/task-audit-1-770.json`

## Phase AM — safe concurrency and interior mutability

Source: Part XXXVII, `Arc.md:11686`. Task cards 601–610; 10 cards.

### Task 601: `not_started`

- Definition: Define the compiler-checked transfer and shared-reference concurrency traits.
- Source: `Arc.md:11690`
- Status source: `docs/task-audit-1-770.json`

### Task 602: `not_started`

- Definition: Implement transfer checks for thread/task spawning.
- Source: `Arc.md:11691`
- Status source: `docs/task-audit-1-770.json`

### Task 603: `not_started`

- Definition: Implement safe shared-reference checks.
- Source: `Arc.md:11692`
- Status source: `docs/task-audit-1-770.json`

### Task 604: `not_started`

- Definition: Define and implement checked single-thread interior mutability.
- Source: `Arc.md:11693`
- Status source: `docs/task-audit-1-770.json`

### Task 605: `not_started`

- Definition: Define shared ownership and cycle behavior.
- Source: `Arc.md:11694`
- Status source: `docs/task-audit-1-770.json`

### Task 606: `not_started`

- Definition: Implement atomic and lock APIs with documented memory ordering.
- Source: `Arc.md:11695`
- Status source: `docs/task-audit-1-770.json`

### Task 607: `not_started`

- Definition: Implement ownership-safe channels and task handoff.
- Source: `Arc.md:11696`
- Status source: `docs/task-audit-1-770.json`

### Task 608: `not_started`

- Definition: Define cancellation-safe cleanup and task termination behavior.
- Source: `Arc.md:11697`
- Status source: `docs/task-audit-1-770.json`

### Task 609: `not_started`

- Definition: Add concurrency litmus tests, stress tests, and compile-fail tests.
- Source: `Arc.md:11698`
- Status source: `docs/task-audit-1-770.json`

### Task 610: `not_started`

- Definition: Audit every unsafe concurrency trait implementation.
- Source: `Arc.md:11699`
- Status source: `docs/task-audit-1-770.json`

## Phase AN — unsafe, FFI, and platform hardening

Source: Part XXXVII, `Arc.md:11703`. Task cards 611–620; 10 cards.

### Task 611: `not_started`

- Definition: Define unsafe function/block declaration and call rules.
- Source: `Arc.md:11707`
- Status source: `docs/task-audit-1-770.json`

### Task 612: `not_started`

- Definition: Implement unsafe-operation inventory and source diagnostics.
- Source: `Arc.md:11708`
- Status source: `docs/task-audit-1-770.json`

### Task 613: `not_started`

- Definition: Define pointer provenance, validity, alignment, and arithmetic rules.
- Source: `Arc.md:11709`
- Status source: `docs/task-audit-1-770.json`

### Task 614: `not_started`

- Definition: Implement safe wrappers for uninitialized storage and manual allocation primitives.
- Source: `Arc.md:11710`
- Status source: `docs/task-audit-1-770.json`

### Task 615: `not_started`

- Definition: Define FFI ownership, layout, callback, and unwind contracts.
- Source: `Arc.md:11711`
- Status source: `docs/task-audit-1-770.json`

### Task 616: `not_started`

- Definition: Implement target-specific stack, relocation, and executable hardening defaults.
- Source: `Arc.md:11712`
- Status source: `docs/task-audit-1-770.json`

### Task 617: `not_started`

- Definition: Add compiler reports for enabled and unavailable hardening features.
- Source: `Arc.md:11713`
- Status source: `docs/task-audit-1-770.json`

### Task 618: `not_started`

- Definition: Add FFI fuzz tests and unsafe API regression tests.
- Source: `Arc.md:11714`
- Status source: `docs/task-audit-1-770.json`

### Task 619: `not_started`

- Definition: Audit runtime allocator and low-level platform modules.
- Source: `Arc.md:11715`
- Status source: `docs/task-audit-1-770.json`

### Task 620: `not_started`

- Definition: Publish unsafe-code review checklist and library policy.
- Source: `Arc.md:11716`
- Status source: `docs/task-audit-1-770.json`

## Phase AO — secure standard library and supply chain

Source: Part XXXVII, `Arc.md:11720`. Task cards 621–630; 10 cards.

### Task 621: `not_started`

- Definition: Audit file, path, process, and environment APIs.
- Source: `Arc.md:11724`
- Status source: `docs/task-audit-1-770.json`

### Task 622: `not_started`

- Definition: Audit URL, network, TLS, and certificate-validation APIs.
- Source: `Arc.md:11725`
- Status source: `docs/task-audit-1-770.json`

### Task 623: `not_started`

- Definition: Audit SQL and serialization/deserialization APIs.
- Source: `Arc.md:11726`
- Status source: `docs/task-audit-1-770.json`

### Task 624: `not_started`

- Definition: Add parser size, nesting, timeout, and allocation limits.
- Source: `Arc.md:11727`
- Status source: `docs/task-audit-1-770.json`

### Task 625: `not_started`

- Definition: Add secret redaction and secure-randomness APIs.
- Source: `Arc.md:11728`
- Status source: `docs/task-audit-1-770.json`

### Task 626: `not_started`

- Definition: Define zeroization guarantees and test supported targets.
- Source: `Arc.md:11729`
- Status source: `docs/task-audit-1-770.json`

### Task 627: `not_started`

- Definition: Add package signature verification and lockfile integrity checks.
- Source: `Arc.md:11730`
- Status source: `docs/task-audit-1-770.json`

### Task 628: `not_started`

- Definition: Harden build scripts, compiler plugins, and package installation boundaries.
- Source: `Arc.md:11731`
- Status source: `docs/task-audit-1-770.json`

### Task 629: `not_started`

- Definition: Add dependency inventory and vulnerability reporting.
- Source: `Arc.md:11732`
- Status source: `docs/task-audit-1-770.json`

### Task 630: `not_started`

- Definition: Conduct independent review of security-critical standard-library modules.
- Source: `Arc.md:11733`
- Status source: `docs/task-audit-1-770.json`

## Phase AP — safety-preserving optimizer assurance

Source: Part XXXVII, `Arc.md:11737`. Task cards 631–640; 10 cards.

### Task 631: `not_started`

- Definition: Add borrow/lifetime invariant verification to MIR and SSA transition checks.
- Source: `Arc.md:11741`
- Status source: `docs/task-audit-1-770.json`

### Task 632: `not_started`

- Definition: Add initialization and move-state verification to optimization boundaries.
- Source: `Arc.md:11742`
- Status source: `docs/task-audit-1-770.json`

### Task 633: `not_started`

- Definition: Add destruction-order equivalence tests for every enabled profile.
- Source: `Arc.md:11743`
- Status source: `docs/task-audit-1-770.json`

### Task 634: `not_started`

- Definition: Add bounds, aliasing, alignment, and pointer-validity regression suites.
- Source: `Arc.md:11744`
- Status source: `docs/task-audit-1-770.json`

### Task 635: `not_started`

- Definition: Add atomic and synchronization transformation tests.
- Source: `Arc.md:11745`
- Status source: `docs/task-audit-1-770.json`

### Task 636: `not_started`

- Definition: Add FFI and callback-lifetime optimization tests.
- Source: `Arc.md:11746`
- Status source: `docs/task-audit-1-770.json`

### Task 637: `not_started`

- Definition: Add zeroization and constant-time contract tests where implemented.
- Source: `Arc.md:11747`
- Status source: `docs/task-audit-1-770.json`

### Task 638: `not_started`

- Definition: Add optimized-versus-unoptimized differential fuzzing.
- Source: `Arc.md:11748`
- Status source: `docs/task-audit-1-770.json`

### Task 639: `not_started`

- Definition: Add translation validation or proof checks for selected high-risk transformations where feasible.
- Source: `Arc.md:11749`
- Status source: `docs/task-audit-1-770.json`

### Task 640: `not_started`

- Definition: Block release of any pass that violates a safety invariant or has an unresolved miscompilation.
- Source: `Arc.md:11750`
- Status source: `docs/task-audit-1-770.json`

## Phase AQ — security assurance and release readiness

Source: Part XXXVII, `Arc.md:11754`. Task cards 641–650; 10 cards.

### Task 641: `not_started`

- Definition: Publish the Arc memory-safety and concurrency guarantees.
- Source: `Arc.md:11758`
- Status source: `docs/task-audit-1-770.json`

### Task 642: `not_started`

- Definition: Publish the unsafe-code and FFI threat model.
- Source: `Arc.md:11759`
- Status source: `docs/task-audit-1-770.json`

### Task 643: `not_started`

- Definition: Complete independent borrow-checker and runtime audits.
- Source: `Arc.md:11760`
- Status source: `docs/task-audit-1-770.json`

### Task 644: `not_started`

- Definition: Complete security review of optimizer assumptions and machine backend.
- Source: `Arc.md:11761`
- Status source: `docs/task-audit-1-770.json`

### Task 645: `not_started`

- Definition: Run fuzzing campaigns with retained corpora and minimized regressions.
- Source: `Arc.md:11762`
- Status source: `docs/task-audit-1-770.json`

### Task 646: `not_started`

- Definition: Run sanitizer-enabled testing across supported targets.
- Source: `Arc.md:11763`
- Status source: `docs/task-audit-1-770.json`

### Task 647: `not_started`

- Definition: Complete package registry, signing, and build-chain security review.
- Source: `Arc.md:11764`
- Status source: `docs/task-audit-1-770.json`

### Task 648: `not_started`

- Definition: Publish vulnerability reporting and coordinated disclosure policy.
- Source: `Arc.md:11765`
- Status source: `docs/task-audit-1-770.json`

### Task 649: `not_started`

- Definition: Publish a security assurance report with scope, evidence, and known limitations.
- Source: `Arc.md:11766`
- Status source: `docs/task-audit-1-770.json`

### Task 650: `not_started`

- Definition: Approve stable safety claims only for the compiler, targets, and libraries that passed the stated gates.
- Source: `Arc.md:11767`
- Status source: `docs/task-audit-1-770.json`

## Phase AR — type-system formalization and implementation

Source: Part XXXVIII, `Arc.md:12380`. Task cards 651–660; 10 cards.

### Task 651: `not_started`

- Definition: Freeze the exact Arc 1.9 type-system subset and list deferred features.
- Source: `Arc.md:12382`
- Status source: `docs/task-audit-1-770.json`

### Task 652: `not_started`

- Definition: Write typing judgments for literals, variables, declarations, assignments, calls, returns, and blocks.
- Source: `Arc.md:12383`
- Status source: `docs/task-audit-1-770.json`

### Task 653: `not_started`

- Definition: Specify nominal type identity and permitted structural compatibility.
- Source: `Arc.md:12384`
- Status source: `docs/task-audit-1-770.json`

### Task 654: `not_started`

- Definition: Specify generic parameter scope, bounds, substitution, and inference.
- Source: `Arc.md:12385`
- Status source: `docs/task-audit-1-770.json`

### Task 655: `not_started`

- Definition: Specify optional, nullable, Result, and error conversion rules.
- Source: `Arc.md:12386`
- Status source: `docs/task-audit-1-770.json`

### Task 656: `not_started`

- Definition: Specify numeric promotion, explicit conversion, overflow, and narrowing behavior.
- Source: `Arc.md:12387`
- Status source: `docs/task-audit-1-770.json`

### Task 657: `not_started`

- Definition: Implement canonical internal type descriptors.
- Source: `Arc.md:12388`
- Status source: `docs/task-audit-1-770.json`

### Task 658: `not_started`

- Definition: Implement deterministic constraint generation and solving.
- Source: `Arc.md:12389`
- Status source: `docs/task-audit-1-770.json`

### Task 659: `not_started`

- Definition: Add ambiguity and unsatisfied-constraint diagnostics.
- Source: `Arc.md:12390`
- Status source: `docs/task-audit-1-770.json`

### Task 660: `not_started`

- Definition: Add positive and negative type-system conformance tests.
- Source: `Arc.md:12391`
- Status source: `docs/task-audit-1-770.json`

## Phase AS — typed IR, MIR, and SSA verification

Source: Part XXXVIII, `Arc.md:12394`. Task cards 661–670; 10 cards.

### Task 661: `not_started`

- Definition: Define versioned typed HIR and MIR schemas.
- Source: `Arc.md:12396`
- Status source: `docs/task-audit-1-770.json`

### Task 662: `not_started`

- Definition: Implement HIR symbol, type, call, and return verification.
- Source: `Arc.md:12397`
- Status source: `docs/task-audit-1-770.json`

### Task 663: `not_started`

- Definition: Implement MIR CFG, terminator, and edge verification.
- Source: `Arc.md:12398`
- Status source: `docs/task-audit-1-770.json`

### Task 664: `not_started`

- Definition: Implement definite-initialization and move-state verification.
- Source: `Arc.md:12399`
- Status source: `docs/task-audit-1-770.json`

### Task 665: `not_started`

- Definition: Connect ownership and borrow facts to MIR verifier metadata.
- Source: `Arc.md:12400`
- Status source: `docs/task-audit-1-770.json`

### Task 666: `not_started`

- Definition: Implement SSA dominance analysis.
- Source: `Arc.md:12401`
- Status source: `docs/task-audit-1-770.json`

### Task 667: `not_started`

- Definition: Implement phi-node and predecessor consistency checks.
- Source: `Arc.md:12402`
- Status source: `docs/task-audit-1-770.json`

### Task 668: `not_started`

- Definition: Verify memory-effect and alias metadata at SSA construction.
- Source: `Arc.md:12403`
- Status source: `docs/task-audit-1-770.json`

### Task 669: `not_started`

- Definition: Add malformed-IR generators and verifier fuzz tests.
- Source: `Arc.md:12404`
- Status source: `docs/task-audit-1-770.json`

### Task 670: `not_started`

- Definition: Add phase-boundary verifier gates to compiler builds.
- Source: `Arc.md:12405`
- Status source: `docs/task-audit-1-770.json`

## Phase AT — effect model and optimizer correctness

Source: Part XXXVIII, `Arc.md:12408`. Task cards 671–680; 10 cards.

### Task 671: `not_started`

- Definition: Define the Arc abstract-machine observable-behavior model.
- Source: `Arc.md:12410`
- Status source: `docs/task-audit-1-770.json`

### Task 672: `not_started`

- Definition: Classify core IR operations by memory, I/O, allocation, panic, throw, atomic, volatile, and FFI effects.
- Source: `Arc.md:12411`
- Status source: `docs/task-audit-1-770.json`

### Task 673: `not_started`

- Definition: Implement conservative unknown-call summaries.
- Source: `Arc.md:12412`
- Status source: `docs/task-audit-1-770.json`

### Task 674: `not_started`

- Definition: Add effect-summary validation for internal functions.
- Source: `Arc.md:12413`
- Status source: `docs/task-audit-1-770.json`

### Task 675: `not_started`

- Definition: Audit constant folding against numeric and error semantics.
- Source: `Arc.md:12414`
- Status source: `docs/task-audit-1-770.json`

### Task 676: `not_started`

- Definition: Audit CSE and value numbering against aliasing and memory effects.
- Source: `Arc.md:12415`
- Status source: `docs/task-audit-1-770.json`

### Task 677: `not_started`

- Definition: Audit DCE and unreachable-code elimination against cleanup and observable behavior.
- Source: `Arc.md:12416`
- Status source: `docs/task-audit-1-770.json`

### Task 678: `not_started`

- Definition: Add pass preconditions, postconditions, and verifier hooks.
- Source: `Arc.md:12417`
- Status source: `docs/task-audit-1-770.json`

### Task 679: `not_started`

- Definition: Add optimized-versus-unoptimized differential testing.
- Source: `Arc.md:12418`
- Status source: `docs/task-audit-1-770.json`

### Task 680: `not_started`

- Definition: Turn every confirmed miscompilation into a minimized permanent regression.
- Source: `Arc.md:12419`
- Status source: `docs/task-audit-1-770.json`

## Phase AU — advanced scalar and interprocedural optimization

Source: Part XXXVIII, `Arc.md:12422`. Task cards 681–690; 10 cards.

### Task 681: `not_started`

- Definition: Implement conservative function effect summaries.
- Source: `Arc.md:12424`
- Status source: `docs/task-audit-1-770.json`

### Task 682: `not_started`

- Definition: Implement call-graph construction and invalidation.
- Source: `Arc.md:12425`
- Status source: `docs/task-audit-1-770.json`

### Task 683: `not_started`

- Definition: Implement profile-independent devirtualization where target identity is proven.
- Source: `Arc.md:12426`
- Status source: `docs/task-audit-1-770.json`

### Task 684: `not_started`

- Definition: Implement guarded speculative devirtualization with a correct fallback.
- Source: `Arc.md:12427`
- Status source: `docs/task-audit-1-770.json`

### Task 685: `not_started`

- Definition: Implement bounded inlining with code-size and compile-time budgets.
- Source: `Arc.md:12428`
- Status source: `docs/task-audit-1-770.json`

### Task 686: `not_started`

- Definition: Implement escape-analysis foundations and conservative unknown handling.
- Source: `Arc.md:12429`
- Status source: `docs/task-audit-1-770.json`

### Task 687: `not_started`

- Definition: Implement scalar replacement for proven non-escaping aggregates.
- Source: `Arc.md:12430`
- Status source: `docs/task-audit-1-770.json`

### Task 688: `not_started`

- Definition: Implement generic specialization with cycle and growth limits.
- Source: `Arc.md:12431`
- Status source: `docs/task-audit-1-770.json`

### Task 689: `not_started`

- Definition: Add code-size, compile-time, and runtime measurements for each pass.
- Source: `Arc.md:12432`
- Status source: `docs/task-audit-1-770.json`

### Task 690: `not_started`

- Definition: Verify destruction, panic, exception, and identity semantics after each transformation.
- Source: `Arc.md:12433`
- Status source: `docs/task-audit-1-770.json`

## Phase AV — loop, SIMD, and memory optimization

Source: Part XXXVIII, `Arc.md:12436`. Task cards 691–700; 10 cards.

### Task 691: `not_started`

- Definition: Implement loop canonicalization and induction-variable analysis.
- Source: `Arc.md:12438`
- Status source: `docs/task-audit-1-770.json`

### Task 692: `not_started`

- Definition: Implement dependence and alias analysis for loop transformations.
- Source: `Arc.md:12439`
- Status source: `docs/task-audit-1-770.json`

### Task 693: `not_started`

- Definition: Add legality checks for loop invariant code motion and strength reduction.
- Source: `Arc.md:12440`
- Status source: `docs/task-audit-1-770.json`

### Task 694: `not_started`

- Definition: Implement bounded unrolling and peeling with code-growth controls.
- Source: `Arc.md:12441`
- Status source: `docs/task-audit-1-770.json`

### Task 695: `not_started`

- Definition: Implement vectorization legality analysis and diagnostic reasons.
- Source: `Arc.md:12442`
- Status source: `docs/task-audit-1-770.json`

### Task 696: `not_started`

- Definition: Generate SIMD code for a documented initial target set.
- Source: `Arc.md:12443`
- Status source: `docs/task-audit-1-770.json`

### Task 697: `not_started`

- Definition: Generate scalar tails and runtime CPU-feature dispatch where required.
- Source: `Arc.md:12444`
- Status source: `docs/task-audit-1-770.json`

### Task 698: `not_started`

- Definition: Implement stack-slot reuse and safe allocation-elimination candidates.
- Source: `Arc.md:12445`
- Status source: `docs/task-audit-1-770.json`

### Task 699: `not_started`

- Definition: Add layout optimization only for types whose representation contract permits it.
- Source: `Arc.md:12446`
- Status source: `docs/task-audit-1-770.json`

### Task 700: `not_started`

- Definition: Benchmark cache, allocation, vectorization, and code-size effects.
- Source: `Arc.md:12447`
- Status source: `docs/task-audit-1-770.json`

## Phase AW — performance automation and release assurance

Source: Part XXXVIII, `Arc.md:12450`. Task cards 701–710; 10 cards.

### Task 701: `not_started`

- Definition: Build a versioned benchmark harness and stable benchmark corpus.
- Source: `Arc.md:12452`
- Status source: `docs/task-audit-1-770.json`

### Task 702: `not_started`

- Definition: Record hardware, OS, compiler, target, flags, and environment metadata.
- Source: `Arc.md:12453`
- Status source: `docs/task-audit-1-770.json`

### Task 703: `not_started`

- Definition: Separate front-end, optimization, code-generation, link, startup, and runtime measurements.
- Source: `Arc.md:12454`
- Status source: `docs/task-audit-1-770.json`

### Task 704: `not_started`

- Definition: Add repeated-sample statistics and variance reporting.
- Source: `Arc.md:12455`
- Status source: `docs/task-audit-1-770.json`

### Task 705: `not_started`

- Definition: Add performance-regression triage and confirmation policy.
- Source: `Arc.md:12456`
- Status source: `docs/task-audit-1-770.json`

### Task 706: `not_started`

- Definition: Add PGO profile identity, integrity checks, and stale-profile handling.
- Source: `Arc.md:12457`
- Status source: `docs/task-audit-1-770.json`

### Task 707: `not_started`

- Definition: Add optimization explanation reports and machine-readable output.
- Source: `Arc.md:12458`
- Status source: `docs/task-audit-1-770.json`

### Task 708: `not_started`

- Definition: Add compile-time and memory-budget enforcement.
- Source: `Arc.md:12459`
- Status source: `docs/task-audit-1-770.json`

### Task 709: `not_started`

- Definition: Run cross-target optimized/unoptimized differential suites.
- Source: `Arc.md:12460`
- Status source: `docs/task-audit-1-770.json`

### Task 710: `not_started`

- Definition: Publish the Arc 1.9 compiler-soundness and optimization evidence report.
- Source: `Arc.md:12461`
- Status source: `docs/task-audit-1-770.json`

## Phase AX — master roadmap integration and project tracking

Source: Part XXXIX, `Arc.md:12841`. Task cards 711–720; 10 cards.

### Task 711: `implemented_not_verified`

- Definition: Create one canonical project tracker for all Arc implementation tasks.
- Source: `Arc.md:12843`
- Status source: `docs/task-audit-1-770.json`

### Task 712: `implemented_not_verified`

- Definition: Import and preserve every existing task ID from 1 through 710.
- Source: `Arc.md:12844`
- Status source: `docs/task-audit-1-770.json`

### Task 713: `verified`

- Definition: Verify that the global task sequence has no missing or duplicate IDs.
- Source: `Arc.md:12845`
- Status source: `docs/task-audit-1-770.json`

### Task 714: `partially_implemented`

- Definition: Map every task to its owning part, phase, subsystem, and prerequisite tasks.
- Source: `Arc.md:12846`
- Status source: `docs/task-audit-1-770.json`

### Task 715: `verified`

- Definition: Add the required task status vocabulary and evidence fields.
- Source: `Arc.md:12847`
- Status source: `docs/task-audit-1-770.json`

### Task 716: `not_started`

- Definition: Add dependency-aware phase exit gates to the tracker.
- Source: `Arc.md:12848`
- Status source: `docs/task-audit-1-770.json`

### Task 717: `implemented_not_verified`

- Definition: Define a change process for splitting, deferring, and superseding tasks without renumbering.
- Source: `Arc.md:12849`
- Status source: `docs/task-audit-1-770.json`

### Task 718: `implemented_not_verified`

- Definition: Link implementation artifacts, tests, reviews, and decisions to their task records.
- Source: `Arc.md:12850`
- Status source: `docs/task-audit-1-770.json`

### Task 719: `not_started`

- Definition: Add a release dashboard showing completed, verified, blocked, and deferred work.
- Source: `Arc.md:12851`
- Status source: `docs/task-audit-1-770.json`

### Task 720: `verified`

- Definition: Audit the tracker against the Markdown master roadmap.
- Source: `Arc.md:12852`
- Status source: `docs/task-audit-1-770.json`

## Phase AY — analysis manager and pass infrastructure

Source: Part XXXIX, `Arc.md:12855`. Task cards 721–730; 10 cards.

### Task 721: `not_started`

- Definition: Define versioned analysis interfaces and result ownership.
- Source: `Arc.md:12857`
- Status source: `docs/task-audit-1-770.json`

### Task 722: `not_started`

- Definition: Implement control-flow graph and dominator analyses.
- Source: `Arc.md:12858`
- Status source: `docs/task-audit-1-770.json`

### Task 723: `not_started`

- Definition: Implement loop discovery and loop-nest metadata.
- Source: `Arc.md:12859`
- Status source: `docs/task-audit-1-770.json`

### Task 724: `not_started`

- Definition: Implement liveness and reaching-definition analyses.
- Source: `Arc.md:12860`
- Status source: `docs/task-audit-1-770.json`

### Task 725: `not_started`

- Definition: Implement conservative alias and memory-effect analyses.
- Source: `Arc.md:12861`
- Status source: `docs/task-audit-1-770.json`

### Task 726: `not_started`

- Definition: Connect ownership, borrow, lifetime, and initialization facts to analysis results.
- Source: `Arc.md:12862`
- Status source: `docs/task-audit-1-770.json`

### Task 727: `not_started`

- Definition: Implement analysis dependency tracking and invalidation.
- Source: `Arc.md:12863`
- Status source: `docs/task-audit-1-770.json`

### Task 728: `not_started`

- Definition: Define stable pass descriptors and pass identifiers.
- Source: `Arc.md:12864`
- Status source: `docs/task-audit-1-770.json`

### Task 729: `not_started`

- Definition: Implement deterministic pass scheduling and pipeline serialization.
- Source: `Arc.md:12865`
- Status source: `docs/task-audit-1-770.json`

### Task 730: `not_started`

- Definition: Add pre-pass and post-pass verifier integration.
- Source: `Arc.md:12866`
- Status source: `docs/task-audit-1-770.json`

## Phase AZ — baseline optimization engine

Source: Part XXXIX, `Arc.md:12869`. Task cards 731–740; 10 cards.

### Task 731: `not_started`

- Definition: Implement a no-transform baseline pipeline with complete verifier coverage.
- Source: `Arc.md:12871`
- Status source: `docs/task-audit-1-770.json`

### Task 732: `not_started`

- Definition: Implement constant folding using canonical Arc semantic helpers.
- Source: `Arc.md:12872`
- Status source: `docs/task-audit-1-770.json`

### Task 733: `not_started`

- Definition: Implement constant propagation with explicit control-flow joins.
- Source: `Arc.md:12873`
- Status source: `docs/task-audit-1-770.json`

### Task 734: `not_started`

- Definition: Implement safe algebraic simplification under Arc numeric rules.
- Source: `Arc.md:12874`
- Status source: `docs/task-audit-1-770.json`

### Task 735: `not_started`

- Definition: Implement local value numbering with effect-aware invalidation.
- Source: `Arc.md:12875`
- Status source: `docs/task-audit-1-770.json`

### Task 736: `not_started`

- Definition: Implement redundant load elimination only with valid alias and memory facts.
- Source: `Arc.md:12876`
- Status source: `docs/task-audit-1-770.json`

### Task 737: `not_started`

- Definition: Implement dead-store elimination with observable-effect checks.
- Source: `Arc.md:12877`
- Status source: `docs/task-audit-1-770.json`

### Task 738: `not_started`

- Definition: Implement dead-code elimination that preserves cleanup and security effects.
- Source: `Arc.md:12878`
- Status source: `docs/task-audit-1-770.json`

### Task 739: `not_started`

- Definition: Add per-pass enable/disable controls for compiler diagnosis.
- Source: `Arc.md:12879`
- Status source: `docs/task-audit-1-770.json`

### Task 740: `not_started`

- Definition: Add differential tests for every baseline pass.
- Source: `Arc.md:12880`
- Status source: `docs/task-audit-1-770.json`

## Phase BA — interprocedural and specialization engine

Source: Part XXXIX, `Arc.md:12883`. Task cards 741–750; 10 cards.

### Task 741: `not_started`

- Definition: Implement versioned call-graph construction.
- Source: `Arc.md:12885`
- Status source: `docs/task-audit-1-770.json`

### Task 742: `not_started`

- Definition: Implement validated internal function effect summaries.
- Source: `Arc.md:12886`
- Status source: `docs/task-audit-1-770.json`

### Task 743: `not_started`

- Definition: Implement dead internal function elimination under linkage rules.
- Source: `Arc.md:12887`
- Status source: `docs/task-audit-1-770.json`

### Task 744: `not_started`

- Definition: Implement proven devirtualization.
- Source: `Arc.md:12888`
- Status source: `docs/task-audit-1-770.json`

### Task 745: `not_started`

- Definition: Implement guarded speculative devirtualization with fallback.
- Source: `Arc.md:12889`
- Status source: `docs/task-audit-1-770.json`

### Task 746: `not_started`

- Definition: Implement bounded inlining with compile-time and code-growth budgets.
- Source: `Arc.md:12890`
- Status source: `docs/task-audit-1-770.json`

### Task 747: `not_started`

- Definition: Implement constant argument propagation across eligible calls.
- Source: `Arc.md:12891`
- Status source: `docs/task-audit-1-770.json`

### Task 748: `not_started`

- Definition: Implement generic specialization with recursion and growth limits.
- Source: `Arc.md:12892`
- Status source: `docs/task-audit-1-770.json`

### Task 749: `not_started`

- Definition: Add cross-module optimization eligibility checks.
- Source: `Arc.md:12893`
- Status source: `docs/task-audit-1-770.json`

### Task 750: `not_started`

- Definition: Verify ABI, visibility, FFI, panic, exception, and destruction behavior after transformations.
- Source: `Arc.md:12894`
- Status source: `docs/task-audit-1-770.json`

## Phase BB — loop, memory, and target-aware engine

Source: Part XXXIX, `Arc.md:12897`. Task cards 751–760; 10 cards.

### Task 751: `not_started`

- Definition: Implement canonical loop discovery and induction-variable facts.
- Source: `Arc.md:12899`
- Status source: `docs/task-audit-1-770.json`

### Task 752: `not_started`

- Definition: Implement dependence analysis for supported loop forms.
- Source: `Arc.md:12900`
- Status source: `docs/task-audit-1-770.json`

### Task 753: `not_started`

- Definition: Implement safe loop-invariant code motion.
- Source: `Arc.md:12901`
- Status source: `docs/task-audit-1-770.json`

### Task 754: `not_started`

- Definition: Implement strength reduction and bounded loop unrolling.
- Source: `Arc.md:12902`
- Status source: `docs/task-audit-1-770.json`

### Task 755: `not_started`

- Definition: Implement memory optimization using escape and alias facts.
- Source: `Arc.md:12903`
- Status source: `docs/task-audit-1-770.json`

### Task 756: `not_started`

- Definition: Implement safe stack-slot reuse and temporary-copy elimination.
- Source: `Arc.md:12904`
- Status source: `docs/task-audit-1-770.json`

### Task 757: `not_started`

- Definition: Implement scalar replacement for proven non-escaping aggregates.
- Source: `Arc.md:12905`
- Status source: `docs/task-audit-1-770.json`

### Task 758: `not_started`

- Definition: Add target descriptions for the first officially supported architecture and ABI.
- Source: `Arc.md:12906`
- Status source: `docs/task-audit-1-770.json`

### Task 759: `not_started`

- Definition: Implement target-aware instruction selection and legal cost modeling.
- Source: `Arc.md:12907`
- Status source: `docs/task-audit-1-770.json`

### Task 760: `not_started`

- Definition: Add SIMD lowering for the first documented CPU feature set with scalar fallback.
- Source: `Arc.md:12908`
- Status source: `docs/task-audit-1-770.json`

## Phase BC — cache, benchmarking, and Arc 2.0 integration

Source: Part XXXIX, `Arc.md:12911`. Task cards 761–770; 10 cards.

### Task 761: `not_started`

- Definition: Define complete content-addressed optimization cache keys.
- Source: `Arc.md:12913`
- Status source: `docs/task-audit-1-770.json`

### Task 762: `not_started`

- Definition: Implement atomic cache writes and corruption recovery.
- Source: `Arc.md:12914`
- Status source: `docs/task-audit-1-770.json`

### Task 763: `not_started`

- Definition: Add cache invalidation and warm/cold reproducibility tests.
- Source: `Arc.md:12915`
- Status source: `docs/task-audit-1-770.json`

### Task 764: `not_started`

- Definition: Implement structured optimization reports.
- Source: `Arc.md:12916`
- Status source: `docs/task-audit-1-770.json`

### Task 765: `not_started`

- Definition: Build the benchmark corpus for compile time, runtime, memory, and binary size.
- Source: `Arc.md:12917`
- Status source: `docs/task-audit-1-770.json`

### Task 766: `not_started`

- Definition: Add statistically reviewed performance-regression detection.
- Source: `Arc.md:12918`
- Status source: `docs/task-audit-1-770.json`

### Task 767: `not_started`

- Definition: Integrate the pass manager with all five optimization profiles.
- Source: `Arc.md:12919`
- Status source: `docs/task-audit-1-770.json`

### Task 768: `not_started`

- Definition: Verify that every security mode retains mandatory safety checks.
- Source: `Arc.md:12920`
- Status source: `docs/task-audit-1-770.json`

### Task 769: `not_started`

- Definition: Run full optimized/unoptimized and cache/no-cache differential suites.
- Source: `Arc.md:12921`
- Status source: `docs/task-audit-1-770.json`

### Task 770: `not_started`

- Definition: Publish the Arc 2.0 implementation evidence report and known limitations.
- Source: `Arc.md:12922`
- Status source: `docs/task-audit-1-770.json`

## Phase BD — self-hosting policy and architecture decisions

Source: Part XL, `Arc.md:13124`. Task cards 771–780; 10 cards.

### Task 771: `verified`

- Definition: Adopt the mandatory self-hosting requirement as a normative Arc architecture rule.
- Source: `Arc.md:13126`
- Status source: `docs/task-tracker.md`

### Task 772: `verified`

- Definition: Define and publish the temporary bootstrap exception and its termination criteria.
- Source: `Arc.md:13127`
- Status source: `docs/task-tracker.md`

### Task 773: `verified`

- Definition: Create the host-language dependency register and assign ownership for every bootstrap-only component.
- Source: `Arc.md:13128`
- Status source: `docs/task-tracker.md`

### Task 774: `verified`

- Definition: Evaluate bootstrap host-language candidates using the criteria in Section 411.
- Source: `Arc.md:13129`
- Status source: `docs/task-tracker.md`

### Task 775: `verified`

- Definition: Record the selected bootstrap language, compiler toolchain, supported host platforms, and rationale in an architecture decision record.
- Source: `Arc.md:13130`
- Status source: `docs/task-tracker.md`

### Task 776: `verified`

- Definition: Decide whether the initial native backend uses LLVM, another low-level backend, or a project-owned code generator; disclose the tradeoffs and dependency boundary.
- Source: `Arc.md:13131`
- Status source: `docs/task-tracker.md`

### Task 777: `implemented_not_verified`

- Definition: Define the first supported Arc language subset that is sufficient to build useful native programs.
- Source: `Arc.md:13132`
- Status source: `docs/task-tracker.md`

### Task 778: `verified`

- Definition: Define the first officially supported host platform, target architecture, operating system, and ABI.
- Source: `Arc.md:13133`
- Status source: `docs/task-tracker.md`

### Task 779: `verified`

- Definition: Define compiler ownership boundaries and external-infrastructure replacement rules.
- Source: `Arc.md:13134`
- Status source: `docs/task-tracker.md`

### Task 780: `verified`

- Definition: Approve the bootstrap-to-self-hosting stage plan and publish measurable exit criteria.
- Source: `Arc.md:13135`
- Status source: `docs/task-tracker.md`

## Phase BE — bootstrap repository and build foundation

Source: Part XL, `Arc.md:13138`. Task cards 781–790; 10 cards.

### Task 781: `verified`

- Definition: Create the canonical Arc compiler repository layout.
- Source: `Arc.md:13140`
- Status source: `docs/task-tracker.md`

### Task 782: `verified`

- Definition: Separate compiler source, runtime source, standard library, tests, documentation, tools, and generated artifacts.
- Source: `Arc.md:13141`
- Status source: `docs/task-tracker.md`

### Task 783: `verified`

- Definition: Establish a deterministic build-system entry point and documented build commands.
- Source: `Arc.md:13142`
- Status source: `docs/task-tracker.md`

### Task 784: `partially_implemented`

- Definition: Pin compiler, linker, backend, and build-tool versions.
- Source: `Arc.md:13143`
- Status source: `docs/task-tracker.md`

### Task 785: `partially_implemented`

- Definition: Add host-platform detection and explicit target selection.
- Source: `Arc.md:13144`
- Status source: `docs/task-tracker.md`

### Task 786: `implemented_not_verified`

- Definition: Add continuous integration for formatting, static checks, unit tests, integration tests, and compiler builds.
- Source: `Arc.md:13145`
- Status source: `docs/task-tracker.md`

### Task 787: `verified`

- Definition: Add source provenance and dependency inventory for bootstrap components.
- Source: `Arc.md:13146`
- Status source: `docs/task-tracker.md`

### Task 788: `verified`

- Definition: Implement clean-build and reproducible-build checks for the bootstrap compiler.
- Source: `Arc.md:13147`
- Status source: `docs/task-tracker.md`

### Task 789: `verified`

- Definition: Add compiler version, target, feature, and build-configuration reporting.
- Source: `Arc.md:13148`
- Status source: `docs/task-tracker.md`

### Task 790: `verified`

- Definition: Document contributor workflow, code review, issue triage, and release branching.
- Source: `Arc.md:13149`
- Status source: `docs/task-tracker.md`

## Phase BF — bootstrap front end

Source: Part XL, `Arc.md:13152`. Task cards 791–800; 10 cards.

### Task 791: `implemented_not_verified`

- Definition: Implement the canonical source-file loader and encoding validation.
- Source: `Arc.md:13154`
- Status source: `docs/task-tracker.md`

### Task 792: `partially_implemented`

- Definition: Implement source buffers, file identities, line maps, and byte-offset source spans.
- Source: `Arc.md:13155`
- Status source: `docs/task-tracker.md`

### Task 793: `implemented_not_verified`

- Definition: Implement the canonical token-kind inventory and token representation.
- Source: `Arc.md:13156`
- Status source: `docs/task-tracker.md`

### Task 794: `implemented_not_verified`

- Definition: Implement the Arc lexer for the declared initial syntax subset.
- Source: `Arc.md:13157`
- Status source: `docs/task-tracker.md`

### Task 795: `partially_implemented`

- Definition: Add lexer diagnostics for malformed literals, escapes, comments, and invalid characters.
- Source: `Arc.md:13158`
- Status source: `docs/task-tracker.md`

### Task 796: `implemented_not_verified`

- Definition: Implement parser infrastructure and the normative grammar for the initial subset.
- Source: `Arc.md:13159`
- Status source: `docs/task-tracker.md`

### Task 797: `implemented_not_verified`

- Definition: Implement AST nodes with source-span preservation.
- Source: `Arc.md:13160`
- Status source: `docs/task-tracker.md`

### Task 798: `implemented_not_verified`

- Definition: Implement parser diagnostics, synchronization, and bounded error recovery.
- Source: `Arc.md:13161`
- Status source: `docs/task-tracker.md`

### Task 799: `partially_implemented`

- Definition: Add golden lexer and parser tests for valid, invalid, and adversarial source.
- Source: `Arc.md:13162`
- Status source: `docs/task-tracker.md`

### Task 800: `implemented_not_verified`

- Definition: Verify that the bootstrap front end follows the syntax authority in Part XXXV.
- Source: `Arc.md:13163`
- Status source: `docs/task-tracker.md`

## Phase BG — semantic core and reference behavior

Source: Part XL, `Arc.md:13166`. Task cards 801–810; 10 cards.

### Task 801: `deferred`

- Definition: Implement module identity, import resolution, and dependency-cycle diagnostics.
- Source: `Arc.md:13168`
- Status source: `docs/task-tracker.md`

### Task 802: `implemented_not_verified`

- Definition: Implement lexical scopes, symbol tables, and name resolution.
- Source: `Arc.md:13169`
- Status source: `docs/task-tracker.md`

### Task 803: `partially_implemented`

- Definition: Implement canonical type identities and built-in type registration.
- Source: `Arc.md:13170`
- Status source: `docs/task-tracker.md`

### Task 804: `implemented_not_verified`

- Definition: Implement type checking for declarations, expressions, calls, and returns in the initial subset.
- Source: `Arc.md:13171`
- Status source: `docs/task-tracker.md`

### Task 805: `implemented_not_verified`

- Definition: Implement explicit conversion checking using Arc's `expression -> Type` syntax.
- Source: `Arc.md:13172`
- Status source: `docs/task-tracker.md`

### Task 806: `partially_implemented`

- Definition: Implement access-control and declaration validation for supported modifiers.
- Source: `Arc.md:13173`
- Status source: `docs/task-tracker.md`

### Task 807: `partially_implemented`

- Definition: Implement definite initialization and basic control-flow validation.
- Source: `Arc.md:13174`
- Status source: `docs/task-tracker.md`

### Task 808: `implemented_not_verified`

- Definition: Implement a reference evaluator for the initial language subset to serve as a semantic oracle.
- Source: `Arc.md:13175`
- Status source: `docs/task-tracker.md`

### Task 809: `implemented_not_verified`

- Definition: Add compile-fail tests for invalid programs and expected diagnostic identifiers.
- Source: `Arc.md:13176`
- Status source: `docs/task-tracker.md`

### Task 810: `blocked`

- Definition: Differentially compare reference-evaluator behavior with native compiled program behavior.
- Source: `Arc.md:13177`
- Status source: `docs/task-tracker.md`

## Phase BH — IR, verifier, and native executable path

Source: Part XL, `Arc.md:13180`. Task cards 811–820; 10 cards.

### Task 811: `not_started`

- Definition: Implement typed HIR construction from the validated AST.
- Source: `Arc.md:13182`
- Status source: `docs/task-tracker.md`

### Task 812: `completed_out_of_sequence`

- Definition: Implement MIR construction with explicit control-flow blocks and terminators.
- Source: `Arc.md:13183`
- Status source: `docs/task-tracker.md`

### Task 813: `partially_implemented`

- Definition: Implement IR type, dominance, control-flow, and operand verifiers appropriate to each IR.
- Source: `Arc.md:13184`
- Status source: `docs/task-tracker.md`

### Task 814: `blocked`

- Definition: Implement lowering from MIR to the selected native backend interface.
- Source: `Arc.md:13185`
- Status source: `docs/task-tracker.md`

### Task 815: `blocked`

- Definition: Implement target and ABI validation before code generation.
- Source: `Arc.md:13186`
- Status source: `docs/task-tracker.md`

### Task 816: `not_started`

- Definition: Implement object-file generation through the declared backend.
- Source: `Arc.md:13187`
- Status source: `docs/task-tracker.md`

### Task 817: `blocked`

- Definition: Integrate the platform linker and collect linker diagnostics.
- Source: `Arc.md:13188`
- Status source: `docs/task-tracker.md`

### Task 818: `not_started`

- Definition: Define the canonical `.arcbin` package and its native executable payload rules.
- Source: `Arc.md:13189`
- Status source: `docs/task-tracker.md`

### Task 819: `blocked`

- Definition: Add end-to-end tests that compile Arc source into runnable native executables.
- Source: `Arc.md:13190`
- Status source: `docs/task-tracker.md`

### Task 820: `not_started`

- Definition: Verify that no high-level-language transpilation occurs in the ordinary compilation path.
- Source: `Arc.md:13191`
- Status source: `docs/task-tracker.md`

## Phase BI — minimal runtime and first working Arc program

Source: Part XL, `Arc.md:13194`. Task cards 821–830; 10 cards.

### Task 821: `not_started`

- Definition: Define the initial runtime ABI and compiler/runtime compatibility identifier.
- Source: `Arc.md:13196`
- Status source: `docs/task-tracker.md`

### Task 822: `not_started`

- Definition: Implement process entry and the documented `main` signature and return behavior.
- Source: `Arc.md:13197`
- Status source: `docs/task-tracker.md`

### Task 823: `not_started`

- Definition: Implement the initial `print` built-in and standard-output handling.
- Source: `Arc.md:13198`
- Status source: `docs/task-tracker.md`

### Task 824: `not_started`

- Definition: Implement the minimal string representation and literal support needed by the initial subset.
- Source: `Arc.md:13199`
- Status source: `docs/task-tracker.md`

### Task 825: `not_started`

- Definition: Implement integer operations with the normative overflow and division behavior.
- Source: `Arc.md:13200`
- Status source: `docs/task-tracker.md`

### Task 826: `not_started`

- Definition: Implement runtime error and panic reporting for the supported subset.
- Source: `Arc.md:13201`
- Status source: `docs/task-tracker.md`

### Task 827: `not_started`

- Definition: Implement the initial core library module and its compiler/runtime linkage.
- Source: `Arc.md:13202`
- Status source: `docs/task-tracker.md`

### Task 828: `blocked`

- Definition: Compile and run the canonical arithmetic sample that declares `a = 10`, `b = 20`, computes `result = a + b`, prints it, and returns zero.
- Source: `Arc.md:13203`
- Status source: `docs/task-tracker.md`

### Task 829: `blocked`

- Definition: Assert that the sample prints `30` and exits with status zero.
- Source: `Arc.md:13204`
- Status source: `docs/task-tracker.md`

### Task 830: `blocked`

- Definition: Add clean-machine execution tests that do not require a foreign high-level-language runtime.
- Source: `Arc.md:13205`
- Status source: `docs/task-tracker.md`

## Phase BJ — Arc-written compiler foundation

Source: Part XL, `Arc.md:13208`. Task cards 831–840; 10 cards.

### Task 831: `not_started`

- Definition: Implement Arc language features required to express the compiler's own core data structures and algorithms.
- Source: `Arc.md:13210`
- Status source: `docs/task-tracker.md`

### Task 832: `not_started`

- Definition: Add standard-library support required by compiler source, including file access, collections, strings, and diagnostics.
- Source: `Arc.md:13211`
- Status source: `docs/task-tracker.md`

### Task 833: `not_started`

- Definition: Implement the Arc-written lexer using Arc source.
- Source: `Arc.md:13212`
- Status source: `docs/task-tracker.md`

### Task 834: `not_started`

- Definition: Implement the Arc-written parser and AST using Arc source.
- Source: `Arc.md:13213`
- Status source: `docs/task-tracker.md`

### Task 835: `not_started`

- Definition: Implement the Arc-written name resolver and type checker for the compiler's supported subset.
- Source: `Arc.md:13214`
- Status source: `docs/task-tracker.md`

### Task 836: `not_started`

- Definition: Implement Arc-written typed HIR/MIR construction and verification.
- Source: `Arc.md:13215`
- Status source: `docs/task-tracker.md`

### Task 837: `not_started`

- Definition: Implement Arc-written native-backend integration or Arc-owned bindings to the declared low-level backend.
- Source: `Arc.md:13216`
- Status source: `docs/task-tracker.md`

### Task 838: `not_started`

- Definition: Compile each Arc-written compiler component with the bootstrap compiler and run its component tests.
- Source: `Arc.md:13217`
- Status source: `docs/task-tracker.md`

### Task 839: `not_started`

- Definition: Track compiler implementation coverage by source module and clearly separate Arc source from bootstrap host-language code.
- Source: `Arc.md:13218`
- Status source: `docs/task-tracker.md`

### Task 840: `not_started`

- Definition: Publish the first Arc-written compiler prototype and its unsupported-feature list.
- Source: `Arc.md:13219`
- Status source: `docs/task-tracker.md`

## Phase BK — self-compilation and bootstrap replacement

Source: Part XL, `Arc.md:13222`. Task cards 841–850; 10 cards.

### Task 841: `not_started`

- Definition: Extend the Arc-written compiler until it can compile all source files needed for its own build.
- Source: `Arc.md:13224`
- Status source: `docs/task-tracker.md`

### Task 842: `not_started`

- Definition: Compile the Arc-written compiler with the bootstrap compiler.
- Source: `Arc.md:13225`
- Status source: `docs/task-tracker.md`

### Task 843: `not_started`

- Definition: Run the resulting compiler against the complete Arc compiler source tree.
- Source: `Arc.md:13226`
- Status source: `docs/task-tracker.md`

### Task 844: `not_started`

- Definition: Compare diagnostics, generated artifacts, and runtime behavior between bootstrap and Arc-built compilers.
- Source: `Arc.md:13227`
- Status source: `docs/task-tracker.md`

### Task 845: `not_started`

- Definition: Implement deterministic compiler version and build metadata in self-hosted builds.
- Source: `Arc.md:13228`
- Status source: `docs/task-tracker.md`

### Task 846: `not_started`

- Definition: Run at least two successive self-compilation generations and record their results.
- Source: `Arc.md:13229`
- Status source: `docs/task-tracker.md`

### Task 847: `not_started`

- Definition: Resolve semantic, code-generation, runtime, and reproducibility differences between generations.
- Source: `Arc.md:13230`
- Status source: `docs/task-tracker.md`

### Task 848: `not_started`

- Definition: Remove bootstrap-only compiler modules when Arc-written replacements pass their acceptance tests.
- Source: `Arc.md:13231`
- Status source: `docs/task-tracker.md`

### Task 849: `not_started`

- Definition: Verify that clean builds no longer require the host-language compiler source implementation.
- Source: `Arc.md:13232`
- Status source: `docs/task-tracker.md`

### Task 850: `not_started`

- Definition: Publish the self-hosting evidence report and remaining foreign-language adapter inventory.
- Source: `Arc.md:13233`
- Status source: `docs/task-tracker.md`

## Phase BL — self-hosted compiler assurance and release integration

Source: Part XL, `Arc.md:13236`. Task cards 851–860; 10 cards.

### Task 851: `not_started`

- Definition: Run the complete syntax and semantic conformance suite against bootstrap and self-hosted compilers.
- Source: `Arc.md:13238`
- Status source: `docs/task-tracker.md`

### Task 852: `not_started`

- Definition: Run ownership, borrowing, lifetime, initialization, and unsafe-boundary compile-fail suites.
- Source: `Arc.md:13239`
- Status source: `docs/task-tracker.md`

### Task 853: `not_started`

- Definition: Run IR verifier, optimizer differential, and native execution suites against self-hosted builds.
- Source: `Arc.md:13240`
- Status source: `docs/task-tracker.md`

### Task 854: `not_started`

- Definition: Fuzz the self-hosted lexer, parser, module loader, IR reader, and compiler interfaces.
- Source: `Arc.md:13241`
- Status source: `docs/task-tracker.md`

### Task 855: `not_started`

- Definition: Test compiler crash resistance, resource limits, cache integrity, and malformed package handling.
- Source: `Arc.md:13242`
- Status source: `docs/task-tracker.md`

### Task 856: `not_started`

- Definition: Verify clean builds on every officially supported host platform.
- Source: `Arc.md:13243`
- Status source: `docs/task-tracker.md`

### Task 857: `not_started`

- Definition: Verify target-specific ABI, linker, runtime, and executable packaging behavior.
- Source: `Arc.md:13244`
- Status source: `docs/task-tracker.md`

### Task 858: `not_started`

- Definition: Audit remaining host-language adapters and confirm they do not implement Arc language semantics.
- Source: `Arc.md:13245`
- Status source: `docs/task-tracker.md`

### Task 859: `not_started`

- Definition: Publish the compiler's exact self-hosting status, dependency inventory, test evidence, and limitations.
- Source: `Arc.md:13246`
- Status source: `docs/task-tracker.md`

### Task 860: `not_started`

- Definition: Make self-hosting a mandatory release checklist item for the first complete public compiler release.
- Source: `Arc.md:13247`
- Status source: `docs/task-tracker.md`
