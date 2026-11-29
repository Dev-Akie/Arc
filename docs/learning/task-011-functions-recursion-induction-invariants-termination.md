# Global Task 11 — Functions, recursion, induction, invariants, and termination

**Exact Arc.md definition:** “Study functions, recursion, induction, invariants, and termination arguments.”

**Status:** `verified`

This is a mathematics and computer-science learning record. It explains the
five named ideas, how they reinforce one another, and how to make a proof or
algorithm claim precise. It does not add Arc syntax, change compiler source,
execute the reference evaluator, or claim native compilation.

## 1. Functions

A function is a rule that assigns exactly one output to each allowed input.
Write `f : A → B` to say that `f` has domain `A` and codomain `B`. The domain
is the set of inputs for which the function is defined; the codomain is the
declared set in which outputs are intended to lie; the range (or image) is the
subset of the codomain actually produced.

For example, `f(n) = 2n + 1` is a function from the integers to the integers.
The input `3` has exactly one output, `7`. A relation may associate one input
with many outputs, but a function may not. A function can be injective (no two
inputs share an output), surjective (every codomain element is reached), or
bijective (both). These properties describe how information is mapped; they
do not by themselves say that the function is computable or terminating.

### Function diagram

```text
function diagram

domain A                 codomain B
{0, 1, 2}                {1, 3, 5, 7}
   0  -----------------> 1
   1  -----------------> 3
   2  -----------------> 5

range(f) = {1, 3, 5}; 7 is in the codomain but not in the range.
```

Functions compose when the range of the first function fits the domain of the
second: `(g ∘ f)(x) = g(f(x))`. Composition is important for proofs because a
large algorithm can be decomposed into smaller functions with preconditions
and postconditions. A function's precondition describes what the caller must
provide; its postcondition describes what the function guarantees when it
returns.

## 2. Recursion

Recursion defines a function in terms of smaller instances of the same
problem. A useful recursive definition has three parts:

1. A **base case** gives a direct answer for the smallest input.
2. A **recursive case** makes one or more recursive calls on smaller inputs.
3. A **progress measure** explains why the calls move toward a base case.

### Worked example: functions — factorial

This is also a **worked example: recursion**, because the function calls a
smaller instance of itself.

Define `factorial(0) = 1` and `factorial(n) = n × factorial(n − 1)` for
`n > 0`. The call `factorial(4)` expands as follows:

```text
recursive-call diagram

factorial(4)
  = 4 × factorial(3)
  = 4 × (3 × factorial(2))
  = 4 × (3 × (2 × factorial(1)))
  = 4 × (3 × (2 × (1 × factorial(0))))
  = 4 × 3 × 2 × 1 × 1
  = 24
```

The progress measure is the natural number `n`. Every recursive call uses
`n − 1`, so the call chain reaches `0`. The same definition can be written
iteratively, but the recursive form mirrors the mathematical definition.

Recursion is not automatically safe or terminating. A recursive function that
calls itself with the same argument has no progress; a function with no
reachable base case can grow the call stack without returning. Mutual
recursion uses the same reasoning across several functions: a call graph may
cycle, but a well-founded measure must decrease across each cycle as a whole.

Structural recursion is recursion on a smaller part of a finite structure,
such as the tail of a list or a subtree. It is often easier to justify because
“proper substructure” is a well-founded relation. Tail recursion makes the
recursive call the final operation, but tail position alone is an optimization
property, not a termination proof.

## 3. Induction

Mathematical induction proves a statement `P(n)` for every natural number by
showing:

- **Base case:** prove `P(0)` (or the first value in the range).
- **Inductive hypothesis:** assume `P(k)` for an arbitrary allowed `k`.
- **Inductive step:** use that hypothesis to prove `P(k + 1)`.

The hypothesis is not a claim that all cases have already been proved. It is a
temporary assumption for an arbitrary case, and the step must work uniformly.
Strong induction may assume `P(0), ..., P(k)` to prove `P(k + 1)`; it is useful
when the next case depends on several smaller cases. Structural induction
applies the same pattern to recursively built data such as lists and trees.

### Worked proof: induction — sum of the first n integers

Claim: for every `n ≥ 0`, `0 + 1 + ... + n = n(n + 1)/2`.

```text
induction domino diagram

P(0)  ->  P(1)  ->  P(2)  ->  P(3)  ->  ...
 base      step      step      step
```

**Base case:** the left side is `0`, and `0(0 + 1)/2 = 0`, so `P(0)` holds.

**Inductive hypothesis:** assume the formula holds for an arbitrary `k`:
`0 + 1 + ... + k = k(k + 1)/2`.

