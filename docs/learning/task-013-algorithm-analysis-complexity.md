# Global Task 13 — Algorithm analysis and complexity

**Exact Arc.md definition:** Study algorithm analysis, Big-O, Big-Theta, Big-Omega, time complexity, and space complexity.

**Status:** `verified` for this learning artifact after the focused public
record test passes.

This is a learning and evidence record. It explains how to analyze an
algorithm's resource use, how the three asymptotic bounds relate, and how time
and space complexity are stated honestly. The examples use language-neutral
pseudocode and arithmetic. This record does not add Arc syntax, change
compiler source, execute an Arc program, or claim native compilation or
self-hosting. This is not compiler implementation.

## 1. What algorithm analysis asks

An **algorithm** is a finite, sufficiently precise procedure that transforms
an input into an output or an observable result. **Algorithm analysis** studies
the resources required by that procedure as the input grows. The most common
resources in this task are:

- **Time:** how many elementary steps, comparisons, arithmetic operations,
  memory accesses, calls, or other cost-model events the algorithm performs.
- **Space:** how much memory it needs. We must say whether this means total
  memory, input-plus-output memory, or only **auxiliary space** used while the
  computation runs.

The analysis is a model, not a stopwatch reading. A real elapsed time also
depends on hardware, compiler optimizations, cache behavior, operating-system
scheduling, input representation, and implementation constants. Asymptotic
analysis keeps the input-growth relationship while abstracting away details
that do not change the long-run order of growth.

### Input size is part of the claim

The variable `n` normally denotes the size of the input, but “size” must be
defined. It may mean the number of array elements, the number of characters in
a string, the number of bits in an integer, or the number of records in a
file. A graph commonly needs two parameters: `V` vertices and `E` edges. A
matrix algorithm may use its dimension `n`, while an algorithm on two strings
may depend on both lengths `m` and `n`.

The same algorithm can therefore have different correct statements:

- A graph traversal with adjacency lists is usually `O(V + E)`, not simply
  `O(n)`, because vertices and edges are both relevant input components.
- Comparing two strings may be `O(min(m, n))` when it stops at the first
  difference, but `O(m + n)` if it must inspect both strings in full.
- An integer operation may be treated as constant time in a fixed-width word
  **cost model**, but arbitrary-precision arithmetic makes the number of bits
  a meaningful input parameter.

An analysis that omits the input-size definition can be numerically correct
but underspecified. First name the input and its parameters; then state the
resource as a function of them.

### Cost models and cases

A **cost model** decides which primitive events count as one unit. A common
RAM-style model treats a bounded-width arithmetic operation, comparison,
assignment, and indexed access as `O(1)`. A bit-complexity model charges for
the number of bits manipulated. Neither model is universally right; the
important requirement is to state the model and use it consistently.

For an input-size parameter `n`, an algorithm may have different costs for
different inputs of that size:

- **Best-case:** the least cost among inputs of size `n`.
- **Worst-case:** the greatest cost among inputs of size `n`.
- **Average-case:** an expected cost under an explicitly stated probability
  distribution over inputs.

“The complexity” is not complete until the case and the model are clear. A
linear scan can be constant time in its best-case input while still being
linear in its worst-case and average-case behavior.

## 2. Asymptotic growth and the three bounds

Let `f(n)` be the non-negative resource cost of an algorithm and let `g(n)` be
a non-negative comparison function for sufficiently large `n`. Asymptotic
notation describes the relationship between their **growth rates** after a
finite prefix of small inputs is set aside.

### Big-O: an asymptotic upper bound

We write `f(n) ∈ O(g(n))` when there are constants `c > 0` and `n₀` such that

```text
0 <= f(n) <= c * g(n)       for every n >= n₀
```

In words, **Big-O is an upper bound**: beyond some threshold, `f` grows no
faster than a constant multiple of `g`. The constants may depend on the
algorithm and the cost model, but not on the growing input `n`.

Big-O is allowed to be loose. For example, `3n + 7 ∈ O(n)` and also
`3n + 7 ∈ O(n²)`. The second statement is true but less informative. In
algorithm discussions, people often say “the algorithm is O(n)” when they
mean the tight order is linear; rigorous analysis should distinguish the
upper-bound relation from the more precise `Θ(n)` statement.

