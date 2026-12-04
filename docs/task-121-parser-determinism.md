<!-- SPDX-License-Identifier: Apache-2.0 -->

# Global Task 121 — parser determinism and AST equivalence

**Authoritative definition (`Arc.md:8094`):** “Verify parser determinism and AST equivalence across repeated runs.”

**Status:** `verified`

## Scope and method

The check runs the Stage 0 lexer and parser directly in two fresh Python
processes with `PYTHONHASHSEED=0` and `PYTHONHASHSEED=120121`. Python remains
the temporary Python Stage 0 bootstrap only. The separate reference evaluator
is not called; neither compiler IR nor native code generation is involved.
This is not native compilation, and the long-term Arc-written self-hosted
compiler remains required.

The parser-only corpus reuses prior verified evidence instead of inventing a
second grammar:

- Task 118 positive matrix: all 88 named grammar productions and 93 valid
  examples.
- Task 119 negative matrix: all five required malformed-syntax categories and
  15 invalid examples.
- Total: 108 deterministic cases.

Each process records three independent SHA-256 digests per input:

1. Canonical AST structure from `ast_to_data`, which deliberately omits spans.
2. A recursive AST span tree containing node types, source identity, character
   and UTF-8 byte offsets, line/column endpoints, and lexemes.
3. Ordered diagnostics, including their rendered source locations and codes.

The check also verifies that each positive source parses without diagnostics,
each negative source remains rejected, and each negative case retains the
diagnostic code already specified by Task 119. Comparing spans separately is
necessary because the canonical AST serializer excludes them.

## Evidence

The test-first acceptance tests live in
`tests/test_task_121_parser_determinism.py`. The reproducible runner is
`scripts/check_parser_determinism.py`; it writes the per-case result to
`docs/task-121-parser-determinism-report.json`. Machine-readable scope and
verification state are in `docs/task-121-parser-determinism.json`, and
Decision 0063 records the design boundary.

The first red run was expected: five acceptance tests failed because the Task
121 record, manifest, report, runner, decision, and CI/reproduction/audit
registrations did not yet exist. Once the parser-only runner was added, the
determinism campaign passed:

```text
Task 121 parser determinism: 108 cases, 2 independent processes, 0 mismatches, 0 failures, all_cases_equivalent=True
```

## Verification results

- Focused Task121 suite: 5/5 tests passed.
- Parser regression slice (Task72 and Tasks118–121): 25/25 tests passed.
- Full suite: `python -m unittest discover -s tests -q` passed 655 tests in
  599.006 seconds (`OK`).
- Task25 focused governance suite: 11/11 tests passed during the requested
  hosted-state recheck.
- Audit generation: `python scripts/generate_task_audit.py` passed and emitted
  770 individual task records and a 64-phase/860-card board; both generated
  artifacts classify Task121 as `verified`.
- Documentation links: 247 checked, 53 local links, 0 errors.
- Stage0 manifest: passed and reports `native_output=false`.
- Toolchain lock: `lock_valid=true`; the x86-64 Linux/ELF assembler/linker is
  unavailable on this Windows host, so native output remains blocked.
- `python -m compileall -q compiler scripts tests`: passed.
- `git diff --check`: passed; repeated after final record synchronization.

Task121 changes no compiler implementation. They verify repeatable behavior at
the public Stage0 parser boundary only.

## Limitations

This corpus-backed two-process check demonstrates repeatability for the
verified Stage 0 parser inputs; it is not a mathematical proof over all possible
Arc source programs. It does not establish native compilation, native parser
determinism, evaluator equivalence, or self-hosting. The separate reference
evaluator remains a semantic oracle and is not used as the compiler.

**Next global task:** Task 122, only after Task 121 is verified and committed.
