# Global Task 14 — Algorithmic techniques

**Exact authoritative definition from `Arc.md`:** Study sorting, searching, graph traversal, shortest paths, dynamic programming, greedy methods, and amortized analysis.

**Status:** `verified` for this learning artifact after the focused public
record test passes.

This is a language-neutral learning and evidence record. It explains the
problem shapes, correctness ideas, trade-offs, and asymptotic costs of the
required techniques. The pseudocode is illustrative and is not Arc source. It
does not add Arc syntax, modify compiler source, execute an Arc program, or
claim native compilation or self-hosting. The task is complete only at the
narrow learning-artifact boundary documented here.

## 1. A common frame for algorithmic techniques

An **algorithm** is a finite, sufficiently precise procedure that maps an
input to an output or an observable result. An algorithmic technique is a
reusable way to organize such a procedure: ordering data, reducing a search
space, exploring a graph, decomposing a recurrence, making justified local
choices, or accounting for the cost of an operation sequence.

Every technique should be described with four questions:

1. **What is the input model?** For example, an array of `n` items, a graph
   with `V` vertices and `E` edges, or a sequence of `m` operations.
2. **What result is required?** A sorted ordering, a membership answer, a
   reachable set, a minimum path cost, an optimum value, or a cost guarantee.
3. **Why is the result correct?** State an invariant, an exchange argument,
   an induction on subproblems, or another proof obligation.
4. **What resources are used?** State time and auxiliary space separately,
   including the representation and any assumptions such as nonnegative edge
   weights or a sorted input.

The same algorithm can be correct under one input contract and incorrect
under another. Binary search requires sorted data; breadth-first search gives
shortest paths only when each edge has equal cost; Dijkstra requires
nonnegative edge weights; and a greedy rule needs a proof that its local
choice can be part of some global optimum. These preconditions are part of the
algorithm, not optional implementation comments.

The cost statements below use a RAM-style model in which a bounded-width
comparison, assignment, indexed access, and arithmetic operation costs
`Theta(1)`. For graphs, adjacency-list operations are counted so that a full
traversal can be `Theta(V + E)`. Different representations or arbitrary-size
integers can change the model and therefore the exact bound.

## 2. Sorting

**Sorting** rearranges a collection into nondecreasing, nonincreasing, or
otherwise specified key order. A correct sort preserves the multiplicity of
every input item: it changes positions, not which records exist.

### Core distinctions

- A **comparison sort** learns order only by comparing keys. In the general
  comparison model, the decision-tree lower bound is `Omega(n log n)` in the
  worst case, so merge sort and heap sort achieve the asymptotically optimal
  comparison bound. This is the comparison sorting case.
- A **non-comparison sort** uses properties of the keys, such as a bounded
  integer range or digit representation. Counting sort can be `Theta(n + k)`
  for `n` items with key range size `k`; it is not a contradiction of the
  comparison lower bound because it uses extra key information.
- A **stable** sort keeps equal-key records in their original relative order.
  Stability matters when sorting records by multiple fields in stages; this is
  the stable sorting guarantee.
- An **in-place** sort uses only a bounded amount of extra storage (or a
  representation-specific small amount). In-place does not mean “uses no
  memory”; recursion stacks and temporary variables still count.
- An **adaptive** sort benefits from existing order. Insertion sort is nearly
  linear when the input has few inversions, while a fixed comparison sort may
  do the same asymptotic work regardless of presortedness.

### Comparison table

| Algorithm | Best time | Average time | Worst time | Typical auxiliary space | Stable? | Main idea |
|---|---:|---:|---:|---:|---|---|
| Insertion sort | `Theta(n)` | `Theta(n^2)` | `Theta(n^2)` | `Theta(1)` | Yes | Insert each next item into a sorted prefix |
| Merge sort | `Theta(n log n)` | `Theta(n log n)` | `Theta(n log n)` | `Theta(n)` for arrays | Yes | Divide, sort halves, merge |
| Quicksort | `Theta(n log n)` expected | `Theta(n log n)` expected | `Theta(n^2)` | `Theta(log n)` expected stack | Usually no | Partition around a pivot |
| Heapsort | `Theta(n log n)` | `Theta(n log n)` | `Theta(n log n)` | `Theta(1)` | No | Repeatedly remove the heap maximum/minimum |
| Counting sort | `Theta(n + k)` | `Theta(n + k)` | `Theta(n + k)` | `Theta(n + k)` | Can be | Count occurrences in a bounded key range |

