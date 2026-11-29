# Global Task 9 — Logic, sets, relations, functions, and proofs

**Status:** `verified`

Status: verified. This record is complete for the exact learning definition;
it is not a compiler implementation milestone.

**Exact authoritative definition from `Arc.md`:**

> Study propositional logic, truth tables, predicates, sets, relations, functions, and basic proof techniques.

This is a mathematics and computer-science foundations learning artifact. It
does not implement an Arc compiler feature, alter Arc syntax or type authority,
change the compiler architecture, or turn the reference evaluator into a
compiler component. The examples are finite and reproducible by inspection;
the verification commands at the end check this public record and the roadmap
audit rather than claiming formal verification of the entire Arc project.

## 1. How the topics fit together

These topics form a useful progression:

```text
propositions and connectives
            |
            v
truth tables and logical equivalence
            |
            v
predicates + quantifiers over a domain
            |
            v
sets and Cartesian products
            |
            v
relations (subsets of products)
            |
            v
functions (special total, single-valued relations)
            |
            v
proofs that establish claims about all allowed cases
```

The same distinction matters throughout: a definition says what an object is,
an example shows one instance, and a proof establishes that a claim follows for
every case covered by its hypotheses. A truth table is a finite exhaustive
proof technique for a formula whose variables have finitely many truth values;
it is not a replacement for a proof about an infinite domain.

## 2. Propositional logic

A **proposition** is a declarative statement that is either true or false, but
not both at the same time under the chosen interpretation. The truth value is
usually written `T` or `F`. “Close the door” is a command, and “Is it raining?”
is a question; neither is a proposition until it is changed into a declarative
claim such as “The door is closed.” A proposition may be atomic, such as `p`,
or compound, such as `p and q`.

The main logical connectives are:

| Notation | Name | Meaning |
|---|---|---|
| `not p` or `¬p` | negation | true exactly when `p` is false |
| `p and q` or `p ∧ q` | conjunction | true exactly when both are true |
| `p or q` or `p ∨ q` | inclusive disjunction | true when at least one is true |
| `p -> q` or `p → q` | implication | false only when `p` is true and `q` is false |
| `p <-> q` or `p ↔ q` | biconditional | true when `p` and `q` have the same truth value |
| `p xor q` | exclusive or | true when exactly one is true |

The implication `p -> q` is also read “if p, then q.” It does not assert that
`p` is true, and it is not the same as `q -> p`. The related **converse** is
`q -> p`; the **contrapositive** is `not q -> not p`. A proposition and its
contrapositive are logically equivalent, while a proposition and its converse
need not be.

When parentheses are absent, use the convention declared by the surrounding
mathematical language. A safe convention is `not` first, then `and`, then `or`,
then implication, then biconditional; explicit parentheses remove ambiguity.

### Worked example: logic

Let `p` be “the input is authenticated” and `q` be “the request is accepted.”
The policy `p -> q` rejects only the case where authentication is true but
acceptance is false. It does not say what happens to an unauthenticated input
unless the policy also includes a condition about `not p`. The statement
`p and (q or not q)` simplifies to `p` because `q or not q` is always true.

## 3. Truth tables

A truth table lists every assignment of truth values to the variables and then
computes the formula. With two variables there are `2² = 4` rows. These rows
are exhaustive, so a column containing only `T` is a **tautology**, a column
containing only `F` is a **contradiction**, and a mixed column is contingent.

### Basic connectives

| p | q | not p | p and q | p or q | p -> q | p <-> q | p xor q |
|---|---|---|---|---|---|---|---|
| T | T | F | T | T | T | T | F |
| T | F | F | F | T | F | F | T |
| F | T | T | F | T | T | F | T |
| F | F | T | F | F | T | T | F |

The implication column is true on both rows whose antecedent `p` is false;
this is the standard truth-functional definition. The biconditional is true
when the two inputs agree. “Or” here is inclusive; exclusive-or is a separate
operator.

