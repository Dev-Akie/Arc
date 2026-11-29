---
title: Arc Global Task 15 - Concurrency Basics
tags:
  - project-progress
  - arc
  - learning
  - task-015
status: verified
---

# Arc Global Task 15: Concurrency Basics

**Status:** `verified` as a learning record. This status describes the
document and its focused public-artifact test; it does not change the separate
roadmap audit or tracker.

## 1. Authoritative task definition and scope

The exact authoritative definition in `Arc.md` is:

> Study concurrency basics: race conditions, atomicity, mutual exclusion, deadlocks, starvation, and data races.

This record explains those six required topics, how they relate, and how to
reason about them in shared-memory and message-passing systems. The examples
use language-neutral pseudocode so that they teach the concepts without
claiming that the current Arc implementation already provides threads, locks,
atomic operations, channels, or a particular memory model.

Concurrency is about multiple activities making progress during overlapping
logical intervals. The activities may be OS processes, threads, tasks, event
handlers, interrupt handlers, or distributed participants. Parallelism is a
different property: it means that two or more activities execute physically at
the same time on separate hardware execution resources. A single-core system
can be concurrent because a scheduler can interleave activities even though it
cannot run them simultaneously.

The central reasoning problem is that a program usually has many valid
execution orders. Correctness must hold for every order allowed by the
platform's synchronization and memory rules, not only for the order observed
in one run.

## 2. A small concurrency model

### 2.1 Operations, interleavings, and schedules

An **operation** is a logical action such as reading a counter, writing a
field, acquiring a lock, sending a message, or releasing a resource. A
**schedule** is the order in which operations from different activities take
effect. An **interleaving** is one schedule formed by taking steps from the
activities in turn:

```text
activity A:  A1  A2  A3  A4
activity B:      B1      B2  B3

one possible interleaving: A1, B1, A2, A3, B2, A4, B3
another valid interleaving: B1, B2, A1, B3, A2, A3, A4
```

The scheduler is allowed to preempt at points that the programmer may not see
as a meaningful boundary. A source statement such as `counter += 1` can
contain a read, an arithmetic operation, and a write. Unless the language or
an explicit synchronization primitive gives that statement a stronger
guarantee, another activity may run between those lower-level steps.

### 2.2 Ordering and happens-before

**Program order** orders actions within one activity. A synchronization rule
can add an order between activities. For example, a mutex release followed by
another activity's successful acquire can establish a **happens-before** edge;
a message send followed by the corresponding receive can do the same. If an
action A happens-before an action B, B must observe the effects that the
memory model makes visible through that relationship.

Happens-before is not the same thing as wall-clock time. It is a correctness
relation supplied by the language/runtime memory model. Two operations can
occur close together in time but still lack a required ordering, while a
release/acquire pair can create a reliable ordering even if the activities are
scheduled on different cores.

For a memory location `x`, two accesses **conflict** when they touch the same
location and at least one is a write. A conflicting pair is safe when it is
properly ordered by happens-before or uses a synchronization operation whose
contract covers the access. If conflicting accesses are concurrent, unordered,
and not protected by a permitted synchronization mechanism, they form a data
race.

### 2.3 Safety and liveness

Concurrency specifications commonly separate two kinds of properties:

- **Safety** says that nothing bad happens. Mutual exclusion is a safety
  property: no two participants are inside the same protected critical
  section at once. Preserving an invariant, such as `balance >= 0`, is also a
  safety goal.
- **Liveness** says that something good eventually happens. A request is
  eventually served, a lock holder eventually releases the lock, or a waiting
  task eventually gets a turn are liveness goals.

A program can be safe but not live: a system that never enters a critical
section has perfect mutual exclusion but makes no progress. It can also make
progress while violating safety: two tasks may finish quickly while corrupting
shared state. A complete concurrency argument checks both.

## 3. The six required concepts

### 3.1 Race conditions

