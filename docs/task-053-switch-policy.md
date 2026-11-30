# Global Task 53 — switch control flow

Status: `verification_in_progress` until the focused, regression,
complete-suite, audit, project-board, toolchain, documentation-link, and
clean-tree gates are recorded below.

## Exact authoritative definition

Arc.md defines Task 53 as:

> Freeze `switch`, `option`, `default`, matching rules, duplicate-option errors, and no-implicit-fallthrough behavior.

This record preserves the exact definition and the Arc 0.1 Stage 0 subset.
The reference evaluator remains separate from compiler/native compilation;
this record is not native compilation and does not describe interpretation as
native compilation.

## Frozen switch contract

- `switch` requires a parenthesized expression and a brace-delimited body.
- One or more `option` clauses may appear in source order. Each option has
  one or more comma-separated patterns, an optional unparenthesized `if`
  guard, and a block.
- The optional `default` clause appears after all options and occurs at most
  once.
- Pattern types must match the switch expression type exactly for the Stage 0
  subset. Static duplicate literal values are rejected.
- Matching is deterministic: options and patterns are evaluated in source
  order; a matching option with a false guard is skipped; the first matching
  option with a true/absent guard executes.
- A selected option or default block completes the switch and control resumes
  after it. There is no implicit fall-through.
- The complete switch requires `;` (`ARC233`). Duplicate defaults use
  `ARC230`, option-after-default uses `ARC262`, pattern type mismatches use
  `ARC313`, duplicate patterns use `ARC314`, and non-boolean guards use
  `ARC348`.

## Evidence matrix

| Requirement | Evidence | Verification |
| --- | --- | --- |
| `switch`/`option`/`default` syntax and clause order | `parser.py`, `spec/Arc.ebnf`, `spec/control-flow-policy.md` | `test_default_must_follow_options_and_switch_requires_completion_semicolon` |
| Matching and first-option selection | `evaluator.py`, `lowering.py` | `test_options_match_in_source_order_and_matching_does_not_fall_through` |
| Guards and default fallback | evaluator guard path and default path | `test_guards_and_default_are_used_only_when_no_prior_option_executes` |
| Duplicate and incompatible clauses | checker `ARC313`/`ARC314`, parser `ARC230`/`ARC262` | `test_duplicate_and_incompatible_switch_clauses_are_rejected` |
| No implicit fall-through | evaluator returns after selected block; CFG joins | matching test and IR test |
| Formatter and compiler-side CFG | `formatter.py`, `lowering.py`, typed IR verifier | `test_switch_formatting_and_lowering_preserve_verified_cfg_shape` |
| Stage boundary | Python Stage 0/reference evaluator only; no native claim | record/spec wording and Stage 0/toolchain gates |

## Implementation and verification boundary

The existing switch parser, checker, reference evaluator, formatter, and
typed-IR lowering path implement the frozen subset. Task 53 adds the normative
policy and tests the one parser gap found during audit: options may not follow
the default clause (`ARC262`). Python remains a temporary Stage 0 bootstrap;
the evaluator remains separate from compiler/native compilation; and native
code generation and Arc self-hosting remain later roadmap work.

Verification is pending until the actual focused test output, complete suite,
generated audits, toolchain checks, documentation-link check, `git diff
--check`, and recorded Git commit are complete.