### Big-Omega: an asymptotic lower bound

We write `f(n) ∈ Ω(g(n))` when there are constants `c > 0` and `n₀` such that

```text
0 <= c * g(n) <= f(n)       for every n >= n₀
```

In words, **Big-Omega is a lower bound**: beyond some threshold, `f` grows at
least as fast as a constant multiple of `g`. For example, an algorithm that
must inspect every one of `n` input items has a lower bound of `Ω(n)` in that
model. Big-Omega does not automatically mean a useful best-case lower bound;
the input case and the quantity being bounded still matter.

### Big-Theta: a tight asymptotic bound

We write `f(n) ∈ Θ(g(n))` when there are constants `c₁ > 0`, `c₂ > 0`, and
`n₀` such that

```text
0 <= c₁ * g(n) <= f(n) <= c₂ * g(n)       for every n >= n₀
```

In words, **Big-Theta is a tight bound**: `f` is eventually trapped between
two constant multiples of `g`. It captures the same asymptotic growth from
both directions. Equivalently, for the same `f` and `g`, `f ∈ Θ(g)` means
`f ∈ O(g)` and `f ∈ Ω(g)`.

### Relationship diagram

```text
relationships among the concepts

              f(n) in Theta(g(n))
               /              \
              /                \
   f(n) in O(g(n))       f(n) in Omega(g(n))
      upper bound             lower bound

Theta gives both bounds for the same comparison function.
An O statement alone may be loose; an Omega statement alone may be loose.
```

The symbols are relations, not speed labels. A function can satisfy many
upper bounds and many lower bounds. The useful question is: “Which bound is
tight for the specified case, input parameters, and cost model?”

### A concrete bound check

For `f(n) = 4n + 9`, the following are all true:

- `f(n) ∈ O(n)` because for `n ≥ 1`, `4n + 9 ≤ 13n`.
- `f(n) ∈ Ω(n)` because for `n ≥ 1`, `4n + 9 ≥ 4n`.
- Therefore `f(n) ∈ Θ(n)`.
- It is also true that `f(n) ∈ O(n²)`, but `O(n²)` is not tight.

The finite threshold `n₀` matters. Small inputs can have irregular costs and
do not disprove an asymptotic statement. The constants and threshold must be
fixed independently of the later input size.

## 3. Time complexity and space complexity

### Time complexity

**Time complexity** is the growth of the algorithm's work under the chosen
cost model. Count how often loops execute, how many times recursion expands,
how much work occurs at each level, and whether an operation such as a lookup
is itself constant, logarithmic, or linear under the chosen representation.

Typical time classes, ordered by eventual growth, are:

```text
growth hierarchy (for sufficiently large n)

1  <  log n  <  n  <  n log n  <  n^2  <  n^3  <  2^n  <  n!
constant   logarithmic  linear  linearithmic  quadratic  cubic  exponential  factorial
```

This is an eventual comparison, not a promise that a small `n` with one
algorithm is faster than every small `n` with another. Logarithm bases differ
only by a constant factor: `log₂ n = log₁₀ n × log₁₀ 2`, so the base is
usually omitted in asymptotic notation unless the exact count matters.

Common simplifications are justified by growth:

- `7n + 20 ∈ Θ(n)`; the linear term dominates the constant.
- `5n² + 3n + 1 ∈ Θ(n²)`; the quadratic term dominates the lower terms.
- `n + n² ∈ Θ(n²)`; the larger-order term dominates the sum.
- `n log n + n ∈ Θ(n log n)`; the extra linear work is asymptotically
  smaller.

These rules do not authorize dropping a term when parameters are independent.
For example, `O(m + n)` is not generally `O(n)` unless a relationship between
`m` and `n` has been stated.

### Space complexity

**Space complexity** is the growth of memory used as the input grows. State
which space is being measured:

- **Total space** includes the input representation, output, metadata, and
  temporary working storage.
- **Auxiliary space** counts additional working memory beyond the input (and,
  by convention, often excludes the output). This convention must be named.
- **Peak space** is the maximum live memory at one point; cumulative
  allocation over the entire run is a different measurement.