A **race condition** is a correctness-relevant situation in which the result
depends on the relative timing or ordering of concurrent activities. The word
"race" describes a dependency on which participant gets there first, not a
specific implementation mechanism. A race can concern memory, a file, a
device, a database row, a message, or an external request.

For example, this check-then-act sequence is unsafe when two activities can
access the same account:

```text
if balance >= price:
    balance = balance - price
```

Both activities can observe enough balance and both can perform the purchase.
The individual reads and writes might be atomic machine operations, but the
multi-step condition and update are not one atomic transaction. The race is a
logical race over the invariant "the same funds cannot be spent twice." A
race condition may be avoided with a mutex, an atomic compare-and-swap loop, a
database transaction, ownership transfer, or another mechanism that makes the
whole invariant-preserving operation indivisible.

Not every difference in timing is a bug. A program can intentionally choose
the first completed request, use a documented last-writer-wins policy, or
select nondeterministically when all outcomes are equivalent. A race condition
is a problem when an allowed timing changes a required result or violates a
specified safety/liveness property.

### 3.2 Atomicity

**Atomicity** means that an operation appears indivisible with respect to the
observation guaranteed by its contract: an observer sees the operation before
it happens or after it happens, not an intermediate partial state. Atomicity
is always relative to a scope. A single atomic word update is not necessarily
an atomic update of a larger object, and an operation atomic to one API may be
made of several lower-level instructions.

Atomicity is often described as all-or-nothing, but two distinctions matter:

1. **Atomic read/write versus atomic read-modify-write.** An atomic load or
   store does not by itself make `load; compute; store` atomic. An atomic
   increment or compare-and-swap combines the required read-modify-write
   transition under a defined contract.
2. **Atomicity versus ordering/visibility.** An atomic operation may prevent a
   torn value while still needing a memory-ordering rule to publish related
   writes. Atomicity alone does not guarantee that a group of fields changes
   together, that an invariant holds across multiple objects, or that a task
   will eventually obtain a turn.

### 3.3 Mutual exclusion

**Mutual exclusion** is the property that at most one participant at a time
executes a protected critical section for a particular resource or invariant.
A **mutex** is a common mechanism: an activity acquires it before entering
the critical section and releases it afterward.

```text
lock.acquire()
try:
    # critical section: read and update shared state
    counter = counter + 1
finally:
    lock.release()
```

The useful unit is the invariant, not merely one line of code. All accesses
that can break the same invariant must follow the same protection rule, or
the lock creates only an illusion of safety. A mutex can make several ordinary
operations behave as one protected operation, but it also introduces waiting,
ownership, cancellation, and lock-ordering responsibilities.

Mutual exclusion is not the same as fairness. A lock may exclude concurrent
entrants and still repeatedly favor one participant. Mutual exclusion is also
not deadlock freedom: two correctly exclusive locks can be acquired in an
inconsistent order and form a cycle.

### 3.4 Deadlocks

A **deadlock** is a state in which a set of activities cannot make progress
because each waits, directly or indirectly, for an event or resource that
another member of the set cannot provide while it is waiting. The classic
resource form has four Coffman conditions:

1. **Mutual exclusion:** at least one resource cannot be shared concurrently.
2. **Hold and wait:** a participant holds one resource while waiting for
   another.
3. **No preemption:** the resource cannot be forcibly taken under the chosen
   policy.
4. **Circular wait:** the wait dependencies form a cycle.

Breaking any one of these conditions can prevent that class of deadlock.
Common engineering techniques include one global lock order, acquiring all
needed locks in a consistent order, using a try-lock with a rollback policy,
avoiding blocking while holding a lock, timeouts with explicit recovery, or
transferring ownership through a queue. A timeout is not automatically a fix:
it must restore invariants and release resources correctly.

Deadlock is a liveness failure. A deadlocked system may still have CPU
activity elsewhere, but the participants in the cycle cannot complete their
waiting operations without outside intervention or cancellation.

