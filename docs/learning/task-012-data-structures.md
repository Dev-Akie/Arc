# Global Task 12 — Data structures

**Exact Arc.md definition:** “Study data structures: arrays, linked lists, stacks, queues, hash tables, trees, heaps, graphs, and tries.”

**Status:** `verified`

This is a learning and evidence record. It explains the representation,
invariants, core operations, complexity, trade-offs, and relationships of the
nine structures named by the authoritative definition. It does not add Arc
syntax, change compiler source, execute Arc programs, or claim native
compilation or self-hosting.

## 1. What a data structure is

A data structure is a representation of values together with the operations
and invariants that make those operations meaningful. The same abstract data
type can have several representations. A queue, for example, can be backed by
a circular array or by linked nodes; its FIFO behavior is the abstraction, not
the choice of storage.

When comparing structures, distinguish:

- **Representation:** where values, links, metadata, and unused capacity live.
- **Core operations:** the operations the representation makes cheap or
  natural, such as indexing, insertion, deletion, lookup, push, or traversal.
- **Complexity:** time and extra space as a function of the number of stored
  elements. `O(1)` means bounded by a constant for the stated operation and
  assumptions; it does not mean “instantaneous” or “always fastest.”
- **Trade-offs:** locality, memory overhead, ordering, worst-case behavior,
  update cost, implementation complexity, and whether the structure supports
  the required query.
- **Invariant:** a property that must remain true after each public operation,
  such as “the stack top is the last pushed unremoved item” or “every child in
  a min-heap is at least its parent.”

The table below is a first map. The later sections state the assumptions and
edge cases behind these typical complexities.

| Structure | Main representation | Typical strengths | Typical costs/trade-offs |
|---|---|---|---|
| Array | Contiguous indexed slots | `O(1)` indexing and excellent locality | Middle insertion/deletion is `O(n)`; resizing may copy |
| Linked list | Nodes connected by links | `O(1)` insertion/deletion at a known node | `O(n)` access/search; pointer overhead and poor locality |
| Stack | Sequence with one accessible end | `O(1)` push and pop; LIFO | Cannot efficiently remove an arbitrary interior item |
| Queue | Sequence with front and rear | `O(1)` enqueue/dequeue with suitable representation | Restricted access; naive array shifting is `O(n)` |
| Hash table | Buckets plus hash/equality policy | Expected `O(1)` lookup/insert/delete | Collisions, resizing, memory overhead, and possible `O(n)` worst case |
| Tree | Nodes in a parent/child hierarchy | Hierarchical queries; ordered trees can support search | Shape determines performance; balancing or metadata may cost space |
| Heap | Complete-tree-shaped priority structure | `O(1)` peek and `O(log n)` insert/remove-root | Not fully sorted; arbitrary lookup is generally `O(n)` |
| Graph | Vertices plus edges, often adjacency lists/matrix | Models arbitrary relationships and traversal | Storage and traversal depend on `V`, `E`, density, and edge metadata |
| Trie | Character/key sequence in prefix-sharing nodes | Prefix search and autocomplete by key length | Many nodes/child references; alphabet and key representation matter |

## 2. Arrays

### Representation and invariant

An array stores elements in indexed slots. In the classic representation, the
elements are **contiguous** in memory: for element size `s`, the address of
`a[i]` is the base address plus `i × s` (subject to the language's bounds and
layout rules). Its index invariant is that each valid index identifies exactly
one slot in the current logical length. A dynamic array adds a capacity, keeps
its logical elements in the first `length` slots, and grows by allocating a
larger contiguous region and copying elements when capacity is exhausted.

### Array diagram

```text
array diagram

index:   0       1       2       3       4
       +-------+-------+-------+-------+-------+
value: |  18   |  23   |  31   |  44   | empty |
       +-------+-------+-------+-------+-------+
       <----------- contiguous storage --------->
length = 4, capacity = 5
```

### Core operations, complexity, and trade-offs

- Read or write `a[i]`: `O(1)` time by address calculation, with `O(1)`
  extra space, if `i` is in bounds.
- Search an unsorted array: `O(n)`; search a sorted array by binary search is
  `O(log n)` but requires sortedness and random access.
- Append to a dynamic array: `O(1)` amortized, because occasional `O(n)`
  resizes are spread across many appends; one particular resize is still
  `O(n)`.