**Inductive step:** add `k + 1` to both sides:

`0 + ... + k + (k + 1) = k(k + 1)/2 + (k + 1)`

`= (k + 1)(k/2 + 1) = (k + 1)(k + 2)/2`.

That is the formula for `k + 1`, so the claim holds for all natural `n`.

Induction and recursion are related but not identical. A recursive algorithm
often has a correctness proof by induction on its input size; conversely,
inductive definitions often suggest recursive programs. Induction proves a
property of every member of a family, while recursion describes how to compute
one member from smaller members.

## 4. Invariants

An invariant is a property that remains true across a specified transition.
For a loop, a **loop invariant** must be true before the first iteration and
remain true after every iteration. A standard proof has three obligations:

1. **Initialization:** the invariant holds before the loop starts.
2. **Preservation:** if it holds at the start of an iteration and the guard is
   true, the loop body makes it hold at the next iteration.
3. **Use at exit:** when the guard is false, the invariant plus the exit
   condition implies the postcondition.

An invariant need not describe every program variable or the final answer. It
is a deliberately chosen fact strong enough to support the postcondition and
stable enough to preserve.

### Worked example: loop invariant — binary search

For a sorted array `a` and target `x`, maintain the invariant that if `x`
occurs, it occurs within the current inclusive candidate interval `[lo, hi]`.
Initially `[lo, hi]` covers the whole array, so initialization holds. At each
step compare `a[mid]` with `x`: discard the lower half when `a[mid] < x`, the
upper half when `a[mid] > x`, or return `mid` on equality. Sortedness proves
that discarding the other half preserves the invariant. If the loop exits with
`lo > hi`, the interval is empty and the invariant proves that `x` is absent.

```text
loop-invariant diagram

sorted array:  [ discarded | candidate interval [lo ... hi] | discarded ]
                           ^
             invariant: x, if present, is here

each iteration shrinks [lo ... hi] while preserving that fact
```

Invariants connect programs to induction: each loop iteration is the inductive
step, and the pre-loop state is the base case. A recursive function can also
carry an invariant about its arguments or accumulated result, especially in a
tail-recursive formulation.

## 5. Termination arguments

A termination argument proves that an algorithm eventually stops rather than
merely observing that several tested inputs stopped. The usual method chooses
a **variant function** (also called a ranking or progress measure) into a
well-founded set, commonly the non-negative integers. It must be bounded below
and strictly decrease on every repeated step. There cannot be an infinite
strictly descending sequence in a well-founded order, so the loop or recursion
must terminate.

### Worked proof: termination of a countdown loop

```text
worked proof: termination

i := n
while i > 0:
    i := i - 1
```

Use variant `V = i`. The loop guard gives `i > 0`, so `V` is a positive
natural number at the start of every iteration. The body changes it to `i − 1`,
which is still a natural number and is strictly smaller. Naturals are
well-founded under `<`; therefore the loop reaches `i = 0` and stops.

For nested loops, a lexicographic variant such as `(outer, inner)` can decrease
when the inner counter resets: the pair decreases if the outer component drops,
or if the outer component stays fixed and the inner component drops. For
recursive algorithms on trees, use the size or height of the remaining
structure. For a rewrite system or mutually recursive functions, use a measure
that decreases under every allowed transition, sometimes a tuple of measures.

```text
termination diagram

V = 5  ->  4  ->  3  ->  2  ->  1  ->  0  ->  stop
        strict decrease in a well-founded set
```

Termination is separate from partial correctness. A program may preserve a
beautiful invariant and still loop forever. Total correctness combines partial
correctness (the result is right if the program returns) with a termination
proof (the program does return).

## Relationships among the five topics

The ideas form a reusable proof-and-programming chain:

```text
function specification
        | precondition / postcondition
        v
recursive or iterative algorithm
        | invariant describes valid intermediate states
        | induction proves the invariant/correctness across steps
        | variant proves progress through a well-founded order
        v
total correctness: the algorithm returns the specified result
```

- A function gives a precise input/output boundary; recursion and iteration
  are ways to implement that boundary.
- Recursion and induction both reason from smaller cases, but recursion is an
  execution mechanism while induction is a proof method.
- A loop invariant is preserved by an inductive-step argument. The invariant
  supports partial correctness; a variant supplies the separate termination
  argument.
- A recursive call needs a decreasing measure just as a loop needs a variant.
  The measure need not be the same variable that appears in the result.
- Preconditions constrain the starting state, invariants describe states
  reachable during execution, postconditions describe successful exit, and
  termination arguments show that exit is eventually reached.

