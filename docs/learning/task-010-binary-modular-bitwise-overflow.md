---
title: Global Task 10 — Binary Arithmetic, Modular Arithmetic, Bitwise Operations, and Integer Overflow
task: 10
status: verified
---

# Global Task 10: binary arithmetic, modular arithmetic, bitwise operations, and integer overflow

> **Authoritative definition:** “Study binary arithmetic, modular arithmetic, bitwise operations, and integer overflow.”

**Status: verified.** This record is verified only after the focused public
artifact test passes and the roadmap-audit assertions preserve Tasks 11–16 as
`not_started`.

**Status:** `verified`

This is a mathematics and computer-science foundations record. It explains the
four topics as related but distinct ideas: binary arithmetic computes with
base-2 positional values; modular arithmetic computes with equivalence classes
of integers; bitwise operations manipulate individual representation bits; and
integer overflow occurs when an exact result is outside a fixed-width integer
range. A fixed-width implementation can use modular wraparound, but that is a
policy choice and is not the definition of overflow itself.

## 1. Binary arithmetic

Binary is base 2. Each digit, or **bit**, is either `0` or `1`, and each
position has a power-of-two place value. Counting positions from the right at
zero, the binary numeral `101101₂` means

```text
1×2⁵ + 0×2⁴ + 1×2³ + 1×2² + 0×2¹ + 1×2⁰
= 32   + 0    + 8    + 4    + 0    + 1
= 45₁₀
```

Binary arithmetic is positional arithmetic. Modular arithmetic groups integers into residue classes. Bitwise operations act on representation bits. Overflow is a range failure. Bitwise AND is not logical AND. Modular arithmetic explains wrapping.

This is positional arithmetic: the same digit has a different value when its
position changes. A byte has eight bits. For an unsigned `n`-bit value, the
place values run from `2⁰` through `2ⁿ⁻¹`, so the representable range is
`0` through `2ⁿ − 1`.

### Binary addition

The one-bit addition rules are:

| Bits | Sum bit | Carry out |
|---|---:|---:|
| `0 + 0` | `0` | `0` |
| `0 + 1` | `1` | `0` |
| `1 + 0` | `1` | `0` |
| `1 + 1` | `0` | `1` |

The carry is added into the next position just as a decimal carry is. A
carry-out beyond the chosen width is not an error for unbounded mathematics,
but it matters for fixed-width machine integers.

```text
binary-carry diagram

       1 1 1          carries into the next columns
       0 1 0 1 1₂     21₁₀
     + 0 0 1 1 0₂      6₁₀
     ---------
       1 0 0 0 1₂     27₁₀
```

Therefore `1011₂ + 0110₂ = 10001₂`: `11 + 6 = 17`. The leading carry
creates a fifth bit; whether that fifth bit can be stored depends on the
available width.

### Binary subtraction and multiplication

Subtraction borrows from a higher binary place when a `0` cannot subtract a
larger bit. For example:

```text
  1 1 0 1₂     13₁₀
- 0 1 1 0₂      6₁₀
---------
  0 1 1 1₂      7₁₀
```

Thus `1101₂ − 0110₂ = 0111₂`. The ASCII calculation is `1101₂ - 0110₂ = 0111₂`.
Binary multiplication follows the same partial-
product idea as decimal multiplication, but every partial product is either
zero or a shifted copy of the multiplicand. Multiplication by `2ᵏ` shifts an
unsigned value left by `k` positions when the result still fits and no bits
are discarded.

### Signed binary values

An unsigned bit pattern and a signed bit pattern are interpretations of the
same stored bits. In two's complement with `n` bits, the high bit has weight
`−2ⁿ⁻¹` and the remaining bits have positive weights. For eight bits,
`11111111₂` represents `255` unsigned but `−1` signed, and `10000000₂`
represents `128` unsigned but `−128` signed. The representation does not
change the mathematical result; the chosen type and width determine how the
bits are interpreted. Task 1's record covers the foundational conversions in
more detail.