### 3.5 Starvation

**Starvation** is indefinite postponement of one participant's progress even
though other participants continue to make progress. It is a fairness and
liveness failure. Causes include an unfair scheduler, a lock that favors a
fast re-acquirer, priority inversion, a queue that continually admits newer
work ahead of an older request, or an algorithm that never gives a slow
participant a turn.

Starvation does not require a cycle. A single worker can be perpetually
skipped while the resource is repeatedly granted to other workers. Useful
mitigations include FIFO or ticket locks, fair queue discipline, bounded
waiting requirements, priority aging, limiting repeated reacquisition, and
monitoring wait time. Fairness can have throughput costs, so the policy must
match the required liveness guarantee.

### 3.6 Data races

A **data race** is a specific memory-level race: two concurrent conflicting
accesses to the same memory location, with at least one write, are not ordered
by happens-before and are not made safe by the language's permitted atomic or
synchronization rules.

The definition has all four parts:

```text
same memory location
        + at least one write
        + concurrent or unordered
        + no valid synchronization relationship
        = data race
```

The consequences are language-specific. A language may define a data race as
undefined behavior, reject it statically, report it dynamically, or provide a
weaker result under its memory model. It is not enough to say that a value is
"usually one machine word"; the program must use the language's documented
atomic/synchronization contract.

A data race is a subtype of race condition, but not every race condition is a
data race. Two processes can race to create the same file, two requests can
race to win a business rule, or two tasks can race on a queue API without
performing unsynchronized ordinary memory accesses. Conversely, a program can
avoid a low-level data race with atomics and still have a higher-level logical
race, such as two threads both passing a separate check-then-act protocol.

## 4. Comparisons and relationships

### Relationships among the concepts

The relationships among the concepts determine which guarantee a fix actually
provides: a data-race fix may still leave a logical race, a mutex may still
permit deadlock, and a deadlock-free protocol may still starve an eligible
participant.

### 4.1 Summary table

| Concept | Precise question | Main property | Typical failure or remedy |
|---|---|---|---|
| Race condition | Can timing/order change a required result? | Correctness depends on schedule | Serialize the invariant, use a transaction, or define an intentional policy |
| Atomicity | Can an operation be observed halfway through? | Indivisible transition at a stated scope | Use an atomic read-modify-write or protect the larger operation |
| Mutual exclusion | Can two participants enter this critical section together? | At most one protected owner | Use a mutex/monitor, but define ownership and release paths |
| Deadlock | Are participants waiting in a cycle with no escape? | Liveness failure of a dependency set | Lock ordering, avoidance, detection/recovery, or ownership transfer |
| Starvation | Can one participant wait forever while others progress? | Fairness/liveness failure | Fair scheduling, bounded waiting, aging, or queue discipline |
| Data race | Are conflicting memory accesses unordered and unsynchronized? | Memory-model violation or race error | Happens-before, atomic access, mutex, ownership, or message passing |

### 4.2 Race condition versus data race

**Race condition versus data race** is a scope distinction. A race condition is
the broad logical category: timing changes a result that matters. A data race
is the narrower memory-model category defined by conflicting unsynchronized
accesses. The implication goes one way for ordinary shared-memory examples:

```text
data race  ->  often a race condition and a memory-model defect
race condition  -/->  necessarily a data race
```

The second implication fails for external resources, message protocols, file
creation, check-then-act workflows, and correctly synchronized accesses whose
combined business rule is still wrong. Fixing a data race is necessary when it
exists, but it may not be sufficient to make the algorithm correct.

### 4.3 Atomicity and mutual exclusion

**Atomicity and mutual exclusion** solve related but different problems.
Atomicity makes one defined operation indivisible; mutual exclusion prevents
simultaneous entry to a region. A mutex can provide effective atomicity for a
multi-step critical section, while an atomic fetch-add can update one counter
without excluding unrelated work. Neither automatically supplies all the
other guarantees:

```text
atomic fetch_add(counter, 1)
    protects one counter transition

lock(mutex)
    read counter and limit
    update counter and audit record
unlock(mutex)
    protects a multi-object invariant if every participant uses this mutex
```

An atomic counter cannot by itself keep `counter <= limit` when the check and
the increment are separate operations. A mutex around the check and update,
or a compare-and-swap loop that retries the whole state transition, can.

### 4.4 Mutual exclusion is not deadlock freedom

**Mutual exclusion is not deadlock freedom.** A system may correctly ensure
that only one participant owns each lock and still deadlock if participants
hold one lock while waiting for another in opposite order. Conversely, a
system can avoid locks and still deadlock through full message queues,
blocking receives, or circular resource dependencies.

Deadlock freedom is a global property of the wait graph and acquisition
protocol. Local proof that each lock is exclusive is only a safety proof for
that lock; it says nothing about whether the dependency graph contains a
cycle.

### 4.5 Deadlock and starvation

**Deadlock and starvation** are both liveness failures, but their shapes differ:

- Deadlock usually has a closed dependency cycle. The affected participants
  wait for one another, so the cycle cannot resolve by ordinary progress.
- Starvation has an indefinitely delayed participant. Other participants can
  continue, and there need not be any cycle; unfair scheduling or repeated
  preference is enough.

A deadlocked participant is also starved while the deadlock lasts, but a
starved participant need not be deadlocked. This distinction determines the
diagnostic: inspect wait-for cycles for deadlock, and inspect fairness/wait
times for starvation.

### 4.6 Safety, liveness, and progress guarantees

**Safety and liveness** are complementary. Mutual exclusion and race freedom
are primarily safety claims. Deadlock freedom, starvation freedom, bounded
waiting, and eventual message delivery are liveness claims. Progress terms
are related but not identical:

| Guarantee | Informal meaning |
|---|---|
| Blocking | A participant may wait while another holds a resource |
| Deadlock-free | Some participant in every relevant contention set can continue; no permanent cycle under the assumptions |
| Starvation-free | Every continuously eligible participant eventually progresses |
| Lock-free | The system as a whole completes some operation in a finite number of steps; an individual may still starve |
| Wait-free | Every operation completes in a bounded number of its own steps |

The strongest terms need explicit assumptions about crashes, scheduling, and
memory progress. Do not infer starvation freedom from lock-freedom, or
deadlock freedom from the use of a mutex.

### 4.7 Locks and message passing

**Locks and message passing** are two ways to coordinate ownership.
Shared-memory locking keeps state in one place and serializes critical
sections. Message passing can give one worker exclusive ownership of state and
make other activities communicate through messages. Message passing can remove
many shared-memory data races, but it does not make all protocols correct:
bounded queues can fill, sends and receives can wait, and two channels can
still form a circular wait.

The right choice depends on the invariant and workload. A short critical
section around one shared map may be simpler with a mutex. A state machine with
one logical owner and many clients may be easier to reason about as an actor or
worker receiving messages. In either model, document ordering, cancellation,
backpressure, and fairness.

### 4.8 Atomicity, visibility, and memory ordering

**Memory ordering** determines how synchronization establishes visibility and
ordering in addition to indivisibility. A relaxed atomic operation may make a
counter update safe while not publishing an accompanying data structure. A
release operation by one participant paired with an acquire operation by
another can publish prior writes according to the memory model. A mutex
acquire/release usually supplies both exclusion and a defined visibility edge.

The exact names differ by language, but the reasoning questions are stable:

1. Is this access atomic at the required width and type?
2. Which operation publishes the written state?
3. Which operation observes it, and what happens-before edge connects them?
4. Does the ordering cover every field in the invariant, or only one flag?

