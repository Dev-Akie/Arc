# Global Task 37 — numeric literal policy

Freeze numeric literal syntax, bases, separators, suffixes, exponents, and invalid literal diagnostics.

Status: `verified`

Authoritative definition: `Arc.md:7974`

> Freeze numeric literal syntax, bases, separators, suffixes, exponents, and
> invalid literal diagnostics.

## Decision

Arc 0.1 freezes decimal, binary (`0b`/`0B`), octal (`0o`/`0O`), and
hexadecimal (`0x`/`0X`) integer forms; decimal floating-point forms with
optional `e`/`E` exponents; separators only between digits in one run; and the
fixed-width suffix inventory `i8`, `i16`, `i32`, `i64`, `i128`, `u8`, `u16`,
`u32`, `u64`, `u128`, `f32`, and `f64`. Unsuffixed values use contextual type
and default to signed 64-bit `int` or `f64`-alias `float`. A leading sign is a
unary operator. Hexadecimal floating-point syntax and implicit octal from a
leading zero are not accepted.

The full normative extract, examples, relationships, misconceptions, and
diagnostic table are in `spec/numeric-literal-policy.md`.

## Requirement evidence

| Requirement | Evidence |
| --- | --- |
| Numeric bases | `lexer.py` recognizes decimal, binary, octal, and hexadecimal values and records `Token.numeric_base`; focused base/value tests. |
| Separators | Separator-aware digit-run validation rejects leading/trailing/doubled/adjacent-to-punctuation underscores; focused negative tests. |
| Floating forms and exponents | Decimal point/exponent grammar and decoded values in `lexer.py`; focused form/exponent tests. |
| Suffixes | Frozen suffix inventory, `Token`/`Literal` metadata, parser propagation, and explicit Stage 0 `ARC350` boundary. |
| Unary signs | Existing unary operator tokenization plus focused `-0x2A` test. |
| Invalid diagnostics | `ARC109` malformed literal, `ARC110` suffix, `ARC321` integer range, `ARC350` Stage 0 suffix, and `ARC352` non-finite float tests. |
| Source preservation | AST numeric spelling and formatter round-trip tests preserve bases and separators. |
| Reference behavior | Base/separator values are exercised through `run_source`; this is evaluator evidence only, not native compilation. |

## Implementation boundary

The temporary Python Stage 0 lexer/parser/checker now freezes and preserves
the numeric source contract. It executes unsuffixed `int`/`float` values and
the `i64`/`f64` aliases; other fixed-width suffixes are recognized but remain
explicitly rejected by the current checker until the fixed-width type and
numeric-literal implementation tasks complete. The reference evaluator stays
separate from compiler/native code generation. No native-output or
self-hosting claim follows from this task.

## Verification record

The focused test file was added before the implementation. Its initial red run
failed because the policy files, numeric metadata, approved bases, separators,
suffixes, and invalid-literal diagnostics were absent. After implementation,
`python -m unittest tests.test_task_37_numeric_policy -v` passed all 8 tests;
the combined Task 37/compiler/IR/roadmap slice passed 34 tests; and the
complete repository suite passed 197 tests. The audit generator emitted all
770 individual records with Task 37 `verified`, and the project-board
generator emitted all 64 phases and 860 task cards with Task 37 `verified`.
The final documentation-link, Stage 0, toolchain-lock, and `git diff --check`
results are recorded in the project audit and Obsidian progress entry. This
verification remains bounded to the temporary Python Stage 0 source contract;
it does not claim native compilation, a permanent Python implementation,
evaluator/native equivalence, or self-hosting.
