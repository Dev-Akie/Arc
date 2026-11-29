# ADR 0008: Temporary bootstrap host-language candidate evaluation

- Status: accepted for the temporary Stage 0 only
- Date: 2026-11-29
- Authority: `Arc.md`, Part XL, Section 411, Task 774

## Evaluation criteria

Candidates were compared for memory-safety posture, compiler implementation
ergonomics, native code-generation integration, cross-platform support,
debugging, package/tool maturity, and the cost of replacing the bootstrap with
Arc source. The choice is explicitly transitional; it does not relax Arc's
self-hosting requirement.

| Candidate | Strengths | Costs for this project | Decision |
|---|---|---|---|
| Python 3.13.17 | Available on the current host; fast iteration; strong text-processing and testing ergonomics; enough for the temporary front end and reference oracle | Memory safety is runtime-managed rather than a static guarantee; a high-level runtime is unsuitable as the final compiler dependency; native integration must be isolated | Selected for Stage 0 only |
| Rust | Strong memory-safety posture, native output, and good systems tooling | Rust/Cargo were not available on the current host; larger bootstrap setup and replacement cost for a compiler that must ultimately be written in Arc | Not selected for this bootstrap |
| C or C++ | Mature native and ABI/toolchain integration | No compiler toolchain was available on the current host; manual safety burden conflicts with the long-term safety goals; higher maintenance cost | Not selected for this bootstrap |
| Assembly | Direct target control and no high-level dependency | Not practical for a lexer/parser/type checker/evaluator bootstrap; target-specific and expensive to replace | Not selected |

## Evidence

The host verification recorded Python 3.13.17 as available. Rust/Cargo,
GCC, Clang, Go, and WSL were unavailable at this milestone. The existing
bootstrap source and tests therefore use Python's standard library and
`unittest`, with no external Python package dependency.

## Constraint

Python must not be used to translate Arc source into Python or another
high-level language. It may host the compiler front end, compiler-owned IR
contracts, and independent reference evaluator until the Arc-written
replacements satisfy the removal criteria in the dependency register.