Atomicity without the required ordering can prevent torn values but still
permit stale or incorrectly ordered observations. Ordering without a complete
atomic transition can make writes visible while leaving a lost-update race.

## 5. Practical worked examples

### Worked example: lost update

Let `counter = 0`. Two activities each execute `counter = counter + 1`.
Treat the statement as read, compute, write:

```text
time     activity A              activity B        counter
----     ----------------------  ----------------  -------
  1      read counter -> 0                          0
  2                              read counter -> 0   0
  3      compute 0 + 1                               0
  4                              compute 0 + 1        0
  5      write 1                                     1
  6                              write 1              1
```

The intended mathematical result is `0 + 1 + 1 = 2`, but the observed final
value is `1` because the two writes both encode the same stale read. This is a
race condition. If the ordinary reads/writes are unsynchronized conflicting
memory accesses, it is also a data race. The fact that each individual read
or write is machine-atomic does not make the compound increment atomic.

### Worked example: lock-protected counter

Use one mutex consistently for the counter:

```text
function increment():
    lock(counter_lock)
    try:
        counter = counter + 1
    finally:
        unlock(counter_lock)
```

The possible schedules can still interleave around lock acquisition, but only
one activity can execute the read/compute/write sequence inside the critical
section:

```text
activity A: acquire, read 0, write 1, release
activity B:                 acquire, read 1, write 2, release
final counter: 2
```

The proof obligation is broader than the function shown: every reader and
writer of `counter` must use `counter_lock` or another compatible protocol.
The `finally`/cleanup path matters because an exception, cancellation, or
early return that skips release can turn a safety fix into a liveness failure.

### Worked example: an atomic operation without a complete invariant

Suppose two shoppers share `stock = 1`. Each performs:

```text
if atomic_load(stock) > 0:
    atomic_store(stock, atomic_load(stock) - 1)
    ship_one_item()
```

The individual accesses may be atomic, but both shoppers can read `1` before
either store. Both can then store `0` and ship, so two items are promised from
one unit. The program has avoided a simple torn read but not the logical race.

A compare-and-swap loop makes the entire transition conditional:

```text
repeat:
    old = atomic_load(stock)
    if old == 0:
        report_out_of_stock()
        return
until compare_and_swap(stock, old, old - 1)
ship_one_item()
```

If the compare-and-swap fails, another shopper changed the value and this
shopper retries from a fresh observation. A mutex around the check and update
would be another valid solution. The example shows why atomicity must be
evaluated at the invariant's full transition, not inferred from the word
"atomic" on each primitive.

### Worked example: deadlock

Two activities transfer between two protected accounts. The first acquires
`account_A` and then `account_B`; the second acquires them in the opposite
order:

```text
activity A                         activity B
lock(account_A)                    lock(account_B)
wait for account_B  <----------+   wait for account_A
                               |       ^
                               +-------+
```

The wait-for graph is:

```text
A --waits for--> B's account_B owner
^                                 |
|                                 v
B's account_A owner <--waits for-- B

cycle: A -> B -> A
```

The four Coffman conditions are present: each account lock is exclusive,
each activity holds one lock while waiting, locks are not preempted, and the
waits form a circle. Establish a total order such as `account_A < account_B`
and acquire the lower-ordered account first for every transfer:

```text
function transfer(source, destination, amount):
    first, second = sort_by_stable_account_id(source, destination)
    lock(first)
    lock(second)
    try:
        source.balance -= amount
        destination.balance += amount
    finally:
        unlock(second)
        unlock(first)
```

The ordering removes circular wait for this two-lock protocol. It does not
prove that all other locks, callbacks, queues, or external services are
deadlock-free; the complete wait graph still matters.

### Worked example: starvation

Assume a mutex wakes whichever waiter reaches the lock first, with no fairness
guarantee. A fast activity repeatedly releases and immediately reacquires the
lock. A slow activity waits throughout:

```text
time       fast activity        slow activity        lock owner
----       -------------        -------------        ----------
  1        acquire                                  fast
  2        release                                  none
  3        reacquire                                 fast
  4                             still waiting        fast
  5        release                                  none
  6        reacquire                                 fast
  7                             still waiting        fast
  ...      fast keeps progressing  slow never enters
```

There is no circular wait: the fast activity is making progress. The slow
activity is nevertheless starved. A FIFO/ticket lock, a bounded-waiting
condition, scheduler aging, or a queue that serves the oldest eligible
request can provide a stronger fairness property. If the workload requires
throughput more than fairness, an unfair lock may be intentional, but that
trade-off must be documented rather than mistaken for starvation freedom.

### Worked example: message passing

Instead of letting several producers mutate `total`, give one worker exclusive
ownership and send immutable deltas:

```text
producer A: send(Delta(+1))  --+                         +--> owner: total += delta
producer B: send(Delta(+1))  --+--> bounded channel ----+
producer C: send(Report)     --+                         +--> reply channel
```

The owner processes one message at a time, so its local `total` has no shared
ordinary-memory writers. This removes the counter's data race and makes the
state transition easy to serialize. The protocol still needs a capacity and
shutdown policy. If the channel is full while the owner waits for a reply on a
different channel, send/receive dependencies can deadlock. If one producer is
never served, the protocol can starve it. Message passing changes the proof
obligation; it does not eliminate the need for one.

## 6. Practical design and diagnosis checklist

For a new concurrent component, make the following facts explicit before
optimizing it:

1. **Name the shared state and invariant.** State exactly what must remain
   true, such as "each job is removed at most once" or "balance never becomes
   negative."
2. **Assign ownership.** Prefer immutable data, one logical owner, or a clear
   mutex/transaction boundary. Shared mutable state should be the exception
   with a documented protocol.
3. **Mark the complete critical transition.** Include the check, update, and
   related fields that form one invariant. Do not protect only the final
   write.
4. **Choose the smallest sufficient mechanism.** Use one atomic operation for
   one independent state transition, a mutex for a short multi-step invariant,
   a transaction for a consistency boundary, or message passing for explicit
   ownership transfer.
5. **Define ordering and fairness.** Record lock order, whether blocking while
   holding a lock is permitted, queue discipline, cancellation, timeout
   recovery, and the intended progress guarantee.
6. **Keep synchronization paired.** Every acquire has a release on normal,
   exceptional, and cancellation paths. Every message protocol has a sender,
   receiver, close, and backpressure policy.
7. **Test schedules, not just inputs.** Repeat tests under varied delays and
   scheduling, use stress tests or a systematic scheduler where available,
   and use a race detector or static checker when the platform supports one.
8. **Diagnose the right failure.** A wrong final value suggests a race or
   invariant problem; a wait-for cycle suggests deadlock; one growing wait
   time with others progressing suggests starvation; stale state suggests a
   visibility/ordering problem.

## 7. Common misconceptions

### "A race condition is always a data race."

False. A data race is one particular unsynchronized memory-access pattern. A
file-creation race, request-order race, queue protocol race, or check-then-act
business rule can be a race condition without being an ordinary-memory data
race. If a data race exists, fix it first, then inspect the higher-level
algorithm for remaining timing dependencies.

### "Atomic means thread-safe."

False. Atomicity may protect one value transition while the surrounding
invariant spans several values or operations. The stock example above uses
atomic loads/stores but can still sell twice. "Thread-safe" is a claim about a
specified interface and its invariants; one atomic field does not certify the
whole object.

### "A lock prevents deadlock."

False. A lock can prevent a data race for the protected state while creating a
wait dependency. Inconsistent lock ordering, callbacks while holding a lock,
or blocking channel operations can still produce deadlock. Mutual exclusion
is not deadlock freedom.

### "Deadlock and starvation are the same."

