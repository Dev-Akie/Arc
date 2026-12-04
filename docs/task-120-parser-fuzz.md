<!-- SPDX-License-Identifier: Apache-2.0 -->

# Global Task 120 — parser fuzzing and hostile-input depth limits

**Status:** `verified`

## Exact authoritative definition

`Arc.md:8093` defines Task 120 as:

> Add parser fuzzing and enforce recursion/depth limits for hostile source input.

## Public seam and implementation

The bounded campaign exercises the Stage 0 source-to-parser boundary:
`SourceFile -> Lexer -> Parser`. It feeds deterministic arbitrary bytes
(decoded with UTF-8 replacement), Unicode scalar text, and four deliberately
nested Arc shapes through the real lexer and parser. It checks that parsing
returns a program without an uncaught host exception and that token, program,
and diagnostic spans remain tied to the original source and within character
and UTF-8 byte bounds.

The campaign is reproducible and bounded: 128 byte cases and 128 Unicode
cases, each no longer than 512 characters, with fixed seeds `120120` and
`120121`. Four additional hostile cases exercise 80 levels of grouping
parentheses, unary operators, right-associative assignments, and statement
blocks. This finite campaign is not an exhaustive or unbounded fuzzing claim.

The Stage 0 parser limits active recursive-descent nesting to 64 guarded
entries. Guarded constructs cover nested blocks, grouped expressions,
function-call arguments, array elements and indices, unary chains, binary
right-recursion, and right-associative assignments. Attempting to exceed the
limit produces compile-time parser diagnostic `ARC264` at the current token,
with message `maximum parser nesting depth of 64 exceeded`; existing parser
recovery then continues. Ordinary 24-level nesting remains accepted. This is a
temporary Stage 0 host-stack safety limit, not a native stack or ABI guarantee.

The grammar and type-system specifications are unchanged. The separate
reference evaluator's Task57 recursion limit is not used as a parser limit.
Python remains temporary Stage 0 (`native_output=false`); native code
generation and the Arc-written self-hosted compiler remain future requirements.

## Evidence matrix

| Requirement | Evidence | Verification |
| --- | --- | --- |
| Exact task and stable parser boundary | `Arc.md`, this record, `tests/test_task_120_parser_fuzz.py` | exact-definition test |
| Deterministic arbitrary-byte parsing | `tests/fuzz/parser_fuzz.py`, manifest seeds/bounds | 128 cases; repeatable report |
| Unicode-scalar parser fuzzing | same runner and manifest | 128 cases; repeatable report |
| Hostile recursive shapes | focused test and four campaign anchors | parentheses, unary, assignment, and block tests |
| Controlled parser depth outcome | `parser.py`, Decision 0062 | `ARC264` above depth 64; 24-level inputs pass |
| No uncaught exceptions and valid spans | runner report and tests | source identity plus character/UTF-8 span bounds |
| Honest implementation boundary | this record and Decision 0062 | temporary Python Stage 0 only; no native or self-hosting claim |

## Verification record

Test-first experiment: before the guard existed, 192 nested parentheses
raised an uncaught `RecursionError`; 192-level unary, assignment, and block
inputs lacked `ARC264`. After the change, the focused suite passes 7/7,
including all four hostile shapes and 24-level positive inputs. The bounded
campaign passes all 260 cases (128 byte, 128 Unicode, 4 hostile), observes
6,057 tokens and 37,927 diagnostics, and reports zero failures. The complete
suite passes 650 tests in 614.326 seconds (`OK`). Documentation links pass
245/53/0; Stage0 reports `native_output=false`; the toolchain lock is valid
with native output blocked on this Windows host; compileall and
`git diff --check` pass. Final audit generation emits 770 task records and a
64-phase/860-task board; the manifest, generated audit, and board all classify
Task120 `verified`. The verified-state commit is pending.

## Verification boundary

This verifies the temporary Python Stage 0 parser's bounded safety behavior.
It does not claim exhaustive fuzz coverage, native compiler behavior, native
stack guarantees, permanent Python, evaluator/native equivalence, or Arc
self-hosting.

**Next global task:** Task 121 — verify parser determinism and AST equivalence across repeated runs.

**Verified-state commit:** `dee9ae1bec7465ea8a289e2e966226d32400c2da` (`feat(parser): bound nesting and fuzz hostile inputs`).