The right choice depends on the input contract and the engineering goal. A
stable merge sort may be preferable for records with secondary keys; an
in-place heapsort gives a worst-case bound with little extra storage; and
counting sort is attractive when `k` is small relative to `n` but can be poor
when the key range is enormous.

### Worked example: insertion sort

For the input `[5, 2, 4, 6, 1, 3]`, insertion sort maintains a sorted prefix:

```text
start       [5, 2, 4, 6, 1, 3]
insert 2    [2, 5, 4, 6, 1, 3]
insert 4    [2, 4, 5, 6, 1, 3]
insert 6    [2, 4, 5, 6, 1, 3]
insert 1    [1, 2, 4, 5, 6, 3]
insert 3    [1, 2, 3, 4, 5, 6]
```

The loop invariant is: before inserting position `i`, positions `0` through
`i - 1` contain exactly the original first `i` items in sorted order. Moving
larger items one position to the right preserves the items and creates the
slot for the next key. At the end, the prefix is the entire array, so the
result is sorted. The number of shifts equals the number of inversions in the
input; this explains both the `Theta(n)` best case and the `Theta(n^2)` worst
case.

### Divide-and-conquer relationship

Merge sort illustrates **divide and conquer**: divide into smaller instances,
solve them recursively, and combine their results. Its recurrence is

```text
T(n) = 2 T(floor(n / 2)) + Theta(n)
```

There are `Theta(log n)` levels and `Theta(n)` merge work per level, giving
`Theta(n log n)`. Quicksort also divides, but its partition sizes depend on
the pivot. Balanced partitions give the expected `Theta(n log n)` behavior;
repeatedly choosing an extreme pivot gives the `Theta(n^2)` worst case.

## 3. Searching

**Searching** determines whether a requested item exists, finds an item or
position, or returns the best match under a specified ordering. Search cost is
determined by what structure the input provides.

| Method | Required structure | Typical time | Extra space | Important limitation |
|---|---|---:|---:|---|
| Linear search | None | `Theta(n)` worst case | `Theta(1)` | May inspect every item |
| Binary search | Sorted random-access sequence | `Theta(log n)` | `Theta(1)` iterative | Ordering must be maintained |
| Hash lookup | Hash table and suitable hash/equality | `Theta(1)` expected | `Theta(n)` table | Worst case can degrade; no sorted order |
| Balanced search tree | Ordered tree invariant | `Theta(log n)` | `Theta(n)` structure | Updates must preserve balance |

### Worked example: binary search

Search for `21` in the sorted array `[3, 8, 12, 17, 21, 29, 42]`:

```text
candidate interval       middle             decision
[3, 8, 12, 17, 21, 29, 42]  17              target is to the right
[21, 29, 42]                 29              target is to the left
[21]                         21              found
```

Each comparison discards about half of the remaining candidates. After `k`
steps the interval has at most `n / 2^k` items; setting that value to one
gives `k = Theta(log n)`. The correctness invariant is that if the target is
present, it remains inside the candidate interval. The precondition that the
array is sorted is what makes the discard decision valid. If insertion and
deletion are frequent, maintaining a sorted array may cost `Theta(n)` per
update, so a hash table or balanced tree can be a better overall design.

Search and sorting are often paired: sorting costs time up front but enables
repeated binary searches, ordered output, duplicate grouping, and merge-based
operations. Whether that trade-off is worthwhile depends on the number of
queries and updates.

## 4. Graph traversal

A graph is `G = (V, E)`, with vertices `V` and edges `E`. It may be directed
or undirected, weighted or unweighted. An adjacency list stores each vertex's
neighbors and supports a full traversal in `Theta(V + E)` time and `Theta(V)`
auxiliary space. An adjacency matrix uses `Theta(V^2)` space and can test a
particular edge in `Theta(1)` time, but scanning all neighbors can cost
`Theta(V)` per vertex.

### Breadth-first search

**Breadth-first search (BFS)** explores a graph in layers from a start vertex.
It uses a queue and marks a vertex when it is first discovered. In an
unweighted graph, the first discovery distance is the minimum number of
edges from the start.

