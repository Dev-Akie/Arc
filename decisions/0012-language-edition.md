<!-- SPDX-License-Identifier: Apache-2.0 -->

# ADR 0012: Arc language edition and compatibility policy

Status: Accepted as the current language-edition policy; complete edition conformance is not yet implemented

Authority: Global Task 27 and the authoritative syntax/type-system material in
`Arc.md`.

## Context

`Arc.md` contains historical drafts as well as later authoritative syntax and
type-system decisions. The compiler, formatter, examples, diagnostics, and
tests need one explicit edition identity so that an old example is not
silently treated as current syntax.

## Decision

The current authoritative language edition is **Arc 1.6**, defined by the
later normative Part XXXV syntax and type-system rules in `Arc.md`. When a
historical section conflicts with Part XXXV, Part XXXV controls. In
particular, the current form uses type-first declarations such as
`public int main()`, no standalone `function` keyword, `T[]` arrays, and
explicit conversion syntax `expression -> Type` where the authoritative
specification requires it.

The first implementation remains the explicitly bounded **Arc 0.1 core
subset** described by the roadmap and `decisions/0003-arc-0.1-language-subset.md`.
Arc 0.1 is an implementation scope within the current authority, not a
permission to invent a competing grammar or to claim that the entire Arc 1.6
edition is implemented. Unsupported Arc 1.6 features must be diagnosed or
documented as outside the current subset; they must not be accepted through
undocumented fallback spellings.

Every future source package or compiler invocation that needs compatibility
selection must declare a language-edition identifier. Edition changes require
an updated decision record, a migration/compatibility policy, and positive,
negative, nested, diagnostic, and formatter/conformance tests for affected
syntax and semantics. A patch release may clarify behavior only when it does
not silently change the meaning of valid source.

## Consequences

- Arc 1.6 is the syntax/type-system authority for implementation and review;
  historical examples are migration material, not alternate accepted grammar.
- The Stage 0 subset can grow incrementally while reporting its unsupported
  surface honestly.
- Compiler, formatter, language-server, documentation, and package metadata
  must use the same edition identifier when those tools are implemented.
- A future breaking language change needs a new edition and migration path;
  it cannot be smuggled in as an undocumented parser convenience.
- This ADR freezes policy, not implementation completeness: the current
  parser/type checker does not yet implement every Arc 1.6 requirement.

## Evidence

- `Arc.md` Part XXXV is the authoritative Arc 1.6 syntax/type-system source;
  its syntax freeze and edition rules are preserved without rewriting the
  supplied specification.
- `decisions/0003-arc-0.1-language-subset.md` records the bounded initial
  subset and its deferred features.
- `spec/`, `examples/`, `fixtures/`, `compiler/stage0/arc0/parser.py`,
  `semantics.py`, `formatter.py`, and the compiler tests exercise the current
  subset while preserving the documented unsupported boundary.

## Review and exit criteria

Revisit this ADR before freezing a new edition, accepting a breaking syntax
change, publishing an edition-aware package manifest, or claiming full Arc
1.6 conformance. The next implementation evidence is a complete conformance
corpus and compiler support for the edition features; this record alone does
not satisfy that implementation gate.