- A recursive call stack is space. A loop that uses a fixed number of local
  variables has `O(1)` auxiliary space even if it runs for `n` iterations.

Time and space can trade off. A lookup table may spend `O(n)` auxiliary space
to reduce repeated work, while a recomputing algorithm may use `O(1)` extra
space and more time. Neither resource automatically dominates the other.

### Time/space comparison table

| Question | Time complexity | Space complexity |
|---|---|---|
| What grows? | Work or cost-model events | Live memory or allocated storage |
| Typical parameter | Input length, `V`, `E`, `m`, `n` | Same parameters, plus output/recursion state |
| Typical proof tool | Loop counts and recurrences | Live objects, buffers, tables, and call depth |
| Common mistake | Treating Big-O as a stopwatch value | Counting only the input or ignoring recursion |
| Useful statement | “Worst-case time is `Θ(n log n)`” | “Auxiliary space is `O(n)`” |

An algorithm can be `Θ(n)` in time and `Θ(1)` in auxiliary space, or
`Θ(n²)` in time and `Θ(n)` in auxiliary space. Always attach the resource,
case, input parameters, and convention to the claim.

## 4. Relationships among the concepts

The terms in the exact task definition are connected but not interchangeable:

1. **Algorithm analysis** is the overall activity: choose the input-size
   parameters and cost model, count work and memory, and state assumptions.
2. **Time complexity** and **space complexity** are two resource dimensions
   produced by that analysis. They may have different growth rates.
3. **Big-O**, **Big-Theta**, and **Big-Omega** are mathematical languages for
   stating the asymptotic upper, tight, and lower relationships of a resource
   function to a comparison function.
4. A time statement can be Big-O while a space statement is Big-Theta, for
   example “worst-case time `O(n²)`, auxiliary space `Θ(n)`.” The bound symbol
   belongs to the particular resource and case being described.
5. Best-case, average-case, and worst-case are ways to choose or summarize
   inputs; Big-O/Theta/Omega are ways to state growth. “Worst-case `O(n)`” and
   “best-case `Ω(1)`” answer different questions.

The following table keeps the dimensions separate:

| Dimension | Example of a complete claim | What it says |
|---|---|---|
| Resource | Time | Counted work, not memory |
| Case | Worst-case | Maximum cost over inputs of size `n` |
| Bound | `Θ(n log n)` | Tight asymptotic growth |
| Space convention | Auxiliary | Working memory beyond the input/output convention |
| Parameters | `V`, `E` | Which parts of the input grow |

For a graph routine, “worst-case time `O(V + E)` and auxiliary space `O(V)`”
is more informative than “it is `O(n)`.” The former exposes the input model and
the resource distinction; the latter hides both.

## 5. Practical worked examples

The pseudocode in these examples is illustrative. It is not Arc source and is
not used to claim that the Arc compiler or evaluator implements these
algorithms.

### Worked example: linear scan

Consider a membership test over an unsorted array:

```text
contains(a, target):
    for i from 0 through n - 1:
        if a[i] == target:
            return true
    return false
```

The loop performs one comparison per inspected element:

- **Best-case time:** `Θ(1)` when the first element matches.
- **Worst-case time:** `Θ(n)` when the target is absent or is last.
- **Average-case time:** `Θ(n)` under a distribution in which a successful
  target is equally likely at any position (the expected comparisons are
  `(n + 1) / 2`), or when misses are included with a nonzero constant share.
- **Auxiliary space:** `Θ(1)` because the loop keeps only a fixed number of
  variables beyond the array.

This example shows why “the complexity” needs a case. Best-case `Θ(1)` does
not contradict worst-case `Θ(n)`; they summarize different inputs.

### Worked example: nested loops

```text
total = 0
for i from 1 through n:
    for j from 1 through n:
        total = total + 1
```

The inner body runs `n` times for each of `n` outer iterations, for exactly
`n × n = n²` executions. The time is `Θ(n²)` and the auxiliary space is
`Θ(1)`. If the inner loop instead runs from `1` through `i`, the total is

```text
1 + 2 + ... + n = n(n + 1) / 2 = (n^2 + n) / 2 = Theta(n^2)
```