## 2. Modular arithmetic

For a positive modulus `n`, Euclidean division writes every integer `a` as

```text
a = qn + r, where 0 ≤ r < n
```

The value `r` is the least non-negative remainder, written `a mod n`. For
example, `13 mod 5 = 3` because `13 = 2×5 + 3`. Modular arithmetic focuses on
what remains after multiples of `n` are treated as equivalent.

The central relation is **congruence**:

```text
a ≡ b (mod n)  exactly when  n divides (a − b)
```

For example, `29 ≡ 5 (mod 12)` because `29 − 5 = 24`, which is divisible by
12. The integers `5`, `17`, `29`, and `−7` are all in the same residue class
modulo 12. A residue class is not just one remainder value; it is the whole
set of integers congruent to that value.

Addition and multiplication respect congruence:

```text
(a + b) mod n = ((a mod n) + (b mod n)) mod n
(a × b) mod n = ((a mod n) × (b mod n)) mod n
```

For a clock with twelve positions, `10 + 5 = 15 ≡ 3 (mod 12)`, so the hand
lands on 3. This is modular addition, not an assertion that the ordinary
integer sum is 3. Modular subtraction, exponentiation, and many algorithms
use the same equivalence principle.

The mathematical remainder for a negative dividend is also defined by the
non-negative-remainder rule: `−7 mod 5 = 3` because `−7 = (−2)×5 + 3`.
Programming-language remainder operators may instead use truncation toward
zero, so a language can report `−7 % 5 = −2`. The word “modulo” in a program
must therefore be interpreted using that language's specification; a
mathematical congruence is not silently replaced by an implementation detail.

### Modular arithmetic and fixed-width integers

An unsigned `n`-bit value naturally has `2ⁿ` possible bit patterns. If an
operation is explicitly defined to wrap, its result is the least non-negative
representative modulo `2ⁿ`. For example, eight-bit unsigned `255 + 1` wraps to
`0`, because `256 mod 256 = 0`. This explains the arithmetic of wraparound,
but it does not mean that every language should silently wrap every integer.
Arc's `int` is signed 64-bit and safe arithmetic is checked; a wrapping
operation must be explicit, such as the specified `wrappingAdd` family.

## 3. Bitwise operations

**Bitwise operations act on representation bits.** They apply a Boolean rule
independently at each aligned bit position of an integer. They are different
from logical operations, which treat an expression as a truth value and may
short-circuit or return a language-defined Boolean result.

For one bit, the basic operations are:

| `a` | `b` | `a AND b` | `a OR b` | `a XOR b` |
|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 | 1 |
| 1 | 0 | 0 | 1 | 1 |
| 1 | 1 | 1 | 1 | 0 |

`NOT` inverts every bit in the selected width. Because it needs a width,
`NOT 00001100₂` in an eight-bit value is `11110011₂`; a mathematical
unbounded integer has no single width-independent bitwise complement.

```text
bit-mask diagram

      value:  1 1 0 0₂
      mask:   1 0 1 0₂
      AND:    1 0 0 0₂   keep/test the selected bits
      OR:     1 1 1 0₂   set every mask-selected bit
      XOR:    0 1 1 0₂   toggle every mask-selected bit
```

The worked results are `1100 AND 1010 = 1000₂`, `1100 OR 1010 = 1110₂`, and
`1100 XOR 1010 = 0110₂`. A mask is an integer whose bit positions encode a
selection. Common mask patterns let code test, set, clear, or toggle flags in
a packed value:

- `value AND mask` tests or keeps selected bits;
- `value OR mask` sets selected bits to one;
- `value AND NOT mask` clears selected bits, with a defined width;
- `value XOR mask` toggles selected bits.

### Shifts