### Checking equivalence and classification

Two formulas are **logically equivalent** when their truth-table columns agree
on every row. For example, De Morgan's law says `not (p and q)` is equivalent to
`(not p) or (not q)`:

| p | q | not (p and q) | (not p) or (not q) | p or not p | p and not p |
|---|---|---|---|---|---|
| T | T | F | F | T | F |
| T | F | T | T | T | F |
| F | T | T | T | T | F |
| F | F | T | T | T | F |

The matching middle columns establish the equivalence for two propositions.
The `p or not p` column is a tautology, while `p and not p` is a
contradiction. Truth tables can also expose a mistake in an alleged
equivalence: one differing row is enough to disprove it.

## 4. Predicates and quantifiers

A **predicate** is a statement pattern containing variables, such as “`x` is
even” or `x < y`. It becomes a proposition when its variables receive values
from a specified domain or are bound by quantifiers. The predicate `Even(x)`
over the integers is not itself true or false until `x` is assigned; `Even(6)`
is a proposition and is true.

The universal quantifier `∀x P(x)` means `P(x)` holds for every `x` in the
domain. The existential quantifier `∃x P(x)` means it holds for at least one
`x` in the domain. The domain is essential: `∃x (x² = 2)` is false over the
integers but true over the real numbers. A variable occurrence is **bound** if
a quantifier controls it and **free** otherwise; a formula with free variables
is an open formula rather than a complete proposition.

Negation reverses quantifiers:

```text
not (for all x, P(x))  is equivalent to  there exists x, not P(x)
not (there exists x, P(x))  is equivalent to  for all x, not P(x)
```

The order of quantifiers matters. Over positive integers,
`for all x, there exists y, y > x` is true, but
`there exists y, for all x, y > x` is false. “For every input there is a
response” does not mean “there is one response for every input.”

## 5. Sets

A **set** is a collection of distinct objects, called elements. Membership is
written `x ∈ A`; non-membership is `x ∉ A`. Order and repetition do not change
a set, so `{1, 2, 2}` equals `{2, 1}`. The empty set is `∅`. `A` is a **subset**
of `B`, written `A ⊆ B`, when every element of `A` is also in `B`; `A ⊂ B`
usually denotes a proper subset, depending on the convention in use.

For sets `A` and `B`:

| Operation | Notation | Definition |
|---|---|---|
| union | `A ∪ B` | elements in `A` or `B` or both |
| intersection | `A ∩ B` | elements in both `A` and `B` |
| difference | `A \ B` | elements in `A` but not `B` |
| complement | `Aᶜ` | elements in the chosen universe that are not in `A` |
| Cartesian product | `A × B` | ordered pairs `(a, b)` with `a ∈ A`, `b ∈ B` |
| power set | `P(A)` or `2^A` | all subsets of `A` |

If `A` has `m` elements and `B` has `n` elements, then `A × B` has `mn`
ordered pairs, and the power set of `A` has `2^m` elements. The ordered pair
`(a, b)` is generally different from `(b, a)`.

### Set diagram

For `A = {1, 2, 3}` and `B = {3, 4}`, the overlap, union, and differences can
be pictured as follows:

```text
                 A                         B
              _______                   _______
             /       \                 /       \
            /  1  2   \____ 3 _______/  4      \
            \         /                 \       /
             \_______/                   \_____/

A ∩ B = {3}       A ∪ B = {1, 2, 3, 4}
A \ B = {1, 2}     B \ A = {4}
```

### Worked example: sets

Let `A = {1, 2, 3}` and `B = {3, 4}`. Then `A ∪ B = {1, 2, 3, 4}` and
`A ∩ B = {3}`. If the universe is `{1, 2, 3, 4, 5}`, then `Aᶜ = {4, 5}`.
The product `A × {x, y}` contains six ordered pairs, including `(1, x)` and
`(3, y)`. It does not contain `(x, 1)` because the first coordinate must come
from `A`.

## 6. Relations