False. Deadlock is a closed wait cycle in which the affected set cannot
resolve itself. Starvation is indefinite postponement of one participant while
other participants may continue. Starvation can occur without a cycle, and
deadlock diagnosis should inspect the wait graph rather than only aggregate
throughput.

### "Volatile makes compound operations atomic."

False in the general case. A volatile-like qualifier may affect compiler
optimization or device visibility, depending on the language, but it does not
turn `read; compute; write` into one atomic read-modify-write or establish a
complete lock protocol. Use the language's documented atomic and
synchronization primitives for concurrency.

### "More threads always improve performance."

False. More activities can add scheduling overhead, contention, cache
coherence traffic, memory pressure, synchronization waits, and serial
critical sections. Parallel work can scale only when the workload, hardware,
partitioning, and synchronization permit it. More threads can also increase
starvation and deadlock exposure.

### "A single-core machine cannot have a race."

False. Preemption and event interleaving are sufficient for a race condition.
Physical parallelism can make races easier to trigger, but it is not required.

### "Adding sleeps fixes a race."

False. A delay changes one observed schedule and can hide the bug while adding
new schedules. Correctness requires synchronization, ownership, an atomic
transition, or a deliberately specified ordering - not a lucky timing.

## 8. Knowledge-check questions and answers

### 1. What is a race condition?

**Answer:** An execution whose result depends on timing or ordering in a way
that can change a required program result or property.

### 2. What does atomicity promise?

**Answer:** Indivisible with respect to the chosen observation and contract:
the operation is seen before it happens or after it happens, not halfway
through.

### 3. What is the purpose of mutual exclusion?

**Answer:** Mutual exclusion for a critical section: at most one participant
owns the protected region for the relevant resource or invariant at a time.

### 4. What defines a deadlock?

**Answer:** A cycle of waits for resources or events that prevents the affected
participants from making progress without intervention.

### 5. What is starvation?

**Answer:** Indefinite postponement of one eligible participant while other
participants continue to make progress.

### 6. What is a data race?

**Answer:** Conflicting unsynchronized memory accesses to the same location,
with at least one write, that are not ordered by happens-before or a valid
atomic/synchronization rule.

### 7. How can a lock-protected program still deadlock?

**Answer:** Two participants can hold different locks and wait for each other
to release the lock they need. A consistent global acquisition order removes
the circular-wait pattern for that protocol.

### 8. Can a program be data-race-free but still have a race condition?

**Answer:** Yes. Atomics or locks can make memory accesses well-defined while
a multi-step check-then-act rule, message protocol, or external-resource
operation still depends on timing.

### 9. Which property distinguishes deadlock from starvation?

**Answer:** Deadlock requires a permanent dependency cycle among the affected
participants; starvation requires an individual to wait indefinitely, but
other participants may continue and no cycle is necessary.

### 10. Why is mutual exclusion a safety property rather than a complete
liveness guarantee?

**Answer:** It says that two participants are not in the protected region at
the same time, but it does not say that anyone will eventually enter or leave
the region.

## 9. Evidence coverage matrix