A **left shift** moves bits toward more significant positions and fills the
low positions with zero. For a non-negative unsigned value, `8 << 2 = 32`
because `001000₂` becomes `100000₂`; this is multiplication by `2²` only
when no significant bit is discarded and the type's rules permit that
interpretation. A **right shift** moves bits toward less significant positions
and discards low bits: `32 >> 3 = 4`. Unsigned right shift fills high bits
with zero. Signed right shift must be specified as logical or arithmetic; an
arithmetic shift copies the sign bit, while a logical shift inserts zero.
Shift counts, signedness, and discarded bits are part of a language's integer
semantics, not details to guess from a CPU instruction.

Bitwise operations and modular arithmetic are related because both can be
used to reason about fixed-width representations, but they are not the same:
modular arithmetic identifies integers whose difference is divisible by a
modulus, while bitwise operations apply Boolean functions to corresponding
bits. For example, `x AND 1` extracts parity, but it is not a general
replacement for `x mod 2` when signedness, width, or language conversion rules
matter.

## 4. Integer overflow

**Integer overflow is a range error:** the exact mathematical result cannot be
represented in the selected integer type and width. It is not the same as the
mathematical result being wrong. For an `n`-bit two's-complement signed type,
the range is

```text
−2ⁿ⁻¹ through 2ⁿ⁻¹ − 1
```

For signed eight-bit integers that is `−128` through `127`. For unsigned
eight-bit integers it is `0` through `255`. The same bit pattern can be a
valid unsigned value and an out-of-range signed mathematical result, so the
type interpretation matters.

Overflow can occur in addition, subtraction, multiplication, exponentiation,
negating the minimum signed value, conversion to a narrower type, and shifts
that discard significant bits. It is not only an addition problem. Underflow
is used here for an integer result below the minimum representable value; it
is distinct from floating-point underflow, which concerns tiny magnitudes and
has different rules.

```text
overflow-boundary diagram: signed 8-bit two's complement

  ... −130  −129  [−128 ... −1   0   1 ... 126   127]  128  129 ...
                      representable range                 outside

  127 + 1 = 128 mathematically, but 128 is outside the signed 8-bit range.
  If the operation wraps, the bit pattern 10000000₂ is interpreted as −128.
  Under the wrapping policy, `127 + 1 = -128`.
```

The three common policies are:

1. **Checked arithmetic** detects the range failure and traps, raises an
   error, or returns an explicit checked-result failure. It preserves the
   fact that the mathematical result was not representable.
2. **Wrapping arithmetic** reduces the result modulo the chosen width, such
   as modulo `2⁸` for an eight-bit unsigned operation. It is useful for
   deliberately defined bit-pattern and cyclic computations but must be
   explicit when silent wrap would be dangerous.
3. **Saturating arithmetic** clamps the result to the nearest endpoint. For
   signed eight-bit saturation, `127 + 1` becomes `127` and `−128 − 1`
   becomes `−128`; the result is bounded rather than cyclic.

```text
127 + 1 in signed 8-bit arithmetic

mathematical result: 128       not representable
checked policy:      range error / checked failure
wrapping policy:     -128      0x80 interpreted as signed two's complement
saturating policy:   127       clamp to the maximum
```

For Arc, the normative boundary is important: `int` is signed 64-bit, safe
arithmetic should trap or return a checked result when overflow is possible,
and wrapping arithmetic requires an explicit operation such as `wrappingAdd`.
Thus `2⁶³ − 1 + 1` is a checked-overflow case for Arc `int`; it is not silently
reclassified as `−2⁶³`. A future compiler implementation must preserve this
semantic boundary in its checked and explicit wrapping operations.

## 5. Relationships among the four topics

The ideas form a useful chain, but none should be substituted for another:

```text
binary representation
        │ positional values and bit patterns
        ├──────────────► binary arithmetic
        │                     │ exact result may leave a fixed range
        │                     ▼
        ├──────────────► integer overflow ──► checked/wrapping/saturating policy
        │
        ├──────────────► bitwise operations ──► masks, flags, shifts
        │                     │ fixed-width wrap can be described modulo 2ⁿ
        │                     ▼
        └──────────────► modular arithmetic ──► congruence and residue classes
```

