<!-- SPDX-License-Identifier: Apache-2.0 -->

# Global Task 101 — deterministic fixture-corpus tokenization

Status: verified

## Exact authoritative definition

`Arc.md` defines Global Task 101 at `Arc.md:8065` as:

> Verify that tokenizing the entire valid and invalid fixture corpus is deterministic.

The task is a verification milestone. It does not redefine Arc's authoritative
syntax or type-system specifications, and it does not authorize treating the
temporary Python Stage 0 bootstrap as Arc's permanent compiler.

## Corpus boundary

The check covers every `.Arc` file under the two authoritative fixture roots:

- `fixtures/valid/`: the 100 valid grammar fixtures delivered by Task 67;
- `fixtures/invalid/`: 105 files, consisting of the 100 Task 68 fixtures plus
  the five earlier invalid fixtures retained by the repository.

The complete corpus therefore contains 205 files. The five legacy invalid
fixtures are intentionally included; a future fixture may not silently fall
outside the Task 101 check merely because it predates Task 68. The separate
`tests/golden` lexical and token-snapshot fixtures and `examples/` are useful
corpora for their own tasks, but are not substituted for the Task 67/68
valid/invalid fixture corpus here.

## Determinism contract

`scripts/check_fixture_tokenization_determinism.py` discovers the two roots in
relative POSIX-path order. For every fixture it performs two independent runs:

1. load the file through Arc's canonical UTF-8/LF source policy;
2. construct a fresh `SourceFile` with the portable repository-relative
   identity;
3. tokenize through the public `SourceFile -> DiagnosticBag -> Lexer` seam;
4. serialize tokens with the existing `arc-token-stream-v1` canonical
   serializer and diagnostics with `DiagnosticBag.as_json()`; and
5. compare both streams byte-for-byte.

The runner also requires one final EOF token in each run and checks every token
and diagnostic span against character and UTF-8 byte bounds. It records stable
SHA-256 digests over the ordered corpus output. No parser, type checker,
evaluator, IR lowering, or native code-generation result is used as evidence
for this lexer task.

## Test-first evidence

`tests/test_task_101_tokenization_determinism.py` was added before the manifest,
record, and runner were complete. Its initial focused run was intentionally
red: all four tests failed because the Task 101 record was missing. The green
focused run passes 4/4 and requires the exact authority, complete corpus
counts, two independent canonical passes, stable digests, EOF/span invariants,
and the explicit Stage 0/reference-evaluator boundary.

## Local verification before promotion

- `python -m unittest tests.test_task_101_tokenization_determinism -q`:
  4/4 passed.
- `python -m unittest discover -s tests -q`: 487 tests passed in 517.475
  seconds with `OK` and no failures.
- `python scripts/check_fixture_tokenization_determinism.py`: 205 fixtures,
  4,575 tokens, 30 diagnostics, two deterministic passes, zero mismatches,
  zero source-load failures, zero invariant failures, and expected digest match.
- `python scripts/generate_task_audit.py`: emitted 770 individual task records
  and classified Task 101 as `implemented_not_verified` before the public
  parity cycle. Documentation links passed `checked=207 local_links=53
  errors=0`; Stage 0 build manifest passed with `native_output=false`; toolchain
  validation passed with native status honestly `blocked`; compiler bytecode
  compilation passed; and `git diff --check` passed.
- Independent public remote-clone reproduction of implementation commit
  `ca68449d7918f2198437722988cf5e5bf8f84396` passed with
  `all_checks_passed=true`, 141/141 checks, `clean_git_clone=true`,
  `clean_tree_after_checks=true`, a remote complete suite of 487 tests in
  60.989 seconds with two expected skips, Task 101 focused 4/4, generated
  audit output with 770 records, and documentation `checked=207 local_links=53
  errors=0`.

## Verification boundary

Task 101 is `verified`: its source, focused tests, complete local gates,
generated audit, pushed implementation commit, and independent public
remote-clone reproduction all pass. The verified scope is lexer tokenization and
diagnostic determinism only. It does not claim native compilation,
evaluator/compiler equivalence, permanent Python, or Arc self-hosting. The
reference evaluator remains separate from compiler/native compilation.

Task 100 was already verified; Task 102 is now the next global task. No Task
102 implementation is included in this record.

## Verified evidence

Implementation commit: `ca68449d7918f2198437722988cf5e5bf8f84396`.
Verified-state commit: `3eca909606a4cacae0a66ffe1dc3077e72ed68d5`.
The public gate independently cloned `https://github.com/Dev-Akie/Arc.git` at
the implementation revision and passed all 141 recorded checks. The same
verified-state revision was then independently cloned and passed all 141
checks; its final remote complete suite passed 487 tests in 60.831 seconds
with two expected skips, Task 101 focused 4/4, generated audit 770 records,
and documentation `checked=207 local_links=53 errors=0`.