| Requirement | Definition/relationship evidence | Worked or visual evidence | Public verification seam and limitation |
|---|---|---|---|
| Race conditions | Timing/order dependency; logical race versus intentional nondeterminism | Lost-update interleaving and check-then-act account example | Focused test checks the exact definition and race terminology; no runtime race stress test is claimed |
| Atomicity | Indivisible observation; read/write versus read-modify-write; atomicity versus ordering | Atomic stock decrement and compare-and-swap loop | Focused test checks atomicity and example; language-neutral pseudocode is not Arc syntax |
| Mutual exclusion | Critical section, mutex ownership, invariant protection, fairness distinction | Lock-protected counter timeline | Focused test checks mutual exclusion and critical-section coverage; no Arc mutex implementation is claimed |
| Deadlocks | Wait-for graph, four Coffman conditions, avoidance versus recovery | Two-lock transfer cycle and global lock ordering | Focused test checks deadlock relationship and example; no live deadlock detector is added |
| Starvation | Indefinite postponement, fairness, bounded waiting, distinction from deadlock | Unfair lock timeline and fairness mitigations | Focused test checks starvation relationship and example; no scheduler fairness benchmark is claimed |
| Data races | Same location, conflicting access, at least one write, no happens-before/synchronization | Data-race formula and lost-update classification | Focused test checks data-race coverage; language-specific consequences remain explicitly conditional |
| Relationships | Race versus data race; atomicity/mutex; deadlock/starvation; safety/liveness; locks/message passing; memory ordering | Summary table, diagrams, and comparison sections | Focused test checks required relationship phrases; this is a conceptual record |
| Practical reasoning | Invariant-first design, ownership, ordering, cleanup, diagnosis | Design/diagnosis checklist and five worked examples | Focused test checks worked-example headings and diagrams; examples are not compiler evidence |
| Misconceptions | Six required misconception corrections plus single-core and sleep clarifications | Explanations directly below each misconception | Focused test checks the named misconceptions; coverage is textual, not a formal proof |
| Knowledge checks | Ten questions with explicit answers | Answers cover each required concept and key relationships | Focused test checks six canonical answer phrases; questions supplement, not replace, the definitions |
| Reproducibility and boundaries | Red/green commands, bounded checks, status distinction, Stage 0/reference/native/self-hosting limits | Verification record below | Focused test is the bounded artifact gate; audits, tracker, compiler source, and Arc.md remain out of scope |

## 10. Bounded reproducible evidence and boundaries

The public artifact test was written before this record existed. The
intentional red run from the repository root was:

```powershell
python -m unittest tests.test_learning_task_15 -v
```

It exited with code `1`, ran 4 tests, and produced 4 expected
`FileNotFoundError` errors for the missing
`docs/learning/task-015-concurrency-basics.md` record. That red result proves
the focused test did not silently pass by accepting a missing learning record.

After this record was added, the same focused command was rerun as the bounded
green gate. The actual result was:

```text
exit code: 0
Ran 4 tests
OK
```

The whitespace/patch-integrity check for this scoped artifact is:

```powershell
git diff --check
```

The observed result was exit code `0` with no whitespace errors. The Git
newline-normalization notices for unrelated pre-existing tracked files do not
change that result.

These checks validate the public document seam. They do not run a thread
scheduler, claim a language memory model, or turn the examples into Arc
programs. The following boundaries remain explicit:

- Python 3.13.17 remains the temporary **Stage 0** implementation language.
  This learning record does not make Python an Arc application dependency or
  a transpilation target.
- Python 3.13.17 remains the temporary Stage 0 bootstrap boundary for this
  repository; the wording does not claim that Stage 0 is the final Arc
  compiler or runtime.
- The **reference evaluator** remains a separate semantic oracle. It does not
  execute the concurrency pseudocode in this record, and this record does not
  claim evaluator support for threads, atomics, locks, or channels.
- Native x86-64 Linux/ELF compilation is not claimed. The current Windows
  host/toolchain limitation remains outside this learning task.
- The compiler source, runtime, native backend, and Arc-written self-hosting
  boundary are unchanged. This is **not compiler implementation**.
- Task 812 remains `completed_out_of_sequence`. Its CFG/MIR work does not
  satisfy, supersede, or justify skipping the global learning sequence.
- Task 16 is outside this record and is not started. This record does not
  authorize or provide evidence for any later global task.
- No source file under `compiler/`, `runtime/`, `stdlib/`, `spec/`, or
  `generated/` is required for this milestone. `Arc.md`, the audits, the
  tracker, and the repository `Project.md` remain unchanged by this artifact.

The record therefore supports a bounded learning status for global Task 15;
it does not claim compiler concurrency implementation, native execution,
reference-evaluator concurrency, or self-hosting.