- Insert or delete at the front or middle: `O(n)` because a range of elements
  must move. At the end, an operation is normally `O(1)` amortized.
- Arrays have strong cache locality and low per-element link overhead. They
  trade that locality for expensive interior updates and may temporarily hold
  unused capacity. A fixed array trades resizing cost for a fixed bound.

### Worked example: array

Start with `[10, 20, 40]` and insert `30` at index `2`. Shift `40` one slot
right, then write `30` into the gap:

```text
before: [10, 20, 40, _]
shift:  [10, 20, 40, 40]
write:  [10, 20, 30, 40]
```

The result is correct because order is preserved, but three logical positions
must be considered: the shifted suffix and the inserted slot. Appending `50`
would not require shifting and is the operation for which a dynamic array is a
natural choice.

## 3. Linked lists

### Representation and invariant

A linked list stores separate **node** objects. A singly linked node contains a
value and a `next` link; a doubly linked node also has a `prev` link. The list
keeps a head, and often a tail and size. The invariant is that following links
from the head visits each live node in list order exactly once, and a finite
list eventually reaches `null` (or a sentinel) rather than forming an
accidental cycle. A doubly linked list must keep both directions consistent.

### Linked-list diagram

```text
linked-list diagram

head                                      tail
 |                                         |
 v                                         v
+------+-------+    +------+-------+    +------+------+
|  10  | next -+--->|  20  | next -+--->|  40  | null |
+------+-------+    +------+-------+    +------+------+
             (a doubly linked list also has links back via prev)
```

### Core operations, complexity, and trade-offs

- Read the first node or insert/delete at a known node: `O(1)` if the needed
  node and predecessor are already available. Updating links, not moving a
  suffix, is the benefit.
- Find the node at index `i`, search by value, or reach an arbitrary position:
  `O(n)` because links must be followed one at a time.
- Insert at the head: `O(1)`. Append is `O(1)` with a maintained tail and
  `O(n)` without one. Deleting the last node in a singly linked list is `O(n)`
  unless extra structure is maintained.
- A doubly linked list spends extra memory on `prev` and has more link updates,
  but deletion of a known node and backward traversal are convenient. Nodes
  are not contiguous, so cache locality and allocator behavior may be worse
  than an array's.

### Worked example: linked list

To insert `25` between `20` and `40`, save the old successor, then update two
links:

```text
before: 20 -> 40 -> null
new node: 25
steps:  25.next = 40; 20.next = 25
after:  20 -> 25 -> 40 -> null
```

If `20` is not already known, locating it costs `O(n)`; the link change itself
is `O(1)`. A common safe implementation performs the pointer updates in an
order that does not lose the old successor.

## 4. Stacks

### Representation and invariant

A stack is a restricted sequence with one active end, the **top**. Its
invariant is LIFO: **last in, first out**. A stack can use the end of a dynamic
array or the head of a linked list. The representation must reject or report
pop/peek on an empty stack rather than reading an invalid element.

### Stack diagram

```text
stack diagram

       top -> +-----+
              |  C  |  <- most recently pushed
              +-----+
              |  B  |
              +-----+
              |  A  |
              +-----+
             pop removes C first
```

### Core operations, complexity, and trade-offs

`push(x)`, `pop()`, and `peek()` are `O(1)` time with `O(1)` operation space
for either a linked representation or an array with available capacity. A
dynamic-array stack has good locality but may resize; a linked stack avoids a
large copy but allocates one node per item. The stack is intentionally poor at
arbitrary search: exposing interior operations would weaken the abstraction and
often cost `O(n)`.

### Worked example: stack

Push `A`, then `B`, then `C`. The first three pops return `C`, `B`, and `A`.
This is why a stack models nested function calls, undo records, and parsing
parentheses: the most recently opened or recorded item must be handled first.
For browser history, a pair of stacks is useful: `back` and `forward`; a
navigation pushes the current page onto one stack and a back action moves it to
the other.

## 5. Queues

### Representation and invariant

A queue is a restricted sequence with insertion at the rear and removal at the
front. Its invariant is FIFO: **first in, first out**. A linked queue keeps
`front` and `rear` pointers. A bounded or dynamic array queue uses a circular
buffer so that the next front and rear wrap around instead of shifting every
remaining element.

### Queue diagram

