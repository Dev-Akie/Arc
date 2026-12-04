<!-- SPDX-License-Identifier: Apache-2.0 -->

# Diagnostic hint policy

## Scope

This policy governs optional hints emitted by the temporary Python Stage 0
compiler. A hint is advisory text only: Arc does not apply source edits, and
the compiler does not claim that a suggested identifier is certainly what the
author intended. Diagnostic codes, messages, Arc syntax, and the type system
remain unchanged.

## Identifier suggestions

Identifier suggestions use the source spelling and the compiler's established
name tables. A candidate is considered only if it differs by exactly one
insertion, deletion, or substitution. Matching is case-sensitive, consistent
with Arc's identifier policy. Transpositions count as two edits.

The compiler emits `Did you mean `name`?` only when exactly one candidate
passes the one-edit check in the relevant namespace:

- An unknown value name searches bindings visible in lexical scope. A nearer
  binding shadows an outer binding with the same name.
- An unknown call searches declared function names and the `print`/`input`
  built-ins.
- An unknown assignment target searches visible mutable bindings only.

No hint is emitted when there is no candidate, when multiple one-edit matches
make the result ambiguous, when a candidate belongs to a different namespace,
when the matching assignment target is immutable, or when the closest
candidate is more than one edit away. The hint asks a question and does not
silently alter code.

## Syntax hints

For the obsolete `function` declaration keyword, the parser may state the
type-first form accepted by the frozen Arc grammar. When that keyword occurs
inside a block, the parser may point out the top-level declaration rule. Such
hints describe explicit grammar facts and do not guess a visibility modifier.

Other syntax or semantic errors receive no hint unless their context supplies
equally direct evidence. Text rendering places a hint after the source excerpt;
JSON includes the optional `hint` field only when a hint exists.

## Boundaries

The tests cover unique candidates, ambiguity, distance, lexical scope,
mutability, namespaces, determinism, text rendering, and JSON serialization.
This policy applies only to the Stage 0 compiler. The reference evaluator is
separate; Python remains temporary Stage 0; native compilation and an
Arc-written self-hosted compiler remain required future goals.
