# Global Task 67 — valid grammar fixture corpus

Status: `verified`

## Exact authoritative definition

Arc.md defines Global Task 67 at `Arc.md:8013` as:

> Create at least 100 valid source fixtures that cover every 0.1 grammar production.

## Corpus delivered

The repository now contains exactly 100 `.Arc` source fixtures under
`fixtures/valid/`, with a machine-readable manifest at
`docs/task-067-valid-fixtures.json`. The manifest records every fixture's
validation category and maps every named production extracted from the
authoritative `spec/Arc.ebnf` to one or more concrete fixture paths.

The corpus deliberately distinguishes two kinds of validity:

1. **Stage 0-valid fixtures (91 files):** these compile successfully through
   the temporary Python Stage 0 pipeline. They exercise declarations,
   visibility, variables, functions, parameters, all supported literals,
   expressions, assignments, calls, conversions, arrays, indexing, members,
   conditionals, switches, loops, comments, and runtime-oriented source
   shapes.
2. **Grammar-only / grammar-valid fixtures (9 files):** these are valid under the authoritative
   Arc 0.1 lexical/grammar surface and are lexically verified, but use the
   selected bitwise/shift operators, fixed-width suffixes, or fixed-width type
   spellings that Task 43 explicitly records as outside the current temporary
   Stage 0 parser/type/evaluator boundary. They are not mislabeled as
   executable Stage 0 programs.

This distinction preserves the authoritative grammar and the existing
implementation boundary. It does not claim native compilation, permanent
Python, evaluator/native equivalence, or Arc self-hosting.

## Coverage matrix

The JSON manifest's `coverage` object contains every production name from
`spec/Arc.ebnf`, including:

- compilation units, declarations, function parameters, visibility, and both
  variable-declaration forms;
- every statement form: expression/return/nested block, conditional, switch
  option/default, repeat range/repeat-each, while, do-while, break, and
  continue;
- assignment, logical, bitwise, equality, relational, shift, additive, and
  multiplicative expression levels, unary operators, postfix calls/indexing/
  members/conversions, primary expressions, arrays, and booleans;
- every declared type and array suffix, decimal/binary/octal/hex integers,
  floats and exponents, integer/float suffixes, strings/raw strings,
  interpolation, characters and escapes;
- identifiers, all digit classes, whitespace, line/documentation/block
  comments, and their lexical character productions.

The coverage entries point to actual source files; they are not a grouped
status assertion replacing the individual fixture inventory. This fixture
milestone is not native compilation.

## Worked representative fixtures

```arc
public int main() {
    int[] values = [1, 2, 3];
    repeat each (index, value) in values {
        print("{index}: {value}");
    };
    switch (values.length) {
        option 3 if (true) {
            return 67;
        }
        default {
            return 0;
        }
    };
};
```

This representative source covers arrays, member access, interpolation,
repeat-each with an index, a guarded option, a default clause, and a valid
entry-point return. The bitwise/shift and fixed-width examples are retained as
grammar-only fixtures so future implementation tasks can promote them to
executable Stage 0 fixtures without rewriting the authoritative corpus.

## Evidence and test-first record

`tests/test_task_67_valid_fixtures.py` was added before the corpus manifest
and record. Its initial run failed because the record and manifest did not yet
exist. The completed test checks the exact definition, the 100-file inventory,
unique manifest paths, stage-category distinction, full `Arc.ebnf` production
coverage, successful compilation of all Stage 0 fixtures, and lexer validity
of every grammar-only fixture.

## Verification record

Task 67 verification record:

- `python -m unittest tests.test_task_67_valid_fixtures -q`: 3/3 passed in
  0.056 seconds.
- Task 67 plus Task 61 grammar and compiler regressions: 16/16 passed in
  0.046 seconds.
- Staged audit generation emitted 770 individual records and classified Task
  67 as `verified`; Task 68 remains `not_started`.
- `python -m unittest discover -s tests -q`: 330 tests passed with `OK` and
  2 expected skips in 240.953 seconds.
- `python -m unittest tests.test_roadmap_audit -q`: 4/4 passed in 116.049
  seconds.
- Normal repository gates: documentation links `checked=144 local_links=53
  errors=0`; Stage 0 `bootstrap_compiler` with `native_output=false`; toolchain
  `lock_valid=true` with native status `blocked`; project board 64 phases and
  860 task cards; and `git diff --check` passed.

The independent clean-clone reproduction against implementation revision
`c2cc6dd96ab21045a4d6f122a3a9301ebf4a67be` passed all 26 checks with
`clean_git_clone=true`, `all_checks_passed=true`, and
`clean_tree_after_checks=true`. Its isolated complete suite passed 330 tests
with 2 expected skips in 29.182 seconds; documentation links were
`checked=144 local_links=53 errors=0`; the committed audit generator emitted
770 records; Stage 0 reported `bootstrap_compiler`/`native_output=false`;
and native toolchain status remained `blocked`.

The clean clone also verified the required valid examples, all five existing
invalid fixtures, and the tracked contributor files. `git diff --check` and
the clone's post-check tree check both passed. The synchronized evidence
commit `747b8e9026a42945a3905678714d7fd08a30e926` was then independently
cloned and passed the same 26 checks; its nested suite passed 330 tests with 2
expected skips in 30.058 seconds. No Task 68 work is included in this record.

## Honest limits

The corpus proves source-level coverage and the bounded Stage 0 subset. It does
not claim that the temporary Python implementation already executes selected
bitwise/shift or fixed-width forms, emits native code, replaces the separate
reference evaluator, or satisfies the long-term Arc self-hosting requirement.