```text
queue diagram

dequeue                                      enqueue
   |                                             |
   v                                             v
front -> +-----+    +-----+    +-----+ <- rear
         |  A  | -> |  B  | -> |  C  |
         +-----+    +-----+    +-----+
         A leaves first; new items join after C
```

### Core operations, complexity, and trade-offs

With front/rear pointers or a circular buffer, enqueue, dequeue, and peek are
`O(1)`. A naive array queue that removes index `0` by shifting all elements is
`O(n)` per dequeue; the circular representation avoids that trade-off. A
linked queue has flexible growth but node allocation and pointer chasing; a
circular array has locality and predictable capacity but must distinguish full
and empty states (for example, with a count or reserved slot).

### Worked example: queue

In a **printer queue**, documents `report`, `invoice`, and `photo` arrive in
that order. The printer dequeues `report` first, then `invoice`, then `photo`.
If `urgent` is inserted at the front, the result is no longer an ordinary FIFO
queue; it is a priority/deque policy and must be named as such.

## 6. Hash tables

### Representation and invariant

A hash table maps a key to a bucket index using a hash function and resolves
collisions using a policy such as separate chaining or open addressing. The
lookup invariant is that a key is found only when both its hash-selected search
path and its equality comparison match; equal keys must behave consistently.
The table tracks a load factor, commonly `number of entries / number of
usable buckets`, and may resize before performance degrades.

### Hash-table diagram

```text
hash-table diagram

hash("Ada") % 5 = 2                 bucket 2
                                  +----------------+
bucket 0: empty                  | (Ada, 42)      |
bucket 1: (key, value)           +--------+-------+
bucket 2: (Ada, 42)                       |
bucket 3: empty                          v  collision chain
bucket 4: (other, value)             (another key, value)
```

The diagram uses chaining. With open addressing, colliding entries occupy
other table slots along a probe sequence, and deletion needs a tombstone or a
careful reinsertion strategy so that later searches do not stop too early.

### Core operations, complexity, and trade-offs

Insert, lookup, and delete are expected `O(1)` when the hash function spreads
keys well and the load factor is controlled. The worst case is `O(n)` when many
keys collide or an adversary defeats the hash policy. Resizing is `O(n)` for a
single operation because entries are rehashed, but the cost can be amortized
over future updates. Hash tables do not inherently preserve sorted order;
ordered iteration requires an additional policy or structure. They trade
memory, hashing/equality work, and unpredictable collision behavior for fast
key-based access.

### Worked example: hash table

To count words, start with an empty map. For each word, compute its hash, find
the bucket, and either create `(word, 1)` or increment the existing value. For
`red blue red`, the resulting entries are `{red: 2, blue: 1}`. The second
`red` must compare equal to the first `red`; a matching hash alone is not
enough because different keys can collide.

## 7. Trees

### Representation and invariant

A tree is a connected, acyclic hierarchy of nodes with one **root** (for a
non-empty rooted tree), parent/child relationships, and no node reachable by
two distinct downward paths. A binary tree has at most two children per node.
An ordered binary-search tree adds the invariant that keys in the left subtree
are less than the node's key and keys in the right subtree are greater (or
follow a documented duplicate policy). A general tree may represent folders,
an HTML document, or an expression syntax tree.

### Tree diagram

```text
tree diagram

                 root: 8
                /       \
              3          12
             / \        /  \
            1   5      10  15
```

### Core operations, complexity, and trade-offs

Tree traversal is `O(n)` for visiting all nodes. In a binary-search tree,
search/insert/delete take `O(h)`, where `h` is height: `O(log n)` for a
balanced tree but `O(n)` for a degenerate chain. Balancing metadata and
rotations improve worst-case search at the cost of implementation complexity
and extra updates. Trees make hierarchy and recursive decomposition natural,
but a tree cannot represent an arbitrary sharing or cycle without changing the
model into a graph.

### Worked example: tree and heap

For the search tree above, searching for `10` compares with `8`, goes right to
`12`, then goes left to `10`. The path has length three nodes. If values were
inserted in already sorted order into an unbalanced binary-search tree, the
shape could become `1 -> 2 -> 3 -> ...`, making search `O(n)`.

## 8. Heaps

### Representation and invariant