A **binary relation** from `A` to `B` is a subset of the Cartesian product
`A × B`. Writing `a R b` means `(a, b)` belongs to the relation. A relation may
associate one input with many outputs, no outputs, or several inputs with the
same output. Its domain is the set of first components that occur; its range
is the set of second components that occur. Do not confuse the domain of a
relation with a separately declared function codomain.

For a relation `R` on one set `A`, common properties are:

- **Reflexive:** `a R a` for every `a ∈ A`.
- **Irreflexive:** `a R a` for no `a ∈ A`.
- **Symmetric:** `a R b` implies `b R a`.
- **Antisymmetric:** `a R b` and `b R a` imply `a = b`.
- **Transitive:** `a R b` and `b R c` imply `a R c`.

An **equivalence relation** is reflexive, symmetric, and transitive. It
partitions a set into disjoint equivalence classes. A **partial order** is
reflexive, antisymmetric, and transitive; unlike a total order, it may leave
some pairs incomparable. A relation can be neither a function nor an
equivalence relation.

### Relation diagram

For `A = {1, 2, 3}` and `B = {a, b}`, let
`R = {(1, a), (2, a), (2, b)}`:

```text
        A                 B
      1  --------->      a
      2  --------->      b
      2  --------->      a
      3       (no pair)
```

This is a relation because it is a subset of `A × B`. It is not a function
from `A` to `B`: `2` has two related outputs, and `3` has none. Its relation
domain is `{1, 2}` and its range is `{a, b}`.

### Worked example: relations

On the integers, “has the same remainder modulo 3 as” is an equivalence
relation: every integer has the same remainder as itself, the relation is
reversible, and equality of remainders is transitive. Its equivalence classes
are the integers congruent to `0`, `1`, or `2` modulo 3. On the integers, `≤`
is a partial order: it is reflexive, antisymmetric, and transitive, but not
symmetric because `2 ≤ 3` does not imply `3 ≤ 2`.

## 7. Functions

A **function** `f: A -> B` is a relation from domain `A` to codomain `B` with
exactly one output in `B` for every input in `A`. “Exactly one” combines two
requirements: the function is total on its stated domain and single-valued.
Different inputs may share an output. The **range** or image `f(A)` is the set
of outputs actually produced, so it is a subset of the codomain.

```text
      domain A                  codomain B
     {1, 2, 3}                 {a, b, c}
       1  --------------------> a
       2  --------------------> b
       3  --------------------> b

range f(A) = {a, b}
```

The function is **injective** (one-to-one) if different inputs have different
outputs. It is **surjective** (onto) if every codomain element is hit. It is
**bijective** if it is both injective and surjective. A function has a
two-sided inverse function exactly when it is bijective between the stated
domain and codomain. A composition `g ∘ f` is defined by `(g ∘ f)(x) = g(f(x))`
when the output type/codomain of `f` fits the input domain of `g`.

### Worked example: functions

Let `f: {1, 2, 3} -> {a, b}` be `f(1)=a`, `f(2)=b`, and `f(3)=b`. This is a
function and is surjective because both `a` and `b` are hit. It is not
injective because `f(2)=f(3)`, so it is not bijective. If the codomain were
`{a, b, c}`, the same rule would no longer be surjective because `c` is not in
the range. Thus injectivity and surjectivity depend on the declared domain and
codomain, not just on a formula written in isolation.

## 8. Basic proof techniques

A proof starts with definitions, hypotheses, and a precise conclusion. It
should make clear which inference justifies each step. “It seems true from
some examples” is evidence for a conjecture, not a proof of a universal claim.

### Direct proof

Assume the hypothesis and derive the conclusion using definitions and known
facts. **Example:** If `m` and `n` are even, write `m=2a` and `n=2b`. Then
`m+n = 2(a+b)`, so `m+n` is even.

### Proof by contrapositive

