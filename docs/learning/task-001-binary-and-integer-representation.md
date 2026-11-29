# Global Task 1 — Binary and integer representation

Status: `verified`

Exact authoritative definition from [`Arc.md`](../../Arc.md:7921):

> Learn binary, hexadecimal, bits, bytes, signed numbers, unsigned numbers,
> and two's-complement representation.

Evidence record date: 2026-11-29

## Core concepts

### Bits and binary

A bit is one binary digit, either `0` or `1`. A bit can represent two states.
For an unsigned binary number, the position at index `k`, counting from the
rightmost position at zero, contributes `bit × 2^k`.

For example:

```text
0b101101 = 1×32 + 0×16 + 1×8 + 1×4 + 0×2 + 1×1
          = 32 + 8 + 4 + 1
          = 45
```

Binary is useful to hardware because digital logic naturally distinguishes
two stable states. A bit pattern is not inherently signed or unsigned; its
interpretation comes from the selected representation.

### Bytes and bit groups

A byte is eight bits. It has `2^8 = 256` possible bit patterns. A four-bit
group is a nibble and maps directly to one hexadecimal digit. In the usual
notation, `0b` marks binary and `0x` marks hexadecimal.

An unsigned `n`-bit value has the range:

```text
0 through 2^n - 1
```

Therefore an unsigned byte ranges from `0` through `255`.

### Hexadecimal

Hexadecimal is base 16. Its digits are `0–9` and `A–F`, where `A=10`,
`B=11`, `C=12`, `D=13`, `E=14`, and `F=15`. Each hex digit represents
exactly four binary bits:

| Hex | Binary | Decimal |
|---:|:---:|---:|
| `0` | `0000` | 0 |
| `1` | `0001` | 1 |
| `A` | `1010` | 10 |
| `F` | `1111` | 15 |

For example:

```text
0xB7 = 0b1011 0111
     = 11×16 + 7
     = 183
```

Hexadecimal is a compact spelling of bits, not a different underlying value.

### Unsigned and signed numbers

An unsigned representation assigns every available bit pattern to a
non-negative value. An `n`-bit unsigned representation therefore has
`2^n` values.

For a signed two's-complement representation, the top bit acts as the sign
weight. An `n`-bit signed value has the range:

```text
-2^(n-1) through 2^(n-1) - 1
```

An eight-bit signed value therefore ranges from `-128` through `127`. The
range is asymmetric because there is one more negative value than positive
value.

### Two's complement

To encode a negative integer `-x` in an `n`-bit two's-complement representation:

1. Write the positive magnitude `x` in `n` bits.
2. Invert every bit.
3. Add one, retaining only `n` bits.

Equivalently, the bit pattern for `-x` is `2^n - x` modulo `2^n`.

For eight-bit `-13`:

```text
 +13       00001101
 invert    11110010
 add one   11110011
```

`11110011` is `243` when read unsigned. When read as signed two's complement,
subtract `256`, giving `243 - 256 = -13`.

The all-zero pattern is zero. The pattern `11111111` is `255` unsigned and
`-1` signed. The pattern `10000000` is `128` unsigned and `-128` signed in
an eight-bit two's-complement interpretation.

## Worked examples

### Decimal, binary, and hexadecimal conversion

```text
45 decimal = 0b101101 = 0x2D
```

The hexadecimal form is obtained by padding binary to complete nibbles:

```text
0010 1101 = 0x2D
```

### Bit masking

```text
  0b10110000
& 0b11110000
------------
  0b10110000
```

The mask keeps the high nibble and clears the low nibble. This operation is
about individual bits and does not by itself imply signedness.

### Signed overflow boundary

In eight-bit two's complement:

```text
  01111111   = 127
+ 00000001   = 1
------------
  10000000
```

The resulting pattern represents `-128` if fixed-width wraparound is used.
That is a representation-level result, not a universal arithmetic rule. Arc's
current Stage 0 numeric policy uses checked signed arithmetic, so an eventual
Arc implementation must not silently turn `127 + 1` into `-128` merely because
the target representation has eight bits.

### Distinguishing pattern from interpretation

The same eight bits `10000000` can mean:

- `128` under unsigned interpretation;
- `-128` under signed two's-complement interpretation;
- a raw byte value when treated as storage rather than a number.

The type and operation determine which interpretation is valid.

## Verification questions and answers

1. **How many distinct patterns does a byte have?** `256`, because eight
   independent bits give `2^8` combinations.
2. **What is `0x3F` in binary?** `0b0011_1111`.
3. **What is `0b11001010` unsigned?** `202` (`128 + 64 + 8 + 2`).
4. **What is `0b11001010` as signed eight-bit two's complement?** `-54`,
   because `202 - 256 = -54`.
5. **How is `-1` represented in any fixed-width two's-complement width?** All
   bits are `1`; for eight bits it is `11111111`.
6. **Why is the signed eight-bit range not `-127..127`?** Two's complement
   dedicates the pattern `10000000` to `-128`, so the negative side has one
   additional value.
7. **Does hexadecimal change a value?** No. It is a compact base-16 notation
   for the same bit pattern.
8. **Why must an Arc compiler distinguish signed and unsigned types?** The
   same bit pattern can have different values, ranges, comparisons, shifts,
   and overflow behavior depending on its type.

## Arc/compiler relevance

This foundation is necessary for later Arc type-system, numeric-semantics,
IR, ABI, object-file, and native-backend work. It also establishes why the
compiler must keep value interpretation separate from raw storage and why
checked overflow rules cannot be inferred from machine wraparound.

The record is a learning deliverable, not a claim that Arc's native integer
backend or complete fixed-width type system has been implemented.