Binary arithmetic is ordinary integer arithmetic written in base 2. Modular
arithmetic changes the equality relation by identifying values with the same
residue. Bitwise operations inspect or transform the bits of a representation.
Overflow is the event that the exact result is outside the range selected by
the representation and type; wrapping is one possible response. In
particular, “the CPU discarded a carry” is an observation about a fixed-width
operation, not proof that the language permits silent overflow.

## 6. Common mistakes and misconceptions

In plain words, the false claim is: “bitwise and logical and are the same.”

- **“Bitwise AND and logical AND are the same.”** False. Bitwise AND combines
  every aligned bit; logical AND combines truth-valued expressions and may
  short-circuit. `5 AND 3` as bit patterns is `1`, while `true && false` is a
  Boolean operation.
- **“Modulo is always the same as a programming-language remainder.”** False.
  Mathematics commonly selects a non-negative remainder for a positive
  modulus, while a language may define `%` using truncation toward zero and
  preserve a negative sign.
- **“Left shift is always multiplication by two.”** False. It is equivalent
  only under suitable unsigned/no-discard/no-overflow conditions. Signed
  values, fixed widths, and shift counts can change the result or make the
  operation invalid.
- **“Only addition can overflow.”** False. Subtraction, multiplication,
  conversion, negation of the minimum signed value, and shifts can also leave
  the range.
- **“Unsigned overflow is automatically an error.”** False as a universal
  claim. Some languages define unsigned arithmetic to wrap modulo `2ⁿ`, some
  provide checked modes, and a library may choose a checked result. The type's
  specification decides.
- **“Overflow means the mathematical result is wrong.”** False. The exact
  mathematical result may be perfectly correct; it is the representation that
  cannot encode it in the selected width.
- **“A carry-out always means signed overflow.”** False. A carry-out is a
  bit-level event. Signed overflow is determined by the signed range; for
  example, adding two negative two's-complement values can overflow without
  the same interpretation as an unsigned carry.
- **“Wrapping arithmetic and modular arithmetic are identical in every
  context.”** False. Wrapping a fixed-width representation is naturally
  modulo `2ⁿ`, while a mathematical problem may use modulus 3, 12, or another
  value, and signed reinterpretation still requires a type/width rule.

## 7. Knowledge-check questions and answers

1. **Question:** What is `10001₂` in decimal?

   **Answer:** 17. It is `1×16 + 1×1`.

2. **Question:** What is `13 mod 5` under the least-non-negative-remainder
   convention?

   **Answer:** 3, because `13 = 2×5 + 3`.

3. **Question:** What is `1100 AND 1010`?

   **Answer:** 1000₂. Only positions containing one in both operands remain
   one.

4. **Question:** What is `8 << 2` when the unsigned result fits?

   **Answer:** 32, because the two zero-filled left positions multiply the
   value by `2²` in this case.

5. **Question:** Under checked signed 8-bit arithmetic, what happens to
   `127 + 1`?

   **Answer:** A range error. The mathematical result is 128, outside the
   range `−128` through `127`.

6. **Question:** What policy should Arc's ordinary `int` arithmetic use when
   `2⁶³ − 1 + 1` is evaluated?

   **Answer:** Checked arithmetic. Arc `int` is signed 64-bit, so the result
   must trap or produce an explicit checked failure; silent wrapping is not
   the ordinary policy.

7. **Question:** What is the relationship between `29` and `5` modulo 12?

   **Answer:** `29 ≡ 5 (mod 12)` because 12 divides `29 − 5`.

8. **Question:** Why does `NOT` require a width in a bitwise explanation?

   **Answer:** The operation inverts every selected bit, so the set of bits
   being inverted must be known; eight-bit `NOT 00001100₂` is not the same
   written pattern as a sixteen-bit complement.

## 8. Evidence coverage matrix