A binary heap is usually stored in a **contiguous** array using a complete
binary-tree shape. With zero-based indexing, the children of index `i` are
`2i + 1` and `2i + 2`, and the parent (when `i > 0`) is `(i - 1) // 2`.
The heap invariant, or **heap property**, is that every parent has priority at
least as high as its children in a max-heap (or no greater in a min-heap). The
root is therefore the highest-priority element according to the chosen
ordering, but the rest of the array is not sorted.

### Heap diagram

```text
heap diagram

min-heap array: [2, 5, 7, 9, 8]

                 2
               /   \
              5     7
             / \
            9   8
parent <= each child: heap property
```

### Core operations, complexity, and trade-offs

Peek at the root is `O(1)`. Insert appends a new leaf and bubbles it upward,
so it is `O(log n)`. Remove the root replaces it with the last element and
bubbles it downward, also `O(log n)`. Building a heap from an existing array
can be `O(n)` with bottom-up heapify. Searching for an arbitrary value is
generally `O(n)` because the heap property does not order unrelated branches.
An array heap has low link overhead and good locality; a specialized heap may
support other priorities or decrease-key operations but adds metadata and
complexity.

### Worked example: tree and heap

Insert `1` into the min-heap `[2, 5, 7, 9, 8]`: append it as the next leaf,
compare it with parent `7`, swap, then compare it with parent `2` and swap
again. The result is `[1, 5, 2, 9, 8, 7]`. The root is now the smallest item,
but `5` and `2` are not required to be in complete sorted order. This makes a
heap suitable for a priority queue, not for arbitrary sorted iteration.

## 9. Graphs

### Representation and invariant

A graph is a set of **vertex** objects and **edge** relationships. It may be
directed or undirected, weighted or unweighted, and may contain cycles. An
undirected edge `{u, v}` is symmetric; a directed edge `(u, v)` has a source
and destination. Common representations are an adjacency list, an adjacency
matrix, or an edge list. The representation must preserve the graph's declared
direction, multiplicity, and weight rules.

### Graph diagram

```text
graph diagram

      (A) ----2----> (B)
       |             |
       5             1
       v             v
      (C) <----3---- (D)

vertices = {A, B, C, D}; directed weighted edges are labeled
```

An adjacency-list fragment for the diagram is `A: [(B,2), (C,5)]`,
`B: [(D,1)]`, `C: []`, and `D: [(C,3)]`. An adjacency matrix stores a value in
row `u`, column `v`; it can answer “is there an edge?” quickly but spends space
on absent edges.

### Core operations, complexity, and trade-offs

For `V` vertices and `E` edges, an adjacency list uses `O(V + E)` space and
enumerates a vertex's neighbors in time proportional to its degree. An
adjacency matrix uses `O(V²)` space and tests a specified pair in `O(1)` time,
which can be attractive for dense graphs. An edge list is compact and simple
for iterating all edges, but finding neighbors may require scanning all `E`
edges. Breadth-first search (BFS) and depth-first search (DFS) traverse an
adjacency-list graph in `O(V + E)` time, assuming each vertex and edge is
processed a bounded number of times; their queues/stacks and visited sets need
additional space.

### Worked example: graph

To find the fewest number of unweighted hops from `A` to `D`, BFS marks `A`,
then visits its neighbors `B` and `C`, then visits neighbors of those vertices.
When `D` is first discovered through `B`, its path is `A -> B -> D` with two
edges. A DFS may discover a different valid path first and is not, by itself, a
shortest-path algorithm. For weighted non-negative edges, the priority queue in
Dijkstra's algorithm is a different structure from the graph's adjacency
representation.

## 10. Tries

### Representation and invariant

A trie stores keys as paths of characters or tokens. Each node represents a
prefix, has child references keyed by the next symbol, and usually has an
`is_terminal` marker (and possibly a value) to distinguish a complete key from
an internal prefix. The invariant is that the path from the root spells the
prefix represented by a node; terminal markers identify keys, not merely every
node on a path.

### Trie diagram

```text
trie diagram

root
  |
  c
  |
  a
 / \
t   r
|   |
terminal terminal
 (cat) (car)

shared prefix = "ca"; terminal markers say where complete words end
```

### Core operations, complexity, and trade-offs

Insert, exact lookup, and delete are `O(L)` in the key length `L`, ignoring
the cost of child lookup. With an array of children, each step can be `O(1)`
for a fixed alphabet but consumes more memory; with a map of children, a step
has map costs and stores only present branches. Prefix lookup is `O(P)` to
reach a prefix of length `P`, followed by the cost of enumerating its subtree.
Tries make prefix queries and autocomplete natural, but can use many nodes and
child references when keys share few prefixes. Compression (a radix or
 Patricia trie) reduces chains at the cost of more complex edge labels.