The key invariant is: when a vertex is removed from the queue, all vertices
at smaller distance have already been processed, and its stored distance is
the shortest known number of edges. Every edge from a processed layer can add
only the next layer, so no shorter undiscovered route can later appear.

### Worked example: breadth-first search

For edges `A-B`, `A-C`, `B-D`, `C-E`, and `D-F`, start at `A`:

```text
graph layers

distance 0:              A
                         / \
distance 1:             B   C
                         |   |
distance 2:             D   E
                         |
distance 3:             F

queue trace: [A]
             [B, C]       after expanding A
             [C, D]        after expanding B
             [D, E]        after expanding C
             [E, F]        after expanding D
```

BFS visits every reachable vertex and edge at most a constant number of
times, so adjacency-list time is `Theta(V + E)` and queue/visited/predecessor
space is `Theta(V)`. It also reconstructs a shortest unweighted path by
following predecessor links backward from the target.

### Depth-first search

**Depth-first search (DFS)** follows one path as far as possible before
backtracking. It can use recursion or an explicit stack. Discovery and finish
times support useful classifications: a back edge can expose a directed cycle;
finishing all descendants before a vertex can support topological sorting in a
directed acyclic graph; and repeated DFS starts can find connected components.

DFS has the same adjacency-list asymptotic cost, `Theta(V + E)` time and
`Theta(V)` visited/stack space, but it does not in general produce shortest
paths by number of edges. BFS and DFS are both traversal methods; BFS gives a
layer guarantee, while DFS gives a nesting/backtracking structure.

## 5. Shortest paths

Given a weighted graph, a path's cost is the sum of its edge weights. The
single-source shortest-path problem asks for the minimum cost from one source
to every reachable vertex, while the all-pairs problem asks for every source-
destination pair. A negative cycle reachable from the source makes a finite
shortest distance undefined because the cycle can be repeated to reduce cost
without bound.

### Choosing a shortest-path algorithm

| Algorithm | Graph/weight condition | Result | Typical time |
|---|---|---|---:|
| BFS | Unweighted or equal edge weights | Single-source minimum edge count | `Theta(V + E)` |
| Dijkstra | All edge weights nonnegative | Single-source minimum weight | `O((V + E) log V)` with a binary heap |
| Bellman-Ford | Negative edges allowed; no reachable negative cycle for finite answers | Single-source minimum weight and negative-cycle detection | `Theta(VE)` |
| Floyd-Warshall | Dense/all-pairs setting; no negative cycle for finite answers | All-pairs minimum weight | `Theta(V^3)` |

Most of these algorithms use **relaxation**. For edge `u -> v` of weight
`w`, if `dist[u] + w < dist[v]`, replace `dist[v]` and record `u` as its
predecessor. The relaxation rule is simple; the algorithm-specific invariant
determines when a distance is safe to finalize.

### Dijkstra's greedy invariant

Dijkstra repeatedly selects the unsettled vertex with the smallest tentative
distance and finalizes it. With nonnegative edge weights, any alternate path
that reaches that vertex later must already have a prefix at least as costly as
the selected tentative distance. Therefore no future relaxation can improve
it. This is a greedy method whose proof depends exactly on the nonnegative
weight precondition.

### Worked example: Dijkstra

Use directed edges `A-B:4`, `A-C:1`, `C-B:2`, `B-D:1`, and `C-D:5`, with
source `A`:

```text
step     finalized       tentative distances (A, B, C, D)
start    none            (0, infinity, infinity, infinity)
1        A               (0, 4, 1, infinity)
2        C               (0, 3, 1, 6)
3        B               (0, 3, 1, 4)
4        D               (0, 3, 1, 4)
```

The shortest route to `D` is `A -> C -> B -> D` with cost `1 + 2 + 1 = 4`,
not the direct-looking route `A -> C -> D` with cost `6`. Dijkstra is correct
here because every edge weight is nonnegative. With a negative edge, a vertex
that looked cheapest could later be improved through an unsettled vertex;
Bellman-Ford is the safer general single-source method for negative edges.

## 6. Dynamic programming

**Dynamic programming (DP)** solves an optimization or counting problem by
breaking it into subproblems, storing the result of each relevant subproblem,
and reusing it. Two conditions make this useful:

- **Overlapping subproblems:** the recursive decomposition asks for the same
  subproblems repeatedly.
- **Optimal substructure:** an optimal solution can be composed from optimal
  solutions to the appropriate smaller subproblems, after the state captures
  all information that affects future choices.

DP has two common evaluation styles:

- **Memoization** is top-down recursion plus a cache. It evaluates only states
  reached by the requested input, but uses call-stack space.
- **Tabulation** is bottom-up filling of a table in dependency order. It makes
  the evaluation order explicit and often avoids recursion.

To design a DP, define the state, write the recurrence, identify base cases,
choose a dependency-respecting order, and state how a stored state reconstructs
the answer. If there are `S` states and each state examines `R` transitions,
the usual time is `Theta(SR)` and table space is `Theta(S)` before any
compression.

### Worked example: 0/1 knapsack

Items have `(weight, value)` pairs `(2, 3)`, `(3, 4)`, and `(4, 5)`, and the
capacity is `5`. Each item may be taken at most once. Let `K[i][c]` be the
maximum value using the first `i` items with capacity `c`:

```text
K[i][c] = max(
    K[i - 1][c],                         # do not take item i
    value[i] + K[i - 1][c - weight[i]]   # take item i when it fits
)
```

The row for capacity `5` evolves as follows:

```text
items considered       best value at capacity 5
none                    0
(2, 3)                  3
(2, 3), (3, 4)          7
all three               7
```

The optimum is `7`, taking the weight-2 and weight-3 items. The recurrence is
correct because every feasible optimum either excludes the next item or
includes it; after inclusion, the remaining capacity is a smaller subproblem.
There are `3 * 5` nontrivial states here, so the general `n`-item,
capacity-`C` algorithm is `Theta(nC)` time and `Theta(nC)` table space, or
`Theta(C)` space with a carefully ordered one-dimensional table when only the
value is needed. That pseudo-polynomial bound depends on the numeric capacity;
it is not automatically polynomial in the number of bits used to encode `C`.

DP differs from ordinary divide and conquer because divide-and-conquer
subproblems are ideally independent, while DP deliberately shares results of
overlapping subproblems. DP also differs from a greedy method: DP may compare
multiple future choices, while a greedy method commits to a local choice and
needs a separate proof that the commitment is safe.

## 7. Greedy methods

A **greedy method** constructs a solution step by step, choosing the locally
best feasible option according to a rule and never revisiting that choice.
Greedy algorithms are often fast and simple, but local plausibility is not a
correctness proof. A valid greedy proof commonly uses:

- an **exchange argument**, showing that an optimal solution can exchange its
  first choice for the greedy choice without becoming worse; or
- a **cut/property argument**, showing that the selected edge or item is safe
  across a relevant boundary.

### Worked example: interval scheduling

Use half-open intervals `[start, finish)`, so an interval ending at time `4`
does not overlap one starting at `4`. Given `(1,4)`, `(3,5)`, `(0,6)`,
`(5,7)`, `(3,9)`, `(6,10)`, `(8,11)`, and `(12,16)`, repeatedly choose the
compatible interval with the earliest finish time:

```text
sort by finish time:
(1,4), (3,5), (0,6), (5,7), (3,9), (6,10), (8,11), (12,16)

choose (1,4)
skip   (3,5), (0,6)
choose (5,7)
skip   (3,9), (6,10)
choose (8,11)
choose (12,16)

result: (1,4), (5,7), (8,11), (12,16)
```

The exchange argument is the key: take any optimal schedule and look at its
first interval. Replacing that interval with the compatible interval that
finishes earliest cannot reduce the room left for the rest of the schedule.
Repeat the argument on the remaining suffix. Therefore the greedy schedule
uses the maximum possible number of non-overlapping intervals. Sorting costs
`Theta(n log n)` and the scan costs `Theta(n)`, for `Theta(n log n)` total
time and `Theta(n)` or implementation-dependent sorting space.

Greedy success is problem-specific. Fractional knapsack is greedy by value per
unit weight because an item can be split; 0/1 knapsack is not generally solved
by the same rule because indivisible choices can block a better combination.
For example, capacity `50` with items `(weight,value) = (10,60), (20,100),
(30,120)` makes ratio-greedy choose the first two for value `160`, while the
last two fit exactly for value `220`. DP is appropriate for that 0/1 variant.