To prove `P -> Q`, prove the logically equivalent `not Q -> not P`.
**Example:** To prove “if `n²` is odd, then `n` is odd,” use the contrapositive:
if `n` is even, `n=2k`, so `n²=4k²` is even. Therefore an integer whose square is odd
cannot be even, and is odd.

### Proof by contradiction

Assume the claim is false and derive an impossibility. The contradiction must
follow from the assumption together with accepted facts, not from merely
repeating the desired conclusion.

### Proof by cases

Partition all possibilities into exhaustive cases and prove the conclusion in
each. For an integer `n`, the cases “`n` is even” and “`n` is odd” are
exhaustive and disjoint. A case split that omits a possibility proves only a
restricted statement.

### Counterexample

To disprove a universal claim, one valid counterexample is enough. The claim
“every prime number is odd” is false because `2` is prime and even. A few
supporting examples can never prove a universal statement, but one
counterexample can refute it.

### Structural and mathematical induction

For recursively defined data, **structural induction** proves a base case and
then proves that the property is preserved by each constructor. For a claim
about natural numbers, mathematical induction proves a base case `P(0)` (or
the declared starting value) and an inductive step `P(k) -> P(k+1)`. The
induction hypothesis may be used only for the stated earlier case; it is not a
permission to assume the conclusion for all numbers.

### Worked example: proof

Claim: the sum of two odd integers is even. Let `m=2a+1` and `n=2b+1` by the
definition of odd. Then `m+n = 2a+1+2b+1 = 2(a+b+1)`, which has the form `2k`
and is therefore even. This is a direct proof. The same claim could also be
verified by considering the parity cases, but the direct proof is shorter.

## 9. Common mistakes and misconceptions

- **“`p -> q` means `p` and `q` have the same truth value.”** False. That is
  the biconditional `p <-> q`; implication is false only for `p=T, q=F`.
- **“A predicate is automatically a proposition before variables are bound.”**
  False. A predicate with a free variable is an open statement; a domain and
  assignment or quantifier are needed to produce a proposition.
- **“A relation is always a function.”** False. A relation can give an input
  multiple outputs or none; a function must give exactly one output for each
  domain input.
- **“Surjective means every codomain element has exactly one preimage.”**
  False. Surjective means at least one preimage for every codomain element;
  “exactly one” additionally concerns bijectivity when combined with
  injectivity.
- **“One example proves a universal statement.”** False. It illustrates a
  claim. A universal proof must cover every allowed case, while one
  counterexample disproves a universal statement.
- **“`A ∈ B` and `A ⊆ B` mean the same thing.”** False. Membership compares an
  object with elements of a set; subset compares every element of one set with
  another set. `{1} ∈ {{1}}`, while `{1} ⊆ {1, 2}`.
- **“The range and codomain of a function are always identical.”** False. The
  range is the outputs reached; it equals the codomain only for a surjection.
- **“A proof may silently change the domain.”** False. Quantifier domains,
  function domains/codomains, and set universes are part of the statement.

## 10. Knowledge-check questions and answers

1. **Question:** What is the truth value of `p -> q` when `p` is true and `q`
   is false?

   **Answer:** False. This is the one false row of implication.

2. **Question:** What is the logical relationship between `not (p and q)` and
   `(not p) or (not q)`?

   **Answer:** They are logically equivalent by De Morgan's law.

3. **Question:** What is a binary relation from `A` to `B`?

   **Answer:** A subset of a Cartesian product, specifically a subset of
   `A × B`.

4. **Question:** What must be true for a relation to be a function from `A` to
   `B`?

   **Answer:** Every input in `A` has exactly one output in `B`.

5. **Question:** What do we call a function that is both injective and
   surjective?

   **Answer:** A bijection.

6. **Question:** What proof method proves `P -> Q` by proving `not Q -> not P`?

   **Answer:** The contrapositive.

7. **Question:** What is enough to refute the claim “every element of a set has
   property P”?

   **Answer:** A counterexample: one element in the stated domain without
   property P.