The triangular loop is still quadratic even though its exact count is about
half of `n²`. Constants affect measured speed, not the eventual class.

```text
nested-loop diagram

        j = 1  2  3  ...  n
i = 1       x  x  x  ...  x
i = 2       x  x  x  ...  x
i = 3       x  x  x  ...  x
...         .  .  .       .
i = n       x  x  x  ...  x

number of cells = n rows * n columns = n^2
```

### Worked example: binary search

For a sorted array, binary search compares the target with the middle item and
keeps only the half that could still contain the target:

```text
binary-search interval sizes

before:       [--------------------------------]  n
after 1:               [----------------]        n/2
after 2:                    [--------]            n/4
after 3:                        [----]            n/8
...
after k:                         [1]              n / 2^k
```

After `k` halvings, `n / 2^k ≤ 1`, so `k ≥ log₂ n`. The recurrence

```text
T(n) = T(floor(n / 2)) + Theta(1)
```

gives worst-case time `Θ(log n)`. With an iterative implementation, auxiliary
space is `Θ(1)`; with a recursive implementation, the call stack has depth
`Θ(log n)`, so auxiliary space is `Θ(log n)`. For `n = 32`, at most about five
halvings are needed before one candidate remains, ignoring a small constant
for endpoint handling.

Binary search demonstrates a time/space implementation choice without
changing the abstract search result.

### Worked example: dominant growth term

Suppose a routine's counted work is

```text
f(n) = 8n^2 + 3n + 20
```

The quadratic term dominates for large `n`. For `n ≥ 1`, the lower-order terms
can be bounded by constant multiples of `n²`, so

```text
f(n) in O(n^2)
f(n) in Omega(n^2)
f(n) in Theta(n^2)
```

It is also true that `f(n) ∈ O(n³)`, but that is a loose upper bound. The
useful tight statement is `Θ(n²)`. The simplification does not say the `8`,
`3`, and `20` are irrelevant to real performance; it says they do not change
the eventual growth class under this model.

### Worked example: recursive algorithm

Consider a divide-and-conquer procedure that splits the input into two halves,
recursively processes both halves, and performs linear work to combine their
results:

```text
solve(n):
    if n <= 1: return
    solve(floor(n / 2))
    solve(ceil(n / 2))
    combine the results in Theta(n) work
```

Its time recurrence is approximately

```text
T(n) = 2T(n / 2) + Theta(n)
```

At each recursion level, the total combine work is `Θ(n)`. There are
`Θ(log n)` levels, so the total time is `Θ(n log n)`. If the combine step
needs a buffer containing all `n` items, auxiliary space is `Θ(n)` plus a
`Θ(log n)` call stack; the dominant auxiliary bound is `Θ(n)`. If the combine
step uses only constant extra memory, the call stack can make auxiliary space
`Θ(log n)` instead. The recurrence, not the word “recursive” alone, determines
the time class.

### Worked example: auxiliary space

Compare two ways to compute the sum of `n` values:

```text
sum-in-place(a):
    total = 0
    for each x in a:
        total = total + x
    return total

copy-then-sum(a):
    b = a complete copy of the n values
    sum b with a loop
```

Both take `Θ(n)` time under the RAM model. `sum-in-place` uses `Θ(1)` auxiliary
space, while `copy-then-sum` uses `Θ(n)` auxiliary space. If the input itself
is counted, both have total live storage that includes the original `n` values;
the distinction is why a space claim must state its convention.

The same principle applies to a recursive function. A recursion depth of `n`
with constant-sized frames has `Θ(n)` auxiliary stack space even if the body
does only constant work at each level.

### Worked example: graph parameters

Let a graph have `V` vertices and `E` edges. A traversal that examines each
vertex once and each adjacency-list edge once has time `Θ(V + E)` and commonly
uses `Θ(V)` auxiliary space for a visited set and worklist. An adjacency
matrix uses `Θ(V²)` storage even when `E` is small. Therefore the statement
“the graph algorithm is linear” is incomplete unless the author says linear in
which parameter and which representation.

## 6. Common misconceptions