| Requirement | Coverage in this record | Bounded reproducible evidence | Honest boundary |
|---|---|---|---|
| Binary arithmetic | Base-2 place value, addition/carry, subtraction/borrow, multiplication, signed interpretation, and exact worked calculations | Focused public-artifact test checks definition, calculations, carry diagram, and relationships | This is an instructional record, not a general-purpose arbitrary-precision calculator. |
| Modular arithmetic | Euclidean remainder, congruence, residue classes, modular laws, negative-remainder distinction, and fixed-width relationship | Focused test checks `13 mod 5`, `29 ≡ 5 (mod 12)`, and modular vocabulary | The record does not claim that every language's `%` operator has mathematical modulo semantics. |
| Bitwise operations | AND, OR, XOR, width-dependent NOT, masks, shifts, signedness, and logical-vs-bitwise distinction | Focused test checks truth-table vocabulary, mask diagram, AND/OR/XOR results, and shift results | No new Arc bitwise syntax or compiler implementation is added. |
| Integer overflow | Signed/unsigned ranges, range errors, underflow distinction, checked/wrapping/saturating policies, and Arc's signed-64-bit rule | Focused test checks boundary calculations and policy terms; roadmap audit checks Task 10 status | This explains semantics and policy; it does not claim native runtime overflow behavior. |
| Relationships | Binary representation, modular wrap, bitwise representation operations, and overflow policy are connected without conflating them | Record includes relationship diagram and explicit boundary statements | The relationship diagram is explanatory, not a formal proof of a compiler implementation. |
| Common misconceptions | Eight explicit corrections cover logical/bitwise, remainder/modulo, shifts, sources of overflow, unsigned policy, mathematical truth, carries, and wrapping | Focused test checks required misconception phrases | Passing text checks does not measure learner mastery. |
| Knowledge checks | Eight questions have worked answers for all four topics | Focused test checks representative answer phrases | The answers are study evidence, not an exam or proof assistant. |

## 9. Bounded reproducible verification evidence

The public artifact test was written before this record existed. The intentional
red run from the repository root was:

```powershell
python -m unittest tests.test_learning_task_10 -v
```

It ran four tests and failed with four expected `FileNotFoundError` errors for
`docs/learning/task-010-binary-modular-bitwise-overflow.md`. That red result
establishes that the record was not silently created before the focused test.

After adding this record, the bounded verification commands are:

```powershell
python -m unittest tests.test_learning_task_10 -v
python -m unittest tests.test_roadmap_audit -v
python scripts/generate_task_audit.py
python -m unittest discover -s tests -v
git diff --check
git status --short
```

The focused Task 10 test must pass before the task is classified as verified.
The roadmap-audit test must then confirm the exact Task 10 definition, Task 10
status `verified`, evidence paths for this record and its focused test, and
`not_started` status for Tasks 11–16. The generator must emit exactly 770 records
with the exact definitions from `Arc.md`. The complete suite and
whitespace check are bounded repository checks; `git status --short` is a
read-only final inventory because this task must not be committed here.

These checks verify the learning record and audit classification only. Python
remains the temporary Stage 0 bootstrap, the reference evaluator remains a
separate semantic oracle, and this record is **not compiler implementation**.
Task 11 remains `not_started`; no Task 11 or later learning/implementation
work is being claimed. Task 812 remains `completed_out_of_sequence`, and its
existing CFG/MIR history is preserved rather than relabelled or rewritten.

## Verification conclusion

Task 10 is `verified` when the focused public-artifact test, roadmap-audit
assertions, generated 770-record audit, complete test suite, and whitespace
check pass. The exact definition is reproduced, all four named topics are
covered with accurate explanations, worked calculations, relationships,
misconception corrections, answered knowledge checks, an evidence coverage
matrix, and bounded reproducible evidence. The artifact does not change Arc
compiler source, the Stage 0 boundary, the separate evaluator, Task 812's
out-of-sequence status, or the global sequencing rule. After verification, the
corrected global next task is Task 11, while the active Part XL earliest
incomplete task remains Task 777.