8. **Question:** Over the integers, why does the domain matter for a predicate
   such as `x² = 2`?

   **Answer:** The truth of `there exists x, x² = 2` changes with the domain;
   there is no integer solution, although there are real solutions.

## 11. Evidence coverage matrix

| Requirement | Coverage in this record | Bounded reproducible evidence | Honest boundary |
|---|---|---|---|
| Propositional logic | Propositions, truth values, connectives, implication, converse, contrapositive, precedence | Focused public-artifact test checks definition and terminology | This is an instructional record, not a theorem prover. |
| Truth tables | Complete two-variable table, equivalence, tautology, contradiction, De Morgan example | Test checks both tables and key classifications | Tables are finite examples; no automated symbolic logic engine is claimed. |
| Predicates | Domains, free/bound variables, universal/existential quantifiers, negated quantifiers, order | Test checks predicate/quantifier coverage | Quantifier examples are mathematical explanations, not Arc type rules. |
| Sets | Membership, subset, operations, complement, product, power set, cardinality | Test checks worked set example and set vocabulary | ASCII diagram is illustrative, not a rendered Venn-geometry proof. |
| Relations | Subset of Cartesian product, domain/range, properties, equivalence, partial order, diagram | Test checks relation definition, diagram, and worked example | No relation library or compiler implementation is added. |
| Functions | Total/single-valued relation, domain/codomain/range, injective/surjective/bijective, composition/inverse | Test checks function diagram and classification example | Function notation is mathematical notation, not a change to Arc syntax. |
| Basic proof techniques | Direct, contrapositive, contradiction, cases, counterexample, induction | Test checks worked proof, proof vocabulary, and answered checks | Formal proof assistant checking is not claimed. |
| Definitions and relationships | Progression from propositions through predicates, sets, relations, and functions | Focused test checks cross-topic terms and record structure | Relationships are explanatory; they do not supersede `Arc.md` authority. |
| Common mistakes and knowledge checks | Eight answered checks and explicit misconception corrections | Focused test checks required answer phrases and misconception section | Passing a text test does not measure a learner's mastery. |

## 12. Bounded reproducible verification evidence

The intentional red-first result was captured before this record existed. The
new public test was present, but all four tests failed with exit code `1` and
`FileNotFoundError` for
`docs/learning/task-009-logic-sets-relations-functions-proofs.md`. That red
result proves the test was not written after silently creating a passing
artifact.

After adding this record, the bounded verification commands from the repository
root are:

```powershell
python -m unittest tests.test_learning_task_9 -v
python -m unittest tests.test_roadmap_audit -v
python scripts/generate_task_audit.py
python -m unittest discover -s tests -v
git diff --check
git status --short
```

The focused Task 9 test and roadmap-audit test must pass. The audit generator
must emit exactly 770 records, with Task 9 classified from this actual record
and test evidence and Tasks 10+ left `not_started`. The complete unittest suite
and whitespace check must pass, and the final clean-tree check is performed
after committing the scoped repository changes. These checks verify the
learning artifact and audit records only.

The repository still preserves Python as the temporary Stage 0 bootstrap
boundary, the reference evaluator as a separate semantic oracle, the
Task812 `completed_out_of_sequence` record, the active Part XL Task777
`implemented_not_verified` status, and the Arc self-hosting objective. Task 9
is not compiler implementation, and Task 10 remains `not_started`; no Task 10
or later work is begun by this record.

## Verification conclusion

Task 9 is `verified` because the exact authoritative definition is reproduced,
all seven named topics are covered accurately with their relationships,
worked examples, truth tables, useful diagrams, common mistakes, answered
knowledge checks, an evidence coverage matrix, and bounded rerunnable evidence.
The public artifact and roadmap-audit tests pass after the record is added.
The next global task is Task 10, while the active Part XL earliest incomplete
task remains Task 777. Task812 remains `completed_out_of_sequence`; Python
Stage 0, the separate evaluator, and the self-hosting objective remain
unchanged.