1. **“Big-O is the exact running time.”** Big-O is an asymptotic upper bound.
   It can hide constants, lower-order terms, input cases, and the cost-model
   choice. A tight statement such as `Θ(n)` carries more information about
   growth, but neither notation is a millisecond measurement.
2. **“Big-Theta means the algorithm is fast.”** Big-Theta describes growth,
   not an absolute speed. `Θ(n)` may be too slow for a huge input, and a
   `Θ(n²)` routine may be practical for a small bounded input.
3. **“Big-O ignores constants completely.”** Constants are suppressed in the
   asymptotic class, but they affect real runtime, memory use, thresholds, and
   which implementation is faster for practical input sizes.
4. **“Worst-case means what happens on every input.”** Worst-case is the
   maximum over inputs of a specified size. Most inputs may be cheaper; the
   worst-case bound only promises that no input in the class exceeds the
   stated upper bound (after the asymptotic threshold).
5. **“Space complexity counts only the input.”** Space may include output,
   tables, temporary buffers, objects, allocator overhead, and recursion
   frames. A statement must distinguish total from auxiliary space.
6. **“Big-O, Big-Theta, and Big-Omega are three speed categories.”** They are
   upper, tight, and lower mathematical relations. An algorithm can have all
   three relations with different comparison functions, such as `O(n²)`,
   `Ω(n)`, and `Θ(n log n)` only when those claims are mutually consistent;
   the tight statement is the most informative one in that example.
7. **“Dropping lower-order terms makes two implementations identical.”** It
   only makes their eventual growth class the same. `1000n` and `n` are both
   `Θ(n)` but can differ greatly in observed cost over the relevant range.
8. **“A logarithm is always a single step.”** `log n` grows slowly, but it is
   not constant. An algorithm that repeatedly halves input has logarithmic
   rather than constant time.
9. **“A recursive algorithm automatically uses exponential space.”** Space is
   determined by the maximum number and size of live frames/objects. A
   one-branch recursion of depth `n` may use `Θ(n)` space; branching calls can
   also release frames or share work depending on the implementation.
10. **“An average-case bound is meaningful without assumptions.”** An average
    requires a probability distribution or input model. Changing that model
    can change the expected complexity.

## 7. Knowledge-check questions and answers

1. What quantity should be named before writing a complexity function?

   **Answer:** the size of the input.

2. What does `f(n) ∈ O(g(n))` provide?

   **Answer:** an asymptotic upper bound.

3. What does `f(n) ∈ Θ(g(n))` provide?

   **Answer:** a tight asymptotic bound.

4. What does `f(n) ∈ Ω(g(n))` provide?

   **Answer:** an asymptotic lower bound.

5. Why does `8n² + 3n + 20` have a quadratic tight bound?

   **Answer:** the dominant growth term is `n²`.

6. What is auxiliary space?

   **Answer:** auxiliary space: working memory beyond the input/output convention.

7. What is the usual worst-case time of a linear scan over an unsorted array?

   **Answer:** `Θ(n)`.

8. What is the usual time of repeatedly halving a search interval?

   **Answer:** `Θ(log n)`.

9. Does `O(n²)` by itself prove that an algorithm is exactly quadratic?

   **Answer:** no; Big-O may be a loose upper bound, so a tight `Θ` statement
   is needed for exact asymptotic order.

10. Why can a loop use `Θ(1)` auxiliary space while taking `Θ(n)` time?

    **Answer:** it may process `n` iterations while retaining only a fixed
    number of live variables.

11. What two facts are needed to interpret an average-case complexity?

    **Answer:** the cost model and an input probability distribution.

12. If `f(n) ∈ Θ(g(n))`, which one-sided relations follow for the same `g`?

    **Answer:** both `O(g(n))` and `Ω(g(n))`.

## 8. Evidence coverage matrix

