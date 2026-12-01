# Global Task 72 — grammar ambiguity and parser determinism

Status: implemented_not_verified

## Exact authoritative definition

`Arc.md:8018` defines Global Task 72 as:

> Review the grammar for ambiguity and verify that the parser can implement it deterministically.

The normative grammar remains `spec/Arc.ebnf`. This record reviews that file
and the existing recursive-descent parser; it does not replace the syntax
authority or silently add grammar productions.

## Review method

`scripts/check_grammar_determinism.py` parses the repository's EBNF notation
directly from `spec/Arc.ebnf`. It computes nullability, structural FIRST sets,
reachable syntactic productions, leading nonterminal edges, left-recursion
cycles, and alternative FIRST-set intersections. Lexical productions are
treated as token-category leaves because character-level numeric, string,
character, and identifier disambiguation belongs to the lexer before the
parser receives tokens.

The machine-readable result is
`docs/task-072-grammar-determinism.json`. Its grammar SHA-256 is checked by
`tests/test_task_72_grammar_determinism.py`, so the report cannot silently
describe a different grammar file.

## Structural findings

The review found:

| Finding | Result |
| --- | --- |
| Total EBNF productions | 88 |
| Syntactic productions reviewed by the parser | 53 |
| Lexical/token-category productions delegated to the lexer | 35 |
| Undefined nonterminals | None |
| Unreachable syntactic productions | None |
| Left-recursive syntactic productions | None |
| Unresolved FIRST-set conflicts | None |
| Accepted FIRST-set overlaps | 2, both explicitly resolved by parser lookahead |

The two accepted overlaps are intentional and bounded:

| Production | Shared first set | Deterministic resolution |
| --- | --- | --- |
| `Declaration` | A type name can begin both a function declaration and a type-first variable declaration. | `Parser.parse_declaration` consumes the type and name, then `(` selects a function while `=` selects a variable. |
| `RepeatStatement` | Both repeat forms begin with `repeat`. | `Parser.parse_repeat` checks contextual `each`; otherwise the next identifier starts the range form. |

No other alternative intersection is accepted by the analyzer. An unexpected
intersection makes the checker fail instead of being silently classified as a
language feature.

## Parser decision inventory

The review records every multi-token boundary needed by the current parser:

| Decision | Lookahead | Parser evidence |
| --- | --- | --- |
| Top-level type declaration | `Type Identifier` followed by `(` or `=` | `Parser.parse_declaration` |
| Statement type declaration | `TypeName` followed by an identifier/array suffix versus an expression starter | `Parser.looks_like_type_declaration` |
| Repeat form | `repeat` followed by `each` or an identifier | `Parser.parse_repeat` |
| Else form | `else` followed by `if` or `{` | `Parser.parse_if` |
| Switch clause | `option`, `default`, or `}` | `Parser.parse_switch` |
| Postfix operation | `(`, `[`, `.`, or `->` after a primary | `Parser.parse_postfix` |
| Assignment | an `AssignmentOperator` versus an expression terminator | `Parser.parse_assignment` and the centralized operator inventory |

Every row has a corresponding grammar production and is machine-readable in
the report's `parser_decisions` array. The parser uses bounded lookahead and
does not backtrack between competing language interpretations.

## Lexical boundaries

The parser review does not misclassify lexical overlap as a parser ambiguity.
The lexer establishes these token boundaries first:

1. Complete numeric candidates become `INT` or `FLOAT`, so the parser sees one
   numeric token rather than choosing between overlapping character-level
   `DecimalFloat` alternatives.
2. `r"` selects raw-string mode while `"` selects normal-string mode; the
   lexer state machine owns interpolation and delimiter balance.
3. Single-quote character literals and double-quote strings have distinct
   opening delimiters and token kinds.
4. Reserved and contextual words retain their lexeme/token distinction; the
   parser uses token kind or `check_word` at the documented contextual sites.

These boundaries are recorded in the report's
`lexical_boundary_decisions` array and are backed by
`compiler/stage0/arc0/lexer.py`, `tokens.py`, `parser.py`, and
`spec/lexical-rules.md`.

## Determinism corpus

The checker runs 14 representative sources twice through
`compiler.stage0.arc0.pipeline.compile_source`:

- 10 valid cases cover top-level function/variable selection, inferred and
  annotated declarations, array types/literals, `else if`/`else`, switch
  clauses, repeat range, repeat each, postfix chains, right-associative
  assignment, do-while, and nested blocks.
- 4 invalid cases cover a missing conditional terminator, a missing repeat
  terminator, an option after `default`, and an incomplete binary expression.

For every case the test compares the AST data, diagnostic dictionaries, and
success flag from both runs. The final report records 14/14 matching cases;
valid cases are accepted and invalid cases are rejected with stable diagnostic
codes. This verifies parser determinism, not evaluator/native equivalence.

## Verification boundary

The reviewed implementation is the temporary Python Stage 0 recursive-descent
parser. The separate reference evaluator is a semantic oracle and is not native compilation. The task does not claim native code generation,
permanent Python, evaluator/native equivalence, or Arc self-hosting. Grammar
features selected by the Arc 0.1 specification but not yet implemented by the
Stage 0 subset remain policy/specification surface and are not silently
reclassified as implemented.

## Verification record

- Test-first evidence: the initial focused run failed because the Task 72
  JSON report, human-readable record, and ADR did not yet exist.
- `python scripts/check_grammar_determinism.py` produced a verified report
  from the current grammar with 88 productions and 14 determinism cases.
- `tests/test_task_72_grammar_determinism.py` verifies the exact definition,
  grammar hash, structural findings, decision inventory, lexical boundaries,
  and repeated AST/diagnostic equivalence for every case.
- The complete repository, audit-generator, clean-clone, Git-parity, and
  project-record results remain pending for the final verification cycle.

## Honest limits

This is a structural ambiguity review plus a bounded deterministic-parser
implementation for the current Arc 0.1 grammar and Stage 0 parser boundary.
The focused implementation gate passes, but the task remains
`implemented_not_verified` until the complete repository, clean-clone,
synchronized-record, and remote-parity gates pass. It
is not a complete conformance proof for every future edition, a native backend
test, or a self-hosting milestone. Task 73's edition freeze remains separate.
