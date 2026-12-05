<!-- SPDX-License-Identifier: Apache-2.0 -->

# Diagnostic regression corpus

This contract implements Global Task132 exactly: “Add a diagnostic regression
corpus and prevent message changes from hiding diagnostic categories.” It
applies to the temporary Python Stage 0 frontend and runtime reporting paths.

## Frozen invalid-source corpus

`docs/task-132-diagnostic-regressions.json` contains all 100 invalid Arc source
fixtures from Task68. Each case freezes the expected stable code, category,
severity, and source range as separate fields. The category expectation is
checked directly against the emitted diagnostic; it is never inferred from
message words. Message text must remain non-empty, but wording changes do not
change a case's expected category.

## Diagnostic category rule

Categories are classified from the stable `ARCnnn` code ranges defined by
Task81: source `ARC000–ARC099`, lexical `ARC100–ARC199`, syntax
`ARC200–ARC299`, semantic `ARC300–ARC399`, runtime `ARC400–ARC499`, compiler
`ARC500–ARC599`, and internal `ARC600–ARC999`. Regression tests carry literal
expected code/category pairs and verify the serialized `category` field. A
message that contains words such as “syntax”, “runtime”, or “internal” cannot
reclassify its diagnostic.

## Public JSON seams

CLI regression cases exercise source loading, lexing, parsing, semantic
checking, the `run` reference-evaluator path, and the Stage0 `build` command's
explicit unavailable-native-backend result. Tests check JSON `code`,
`category`, and `severity` independently, as well as the expected exit code.
The reserved internal category is checked through the diagnostic serialization
model because Stage 0 currently has no user-facing internal-error emission
path. `run` is the reference evaluator and is not native compilation.

The corpus changes no syntax or type-system rules. Python remains temporary
Stage 0; native code generation and an Arc-written, self-hosted compiler remain
future project requirements.