| Requirement | Covered by this record | Bounded evidence |
|---|---|---|
| Algorithm analysis | Input-size parameters, cost models, case distinctions, counting work and memory | Focused public-artifact test checks the exact definition and analysis vocabulary |
| Big-O | Formal eventual upper-bound definition, loose-bound example, interpretation | Focused test checks the upper-bound relationship and knowledge-check answer |
| Big-Theta | Formal two-sided definition, tight-growth examples, relation to O and Ω | Focused test checks the tight-bound relationship and answer |
| Big-Omega | Formal eventual lower-bound definition and lower-bound example | Focused test checks the lower-bound relationship and answer |
| Time complexity | Cost-model work, growth hierarchy, best/average/worst cases, time examples | Focused test checks time/space relationship and class vocabulary |
| Space complexity | Total, auxiliary, peak, output, and recursion-stack distinctions | Focused test checks the auxiliary-space answer and bounded evidence |
| Comparisons/relationships | Bound implication diagram, time/space table, case-vs-bound explanation | Focused test checks the relationships section and the three bound phrases |
| Practical worked examples | Linear scan, nested loops, binary search, dominant term, recursion, auxiliary space, graph parameters | Focused test checks five named worked examples; calculations are reproducible by inspection |
| Diagrams | Growth hierarchy, bound relationship, nested-loop grid, binary-search shrinking interval | Focused test checks text diagrams; no graphics dependency is required |
| Common misconceptions | Ten corrections about bounds, constants, cases, logarithms, and space | Focused test checks five representative misconception statements |
| Knowledge checks | Twelve questions with direct answers | Focused test checks representative answer phrases and the section heading |
| Bounded reproducibility | Focused test, roadmap checks, generator gate, full suite, and whitespace check are listed | Commands are explicit and finite; no benchmark, network service, or unbounded experiment is required |
| Project boundaries | Learning-only status; temporary Stage 0, separate evaluator, native/self-hosting limits, and Task sequencing | Focused test checks the boundary phrases; no compiler source is imported by this record |

## 9. Bounded reproducible evidence and verification

The evidence is intentionally bounded to this public learning artifact, its
focused test, the existing roadmap/audit gates, and formatting checks. It is
not a performance benchmark and it does not prove that any particular machine
executes the pseudocode in a particular number of seconds.

```text
python -m unittest tests.test_learning_task_13 -v
python -m unittest tests.test_roadmap_audit -v
python scripts/generate_task_audit.py
python -m unittest discover -s tests -v
git diff --check
```

The focused test is the direct public-artifact check for this record. The
roadmap audit and generator are bounded project gates that can cross-check the
exact authoritative definition, the record/test paths, and the task sequence.
The full-suite command is a reproducibility check, not a claim that unrelated
future tasks are complete. `git diff --check` catches whitespace errors but
does not evaluate the mathematics.

The intentional red-first result was the focused command above run before the
record existed: four tests produced the expected `FileNotFoundError` for the
missing Task 13 record. After this document was added, the same focused test
was rerun as the green verification gate.

### Preserved implementation boundaries

- Python 3.13.17 remains a **temporary Stage 0** bootstrap implementation
  language. This learning record is language-neutral and does not promote
  Python to an Arc runtime or application dependency.
- The **reference evaluator** remains a separate semantic oracle. Nothing in
  this document treats asymptotic pseudocode or evaluator behavior as compiler
  IR, native code, or a native benchmark.
- The intended first native target remains x86-64 Linux/ELF/System V AMD64;
  the current Windows host does not provide the complete native assembler /
  linker path. This record makes no native-compilation claim.
- Arc-written compiler work and **self-hosting** remain future milestones.
  Learning a complexity concept is not evidence that the compiler is written
  in Arc, memory-safe, native, or self-hosted.
- Task 812 remains `completed_out_of_sequence`; its existing CFG/IR evidence
  does not replace this global learning sequence and does not authorize a
  native or self-hosting claim.
- Tasks 14-16 remain `not_started` in this bounded scope. No sorting,
  searching, graph-algorithm, dynamic-programming, greedy, amortized,
  concurrency, or floating-point milestone is being started here.

**Verification conclusion:** Algorithm analysis has been defined as a
resource-and-input-size discipline; Big-O, Big-Theta, and Big-Omega have been
defined formally and compared; time and space complexity have been separated;
and the relationships, worked calculations, diagrams, misconceptions,
knowledge checks, evidence matrix, and bounded commands cover the exact Task
13 requirement. The record remains learning evidence only and preserves the
Stage 0, reference-evaluator, native, and self-hosting boundaries.