### Worked example: trie

Insert `car`, `cat`, and `dog`. The keys `car` and `cat` share the nodes for
`c` and `a`, then branch at `r` and `t`; `dog` has a separate `d` branch. For
**autocomplete**, looking up prefix `ca` reaches the shared node and enumerates
the terminal descendants `car` and `cat`. The node for `ca` is not itself a
word unless a terminal marker was set there.

## 11. Relationships among the nine structures

The structures are not isolated categories; one often implements another:

```text
array --------------------> dynamic array, circular queue, array stack, heap
linked list ---------------> linked stack, linked queue, adjacency list
hash table -----------------> map/set index for vertices, trie children
tree ----------------------> heap shape, search tree, filesystem hierarchy
graph ----------------------> generalizes tree when cycles/multiple paths exist
trie -----------------------> tree specialized for ordered key prefixes
stack/queue ----------------> DFS/BFS worklists and parser/executor state
```

- A stack and queue are abstract access policies. Arrays and linked lists are
  possible concrete representations. LIFO and FIFO, not the backing storage,
  define their behavior.
- A heap is a specialized complete tree with a weaker ordering invariant than a
  binary-search tree. A heap gives fast access to one extreme priority; a
  search tree supports ordered navigation when its shape is controlled.
- A tree is a graph with connected, acyclic, hierarchical constraints. A graph
  can contain cycles and multiple paths, so a graph traversal usually needs a
  visited set; a tree traversal can exploit its parent/child structure.
- A trie is a tree whose paths encode keys. It trades general key hashing for
  prefix structure, so it can answer autocomplete questions that a plain hash
  table does not answer directly.
- Arrays and linked lists provide different locality/update trade-offs. A hash
  table may use arrays of buckets and linked chains; an adjacency list may use
  arrays, linked lists, or maps internally. Names describe an interface or
  logical organization, not necessarily one physical allocation strategy.

Choosing a structure starts with the required operations and invariants. Use an
array when indexed access and locality matter, a linked list when known-node
splicing matters, a stack for nested/reversed work, a queue for arrival order,
a hash table for equality-key lookup, a tree for hierarchy or ordered search, a
heap for repeated highest/lowest-priority removal, a graph for arbitrary
relationships, and a trie for prefix-oriented keys. Real systems combine them.

## 12. Common misconceptions

1. **“An array and a linked list are interchangeable.”** Both can represent a
   sequence, but arrays offer direct indexing and locality while linked lists
   offer link-based splicing at a known node. Their costs and memory behavior
   differ.
2. **“A hash table is always O(1).”** Expected average operations can be
   `O(1)` under assumptions about hashing and load, but collisions, resizing,
   poor policies, or adversarial keys can produce `O(n)` behavior.
3. **“A heap is fully sorted.”** Only the root-versus-descendant heap property
   is guaranteed. Heap order does not sort the complete array.
4. **“A tree is automatically balanced.”** A tree may be a long chain. A
   balanced search tree needs a balancing invariant or a construction that
   maintains bounded height.
5. **“BFS and DFS visit the same way.”** Both can reach every reachable vertex,
   but BFS expands by distance layers while DFS follows a path deeply first;
   BFS gives shortest unweighted paths under its usual conditions.
6. **“A trie stores complete words only.”** Nodes store prefixes; terminal
   markers identify complete keys, so one word can be a prefix of another.
7. **“O(1) means no memory or no constant factors.”** It describes asymptotic
   dependence for a specified operation, not allocation, cache, hashing, or
   synchronization costs.
8. **“Removing from the front of any array queue is O(1).”** A naive shifting
   implementation is `O(n)`; a circular buffer or front index can make it
   `O(1)`.

## 13. Knowledge-check questions and answers

1. What physical property commonly gives an array constant-time indexing?

   **Answer:** contiguous storage.

2. What access rule does a stack enforce?

   **Answer:** last in, first out.

3. What access rule does a queue enforce?

   **Answer:** first in, first out.

4. What two checks are needed after a hash points to a candidate entry?

   **Answer:** hash and equality.