## 8. Amortized analysis

**Amortized analysis** bounds the average cost per operation over every
allowed sequence of operations, without using a probability distribution. It
does not say that each individual operation is cheap; it says that expensive
operations are paid for by enough cheap operations or by stored potential.

Three equivalent proof styles are common:

1. **Aggregate method:** bound the total cost of any sequence of `m`
   operations by `T(m)`, then the amortized cost is `T(m) / m`.
2. **Accounting method:** charge each operation an amortized amount, saving
   credits on cheap operations and spending them on future expensive work.
   The account must never become negative for any valid prefix.
3. **Potential method:** define nonnegative potential `Phi(state)`. For an
   operation with actual cost `c_i`, charge
   `a_i = c_i + Phi(state_i) - Phi(state_{i-1})`. Summing telescopes to the
   actual total plus the final-minus-initial potential.

### Worked example: dynamic array append

Suppose a dynamic array doubles capacity when full. Most appends copy no
elements, but an append at capacities `1`, `2`, `4`, and `8` copies the whole
old array:

```text
append number        1  2  3  4  5  6  7  8  9
capacity after       1  2  4  4  8  8  8  8 16
copies on resize     0  1  2  0  4  0  0  0  8
```

The first `n` appends copy at most `1 + 2 + 4 + ... + 2^k < 2n` elements,
plus `n` ordinary writes. The total is `O(n)`, so the amortized cost of an
append is `O(1)`, even though one resize operation can cost `Theta(n)`.
With an accounting proof, charge each append a constant number of credits;
the credits saved by earlier appends pay for the later copies. With a
potential proof, use a potential proportional to the unused capacity or the
number of stored items after a resize; the potential rises during cheap
appends and falls to pay for copying.

This guarantee is different from worst-case per-operation time and from
average-case analysis. Amortized analysis is deterministic over every valid
sequence; average-case analysis depends on a probability distribution over
inputs or operations. A dynamic array has `Theta(n)` worst-case time for one
resize but `O(1)` amortized append time over a sequence.

## 9. Relationships among the techniques

The techniques solve different parts of larger algorithm designs:

| Technique | Natural result | Connects to | Important condition |
|---|---|---|---|
| Sorting | Ordered records | Binary search, duplicate grouping, greedy selection | Ordering key and stability needs |
| Searching | Found/not found, position, or best match | Sorted arrays, hash tables, trees | Structure determines lookup cost |
| BFS | Reachability and minimum edge count | Unweighted shortest paths | Equal edge cost for shortest-path claim |
| DFS | Reachability, components, cycles, topological order | Graph structure and dependency analysis | Does not generally minimize path cost |
| Dijkstra | Single-source weighted shortest paths | Greedy methods and relaxation | All edge weights nonnegative |
| Bellman-Ford | Weighted paths with negative edges | Relaxation and negative-cycle detection | No reachable negative cycle for finite distances |
| Dynamic programming | Optimum/count over state space | Recurrences, memoization, tabulation | Overlapping subproblems and optimal substructure |
| Greedy | One committed construction | Exchange and cut-property proofs | Local choice must be globally safe |
| Amortized analysis | Sequence-level resource bound | Dynamic arrays, stacks, counters | A valid operation sequence and accounting proof |

Several relationships are especially important:

1. **Sorting enables search and greedy processing.** Sorting a set of
   intervals by finish time makes the interval-scheduling rule a single scan;
   sorting also makes binary search possible. The sort is preprocessing, so
   include its cost when reporting the complete operation.
2. **BFS is a shortest-path algorithm in a special graph.** Its layer order is
   Dijkstra's idea specialized to unit edge weights. If edge costs differ,
   layer count is not path cost.
3. **Dijkstra is a greedy algorithm with a graph-specific proof.** The
   nonnegative-weight condition is what makes the smallest tentative distance
   safe to finalize. Removing that condition removes the proof.
4. **DP and greedy both exploit structure but make different commitments.** DP
   keeps enough states to compare alternatives; greedy discards alternatives
   after a local choice and must prove that no discarded choice was needed.
   Dynamic programming and greedy methods can solve related optimization
   problems, but they require different evidence for correctness.