## Worked example: recursive greatest common divisor

Euclid's algorithm can be specified as `gcd(a, b)` for positive integers with
`gcd(a, 0) = a` and `gcd(a, b) = gcd(b, a mod b)` when `b > 0`. The identity
`gcd(a, b) = gcd(b, a mod b)` preserves the mathematical postcondition. The
variant is `b`, a non-negative integer that strictly decreases because a
remainder is smaller than its positive divisor. The recursive calls therefore
terminate, and the base case returns the gcd. This one example uses a
function contract, recursion, an invariant-like preserved identity, and a
well-founded termination measure together.

## Common misconceptions

1. **“A function is the same as any piece of code with a name.”** A function
   has a defined input/output mapping; arbitrary named code may have side
   effects, hidden state, or no function-like contract.
2. **“Every recursive function terminates.”** It needs a reachable base case
   and a well-founded decreasing measure.
3. **“Induction is just checking a few examples.”** Examples can suggest a
   claim, but the inductive step must cover an arbitrary case.
4. **“An invariant must be true only at the end.”** A loop invariant must be
   established before the loop and preserved across iterations.
5. **“A decreasing-looking variable proves termination.”** The measure must be
   strictly decreasing on every relevant transition and range over a
   well-founded set; a variable can decrease forever over the integers.
6. **“An invariant proves termination.”** Invariants describe correctness of
   states; a separate variant or equivalent well-founded argument proves
   progress.
7. **“Tail recursion is automatically terminating.”** Tail position can enable
   constant-space execution, but it does not establish a base case or a
   decreasing measure.

## Knowledge-check questions and answers

1. If `f : A → B` maps into `B`, what is `B` called?

   **Answer:** the codomain.

2. In an induction proof, what temporary assumption is used to prove the next
   case?

   **Answer:** the inductive hypothesis.

3. When must a loop invariant hold?

   **Answer:** before and after every loop iteration.

4. What kind of object is a reliable termination measure mapped into?

   **Answer:** a well-founded measure.

5. Does one successful example prove a universal claim about all inputs?

   **Answer:** no, a counterexample is enough to disprove a universal claim.

6. What two ingredients are normally needed for a recursive termination proof?

   **Answer:** a reachable base case and a strictly decreasing well-founded
   measure.

7. What does an invariant plus a false loop guard usually establish?

   **Answer:** the loop postcondition, if the invariant was initialized and
   preserved.

## Evidence coverage matrix

| Requirement | Covered by this record | Bounded verification evidence |
|---|---|---|
| Functions | Definition, domain/codomain/range, composition, injective/surjective/bijective properties, contract | Focused public-artifact test checks the topic and relationships |
| Recursion | Base/recursive cases, progress, structural and tail recursion, factorial and gcd | Focused public-artifact test checks the examples and recursion diagram |
| Induction | Base case, inductive hypothesis, step, strong/structural induction, sum proof | Focused public-artifact test checks the proof terms and diagram |
| Invariants | Initialization, preservation, exit use, binary-search invariant | Focused public-artifact test checks the invariant example and diagram |
| Termination arguments | Variant, well-founded order, countdown, lexicographic measures, total correctness | Focused public-artifact test checks the proof, variant, and diagram |
| Relationships | Function contract → algorithm → invariant/induction → variant → total correctness | Focused public-artifact test checks the relationship vocabulary and matrix |
| Misconceptions/checks | Seven misconceptions and seven answered questions | Focused public-artifact test checks representative answers |
| Sequencing/boundaries | Task 11 verified; Tasks 12-16 not started; Task 812 out of sequence; Stage 0/evaluator boundaries preserved | Roadmap-audit test and generated 770-record audit |

## Bounded, reproducible verification

The evidence is intentionally limited to public documentation artifacts and
their tests; this is bounded reproducible evidence, not compiler implementation:

```text
python -m unittest tests.test_learning_task_11 -v
python -m unittest tests.test_roadmap_audit -v
python scripts/generate_task_audit.py
git diff --check
```

The focused test has four tests. The generator runs that focused test before it
classifies Task 11 as `verified`; if the focused test fails, the generator
fails and does not publish a verified Task 11 record. The generated audit has
exactly 770 records, with Task 11 `verified` and Tasks 12-16
`not_started`. The roadmap audit independently checks those statuses and the
exact Task 11 definition. Task 812 remains `completed_out_of_sequence`.

This verification does not touch compiler source, start Task 12, or relabel
Task 812. Python remains temporary Stage 0, and the reference evaluator remains
a separate semantic oracle. No native compiler, Arc-written compiler, or
self-hosting claim follows from this learning record.