5. In a rooted tree, what is the node with no parent called?

   **Answer:** the root.

6. What does a heap expose efficiently at its root?

   **Answer:** the highest-priority element.

7. Which graph representation is usually space-efficient for a sparse graph?

   **Answer:** adjacency list.

8. What do the first shared nodes in a trie represent?

   **Answer:** a shared prefix.

9. Why can a binary-search tree operation be `O(n)` rather than `O(log n)`?

   **Answer:** its height can become linear when the tree is unbalanced.

10. What is the typical time to insert into a binary heap?

    **Answer:** `O(log n)`, because the new item may move along the height.

11. Why does BFS need a visited set on a general graph?

    **Answer:** cycles and multiple paths can otherwise cause repeated visits or
    nontermination.

12. Is the trie node for a prefix necessarily a complete key?

    **Answer:** no; a terminal marker is needed to designate a complete key.

## 14. Evidence coverage matrix

| Requirement | Covered by this record | Bounded evidence |
|---|---|---|
| Arrays | Contiguous representation, indexing, resizing, insertion, locality, worked insertion | Focused public-artifact test checks definition, operations, trade-offs, example, and diagram |
| Linked lists | Node/link representation, singly/doubly variants, splicing and traversal costs | Focused test checks node vocabulary, example, and diagram |
| Stacks | Top-end representation, LIFO invariant, push/pop/peek, browser-history use | Focused test checks LIFO answer, example, and diagram |
| Queues | Front/rear and circular representation, FIFO invariant, printer queue | Focused test checks FIFO answer, printer queue, and diagram |
| Hash tables | Hash/bucket representation, collisions, equality, load factor, expected/worst case | Focused test checks collision vocabulary, example, and diagram |
| Trees | Rooted hierarchy, search-tree height, traversal, balancing trade-off | Focused test checks root, example, and diagram |
| Heaps | Complete-tree array representation, heap property, root priority, heapify | Focused test checks heap property, answer, example, and diagram |
| Graphs | Vertices, edges, lists/matrices, BFS/DFS, `V`/`E` trade-offs | Focused test checks vertex/edge terms, adjacency-list answer, example, and diagram |
| Tries | Prefix-path representation, terminal markers, child policies, autocomplete | Focused test checks prefix answer, autocomplete, example, and diagram |
| Relationships | Abstract policies, concrete representations, tree/graph/trie/heap relationships | Focused test checks relationship section and matrix |
| Misconceptions/checks | Eight common misconceptions and twelve answered knowledge checks | Focused test checks representative exact phrases and answers |
| Boundaries | Learning-only status, temporary Stage 0, reference evaluator, native/self-hosting limits, task sequencing | Focused test checks boundary phrases; roadmap/generator commands are bounded follow-up evidence |

## 15. Bounded reproducible evidence and verification

The evidence is intentionally bounded to this public learning artifact, its
existing test, the roadmap audit, the generated individual audit, and formatting
checks. It is not a benchmark of every implementation or a compiler claim:

```text
python -m unittest tests.test_learning_task_12 -v
python -m unittest tests.test_roadmap_audit -v
python scripts/generate_task_audit.py
python -m unittest discover -s tests -v
git diff --check
```

The focused test is the authoritative artifact check for this record. The
roadmap audit and generator provide bounded sequencing evidence: the generated
audit has exactly 770 records, Task 12 is `verified`, and Tasks 13-16 remain
`not_started` until independently completed. The full-suite command is a
reproducibility check, not a claim that unrelated future tasks are complete.

**Status:** `verified` after the focused Task 12 test passes. The record is
learning evidence only: Python is a temporary Stage 0 bootstrap, the reference
evaluator is a separate semantic oracle, and this document is **not compiler implementation**.
It does not generate native code, establish a native target, or demonstrate an
Arc-written compiler or self-hosting. Task 812 remains `completed_out_of_sequence`;
that existing CFG/IR milestone does not replace the global Task 12 sequence or
authorize claiming native/self-hosted data structures. Tasks 13-16 remain
`not_started`.

## Verification conclusion

The nine named structures have been covered with representation, operations,
complexity/trade-offs, invariants, relationships, practical worked examples,
diagrams, common mistakes, answered knowledge checks, and an evidence matrix.
The scope is the authoritative Task 12 learning requirement and preserves the
project's explicit Stage 0/evaluator/native/self-hosting boundaries.
