# Global Task 33 — whitespace, comments, and documentation comments

## Authoritative requirement

> Freeze whitespace, indentation significance (not significant), comments,
> documentation comments, and block-comment behavior.

Source: `Arc.md:7970`.

Exact definition: Freeze whitespace, indentation significance (not significant), comments, documentation comments, and block-comment behavior.

Current status: `verified`.

## Frozen Arc 0.1 lexical policy

### Whitespace and indentation

- The source loader has already normalized accepted line endings to `LF`.
- The lexer ignores ASCII space (`U+0020`), horizontal tab (`U+0009`), and
  `LF` (`U+000A`) between tokens.
- Indentation is not significant: it is stylistic. Arc has no indentation
  tokens, indentation stack,
  or off-side rule. Any number of spaces or tabs, including mixed indentation,
  has no effect on the token stream or block structure.
- Braces define blocks. Whitespace cannot create, close, or change a block.
- A raw `CR` is not a third whitespace spelling for source files: the Task 32
  source boundary rejects it as `ARC005` before lexing. Other unsupported
  control characters are not silently treated as whitespace; they receive the
  ordinary invalid-character diagnostic from the lexer.

### Ordinary line comments

- `//` starts an ordinary line comment unless the third character is `/`.
- The comment consumes every character through, but not including, the next
  `LF`, or through end-of-file when no final newline exists.
- The newline itself remains available to the whitespace scanner, so line
  accounting continues correctly.
- Line-comment markers inside a string or character literal are literal text;
  the literal scanner owns them after a quote has started.

### Ordinary block comments

- `/*` starts an ordinary block comment. Arc 0.1 reserves only `///` as
  documentation syntax, so `/** ... */` remains an ordinary block comment.
- The first subsequent `*/` closes the comment. Block comments are not nested;
  an inner `/*` is comment text and does not increase a nesting depth.
- Block comments may span lines and are removed from the token stream while
  their line/column traversal is preserved.
- If the end of the source is reached before `*/`, lexing emits stable
  diagnostic `ARC101` at the opening delimiter and returns the tokens scanned
  so far. It does not hang or invent a closing delimiter.
- Comment delimiters inside a string or character literal are literal text.

### Documentation comments

- `///` starts a documentation line comment. Its content is the remainder of
  that physical line after the three slashes and one optional leading ASCII
  space. The content is retained as the token value, rather than discarded.
- Consecutive `///` comments are retained in source order. The Stage 0 parser
  attaches their values as a tuple to the next function or variable
  declaration when no blank physical line occurs between the final comment and
  the declaration.
- A blank physical line (`LF` followed by optional spaces/tabs and another
  `LF`) breaks attachment. The documentation comment remains visible in the
  lexical token stream, but it is not attached to the later declaration.
- Ordinary comments on intervening nonblank lines do not create a blank-line
  boundary; the declaration can still receive the pending documentation.
- `/** ... */` is not a documentation comment in this edition. It follows the
  ordinary non-nesting block-comment rule above. A later edition may extend
  the documentation syntax only through an explicit roadmap decision.
- Documentation retention is a source/AST boundary only. A full documentation
  generator, link checker, and formatting-preservation guarantee belong to
  later tooling tasks. Retaining a comment does not claim those tools exist.

## Relationships and processing order

The lexical boundary is deterministic and has no indentation state:

```text
source bytes
    │ Task 32: UTF-8 + LF/CRLF source boundary
    ▼
canonical SourceFile.text
    │
    ├─ spaces/tabs/LF ─────────────── ignored whitespace
    ├─ /// ────────────────────────── DOC_COMMENT token, possible AST attachment
    ├─ // ─────────────────────────── ordinary line comment, discarded
    ├─ /* ... */ ──────────────────── ordinary block comment, discarded
    ├─ { ... } ────────────────────── parser-defined block structure
    └─ all other characters ───────── normal token or diagnostic
```

This ordering explains why `//` inside `"http://example"` is not a comment:
the string scanner handles the quote and its contents as one literal before
the lexer can inspect comment prefixes inside it.

## Practical examples

The following programs have the same non-comment token stream and the same
block structure:

```arc
public int main() { return 0; };
```

```arc

    public\tint main ( ) {
        // the indentation is only presentation
        return /* expression comment */ 0;
    };
```

Documentation attachment is explicit:

```arc
/// Returns the process exit code.
public int main() { return 0; };
```

The function receives documentation `("Returns the process exit code.",)`.
With a blank line, the lexical token remains but the AST declaration receives
an empty documentation tuple:

```arc
/// This is not attached.

public int main() { return 0; };
```

The first `*/` closes a non-nesting block comment:

```arc
public int main() { /* outer /* inner */ return 0; };
```

The `return` remains source code after the first closing delimiter. An input
ending in `/* never closes` produces `ARC101` instead of an infinite scan.

## Common mistakes and misconceptions

1. **Mistake: indentation controls Arc blocks.** It does not; `{` and `}` do.
2. **Mistake: every `/*` nests.** Arc 0.1 closes at the first `*/`.
3. **Mistake: `/**` is automatically documentation.** Only `///` has the
   frozen documentation meaning in this edition.
4. **Mistake: a comment line always breaks documentation attachment.** Only a
   blank physical line does; an ordinary nonblank comment line is not blank.
5. **Mistake: a comment marker inside a string starts a comment.** Literal
   scanners own quoted content.
6. **Mistake: an unterminated block comment can be ignored at EOF.** It is a
   lexical error (`ARC101`) and must be reported.
7. **Mistake: tabs and spaces have different block semantics.** Both are
   ignored whitespace; they can be formatted differently without changing
   parsing.

## Verification evidence

`compiler/stage0/arc0/lexer.py` defines the explicit whitespace set, emits
retained `DOC_COMMENT` tokens, skips ordinary line/block comments, preserves
line positions, and reports `ARC101` for an unterminated block comment.
`compiler/stage0/arc0/ast.py` stores documentation values on function and
variable declarations; `compiler/stage0/arc0/parser.py` attaches pending docs
unless a blank-line boundary is present. The separate reference evaluator
continues to execute the AST; comment retention does not turn it into a
compiler or native backend.

`tests/test_task_33_lexical_policy.py` covers the exact definition, whitespace
and indentation equivalence, line comments at LF/EOF, multiline block
comments, non-nesting closure, documentation-token retention, declaration
attachment, blank-line separation, and unterminated-comment diagnostics.
Existing compiler and CLI tests continue to cover the public lexer/parser
seam.

## Test-first and final verification log

- Red-first run before the implementation: `python -m unittest
  tests.test_task_33_lexical_policy -v` ran 7 tests with 1 expected policy
  assertion failure and 3 expected missing-implementation/record errors.
- Green focused run: `python -m unittest tests.test_task_33_lexical_policy
  tests.test_compiler -v` passed 16 tests.
- Combined audit/board/compiler verification: `python -m unittest
  tests.test_task_33_lexical_policy tests.test_roadmap_audit
  tests.test_task_28_project_board tests.test_compiler -v` passed 25 tests.
- Complete repository suite: `python -m unittest discover -s tests -q` passed
  170 tests in 63.014 seconds with `OK`.
- `python scripts/generate_task_audit.py` wrote exactly 770 individual records;
  Task 33 is `verified`; Task 34 is also already `verified`, and Task 35 is the
  next global task. The project-board
  generator wrote 64 phases and 860 task cards.
- Documentation links passed with `checked=102 local_links=51 errors=0`.
  `python scripts/build_stage0.py --check` passed with
  `status=bootstrap_compiler` and `native_output=false`. Toolchain validation
  passed with `lock_valid=true`, ten pinned host tools, and native status
  `blocked` because the Linux/ELF assembler-linker path is unavailable.
  `git diff --check` passed; Git's LF-to-CRLF notices are line-ending warnings,
  not diff-check errors.

## Coverage matrix

| Requirement | Implementation evidence | Test evidence |
|---|---|---|
| Whitespace set | `WHITESPACE_CHARS = " \\t\\n"` in the lexer | compact and indented programs produce equal token signatures |
| Indentation not significant | no indentation tokens or stack; braces remain parser structure | whitespace/indentation equivalence test |
| Line comments | `//` scan to LF or EOF; `///` checked first | line-comment LF/EOF test and retained-doc test |
| Block comments | first `*/` closes; multiline traversal; no nesting | multiline/non-nesting test |
| Unterminated blocks | stable `ARC101` diagnostic | negative unterminated-comment test |
| Documentation comments | `DOC_COMMENT` token and AST declaration tuple | attachment and blank-line tests |
| Boundary preservation | comment markers inside literal scanning remain literal | existing compiler literal tests plus public lexer seam |

## Verification status

`verified` after the focused Task 33/compiler tests, complete suite, audit
generation, generated-board check, documentation-link gate, Stage 0 manifest,
toolchain disclosure, and `git diff --check` pass. The record does not claim
native compilation, permanent Python, evaluator/native equivalence, or
self-hosting.