5. **Traversal and shortest paths use different correctness claims.** A DFS
   tree can prove reachability or expose a cycle without being a minimum-cost
   path tree. A shortest-path predecessor tree needs a distance invariant.
6. **Amortized analysis is orthogonal to the algorithmic strategy.** A stack,
   hash table, dynamic array, or graph routine can be implemented with a
   sequence-level guarantee; amortized `O(1)` is not a replacement for a
   sorting, search, traversal, or optimization algorithm.

## 10. Common misconceptions

### “Binary search works on an unsorted array.”

It does not. Binary search discards a half based on the ordering relation. On
unsorted data that decision is unjustified; use linear search, establish an
ordering first, or use a different index structure.

### “BFS always gives a shortest weighted path.”

BFS gives a shortest path by number of edges, which equals minimum weight only
when every edge has the same nonnegative cost (usually unit cost). Weighted
graphs need an appropriate shortest-path algorithm.

### “Dijkstra handles negative edge weights.”

Dijkstra handles nonnegative edge weights. A negative edge can improve a
vertex after Dijkstra has finalized it, invalidating the greedy invariant.
Use Bellman-Ford when negative edges are allowed and detect reachable negative
cycles when finite answers are required.

### “Dynamic programming is just recursion.”

Recursion is only one evaluation mechanism. DP requires a state, recurrence,
base cases, and reuse of overlapping subproblem results. Memoized recursion and
bottom-up tabulation are two implementations of the same DP structure.

### “Greedy choices are always globally optimal.”

Greedy choices are not automatically safe. Interval scheduling has a proof for
earliest finish; 0/1 knapsack supplies a counterexample to a simple value-ratio
rule. A local rule needs an exchange, cut, or equivalent correctness proof.

### “Amortized means every operation is fast.”

Amortized analysis permits occasional expensive operations. It bounds the total
cost of every valid sequence, so one operation can be `Theta(n)` while the
sequence average is `O(1)`. That is not the same as saying every operation is
worst-case `O(1)` or that an input distribution was sampled.

### “A lower asymptotic cost always means a faster program.”

Asymptotic classes suppress constants, hardware effects, cache behavior, and
small-input crossover points. A `Theta(n log n)` method may lose to a simple
`Theta(n^2)` method for small `n`, although the growth comparison eventually
favors the former.

## 11. Knowledge-check questions and answers

### 1. What must a correct sorting algorithm preserve?

**Answer:** A valid ordering of the input items while preserving the
multiplicity of every item. Stability adds the separate requirement that equal
keys keep their relative order.

### 2. Which traversal gives shortest paths by number of edges in an unweighted graph?

**Answer:** Breadth-first search. Its queue processes vertices in nondecreasing
layer distance from the source.

### 3. What edge-weight condition does Dijkstra require?

**Answer:** Nonnegative edge weights. That condition makes the smallest
tentative distance safe to finalize.

### 4. What two properties make dynamic programming reusable?

**Answer:** Overlapping subproblems and optimal substructure. The state must
also retain the information needed to apply those properties correctly.

### 5. What proof commonly establishes a greedy rule?

**Answer:** An exchange argument. It shows that an optimal solution can adopt
the greedy first choice without losing quality, after which the argument is
repeated on the remaining subproblem.

### 6. What tool can express an amortized cost for one operation?

**Answer:** A potential function. The actual cost plus the change in potential
is the charged amortized cost, and the potential terms telescope over a
sequence.

### 7. Why can a graph traversal be `Theta(V + E)` instead of `Theta(V^2)`?

**Answer:** With adjacency lists, the algorithm visits each reachable vertex
and scans each incident edge a constant number of times. An adjacency matrix
has `Theta(V^2)` representation size and may require scanning `V` possible
neighbors per vertex.

### 8. When is a `Theta(nC)` knapsack DP called pseudo-polynomial?

**Answer:** When `C` is a numeric capacity whose value can be exponentially
larger than its binary encoding length. The runtime is polynomial in `n` and
the numeric value `C`, not necessarily polynomial in the input bit length.

## 12. Evidence coverage matrix

| Requirement | Definition and relationship evidence | Worked or visual evidence | Public verification seam |
|---|---|---|---|
| Sorting | Comparison/non-comparison, stable/in-place/adaptive distinctions; merge/quicksort relationship | Insertion sort trace, invariant, comparison table, divide-and-conquer recurrence | `tests/test_learning_task_14.py` topic/relationship checks |
| Searching | Linear, binary, hash, and tree search conditions and trade-offs | Binary-search interval trace and sorted-input precondition | Focused record test checks searching and binary-search coverage |
| Graph traversal | BFS/DFS definitions, invariants, adjacency-list complexity, traversal relationship | BFS layers and queue trace | Focused record test checks BFS/DFS and graph-traversal terms |
| Shortest paths | BFS, Dijkstra, Bellman-Ford, Floyd-Warshall conditions and relaxation relationship | Dijkstra distance table and path reconstruction | Focused record test checks Dijkstra/Bellman-Ford and weighted-path conditions |
| Dynamic programming | State, recurrence, memoization/tabulation, overlapping subproblems, optimal substructure | 0/1 knapsack recurrence and table result | Focused record test checks DP relationship and knapsack example |
| Greedy methods | Local choice, feasibility, exchange/cut proof, DP contrast | Interval-scheduling trace and 0/1 knapsack counterexample | Focused record test checks greedy relationship and example |
| Amortized analysis | Aggregate, accounting, potential methods; sequence vs average-case distinction | Dynamic-array capacity/copy trace and `O(1)` amortized derivation | Focused record test checks potential method and append example |
| Cross-cutting correctness and cost | Invariants, correctness proofs, input contracts, time/space and worst/average cases | Graph layers, recurrences, tables, and complexity statements | Focused record test checks invariant/correctness/complexity and diagrams |
| Misconceptions and checks | Six named misconceptions and eight answered knowledge checks | Explanations immediately follow each misconception | Focused record test checks the required answer phrases |
| Boundaries and reproducibility | Learning-only status, bounded commands, Stage 0/reference/native/self-hosting limits | Evidence section below | Focused record test checks the boundary phrases and commands |

## 13. Bounded reproducible evidence and boundaries

The public artifact is deliberately checked through the document-reading test:

```text
python -m unittest tests.test_learning_task_14 -v
```

The required test-first red run happened before this record existed:

```text
exit code: 1
Ran 4 tests
FAILED (errors=4)
FileNotFoundError: ...\docs\learning\task-014-algorithmic-techniques.md
```

That failure was intentional: the test could not pass by silently accepting a
missing learning record. After the record was added, the same focused command
is the bounded green gate for this task. The actual green result on
2026-11-29 was:

```text
exit code: 0
Ran 4 tests
OK
```

The following commands are the repository's bounded companion checks and are
recorded for reproducibility. They are not used here to claim compiler
implementation:

```text
python -m unittest tests.test_roadmap_audit -v
python scripts/generate_task_audit.py
python -m unittest discover -s tests -v
git diff --check
```

In this scoped task, the audit/tracker files are intentionally preserved and
not regenerated. The focused test and the record itself are the Task 14
learning evidence; no audit or tracker status is changed by this document.

The following boundaries remain explicit:

- Python 3.13.17 remains the temporary **Stage 0** implementation language;
  this record does not make Python an Arc dependency or a transpilation target.
- Python 3.13.17 remains the temporary Stage 0 bootstrap boundary for this
  repository; the phrase is repeated without formatting so the evidence is
  easy to search and reproduce.
- The **reference evaluator** remains a separate semantic oracle. Nothing in
  this record claims that the evaluator implements these algorithms or that
  algorithm examples are Arc programs.
- Native x86-64 Linux/ELF compilation is not claimed. The current host/toolchain
  limitation remains outside this learning task.
- The compiler source, native backend, runtime, and Arc-written self-hosting
  boundary are unchanged. This is **not compiler implementation**.
- Task 812 remains `completed_out_of_sequence`; its CFG/MIR work does not
  satisfy, supersede, or justify skipping the global learning sequence.
- Tasks 15-16 are outside this record and are not started here.

No source file under `compiler/`, `runtime/`, `stdlib/`, `spec/`, or `generated/`
is required for this milestone. `Arc.md`, audits, the tracker, and Project.md
remain unchanged by the Task 14 learning artifact.
