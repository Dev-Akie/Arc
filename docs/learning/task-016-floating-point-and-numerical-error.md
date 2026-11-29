---
title: Arc Global Task 16 - Floating-Point Representation and Numerical Error
tags:
  - project-progress
  - arc
  - learning
  - task-016
status: verified
---

# Arc Global Task 16: Floating-Point Representation, Rounding, Precision, and Numerical Error

**Status:** `verified` as a learning record. This status describes the
document and its focused public-artifact test; it does not by itself rewrite
the separate roadmap audit or task tracker.

## 1. Authoritative task definition and scope

The exact authoritative definition in `Arc.md` is:

> Study floating-point representation, rounding, precision, NaN, infinities, and numerical error.

This record explains the six required topics as numerical-computing concepts.
It uses binary IEEE-754-style formats because they make the trade-offs
concrete, while identifying which details are format-specific and which are
general principles. The record also connects those principles to Arc's
documented provisional `float` policy without claiming that a learning note is
an implementation.

Floating-point arithmetic is a finite approximation to arithmetic over the
real numbers. A floating-point format stores a finite set of values using a
sign, a scaled significand, and an exponent. Values that are not in that set
are rounded to a nearby representable value, and operations can create
special values or errors when their exact results exceed the finite range.
Numerical error is therefore not one single defect: it can come from input
measurement, representation, rounding at an operation, an unstable algorithm,
or a model that is sensitive to small changes in its inputs.

The central discipline is to distinguish these questions:

1. What exact mathematical value was intended?
2. Which values can the chosen format represent?
3. Which rounding rule is applied when an exact value is not representable?
4. How does the algorithm transform the resulting error?
5. What result and error bound does the application actually need?

The examples below are language-neutral unless a Python command is explicitly
shown as a bounded reproducibility check. A displayed decimal string is not
automatically the exact stored binary value.

## 2. A small floating-point model

### 2.1 Exact values and representable values

An **exact real value** is a mathematical value such as `1/10`,
`pi`, or `1 + 2^-53`. A **representable floating-point value** is one member
of the finite set supported by a particular format. Most real values do not
belong to that set. The operation usually called `fl(x)` means “the result of
rounding the exact value `x` into the selected floating-point format under the
active rounding mode.”

For a normal binary floating-point value, the conceptual form is:

```text
value = (-1)^sign * (1.fraction)_2 * 2^(unbiased_exponent)
```

The leading `1` is implicit for normal values. A finite format has a limited
number of fraction bits, a limited exponent range, and a finite number of
patterns. It cannot preserve every real number, every decimal fraction, or
every result of an exact calculation.

### 2.2 Binary64 layout

The common IEEE-754 binary64 format, often called double precision, uses 64
bits divided as follows:

```text
bit:  63 | 62                         52 | 51                         0
      +---+-----------------------------+------------------------------+
field | S |       exponent (11 bits)   |       fraction (52 bits)      |
      +---+-----------------------------+------------------------------+

normal finite value:
  (-1)^S * (1.fraction)_2 * 2^(exponent - 1023)
```

The 52 stored fraction bits plus the implicit leading `1` provide 53
significant binary bits for a normal value. The exponent bias is 1023. The
format is not “64 decimal digits”; its precision is approximately 15 to 17
significant decimal digits, depending on the value and the conversion being
performed.

The important exponent patterns are:

| Exponent field | Fraction field | Interpretation |
|---|---|---|
| all zero | all zero | `+0` or `-0`, selected by the sign bit |
| all zero | nonzero | subnormal (also called denormal) finite value |
| neither all zero nor all one | any | normal finite value |
| all one | all zero | positive or negative infinity |
| all one | nonzero | NaN, “not a number” |

For binary64, useful landmarks are:

- smallest positive normal: `2^-1022`, approximately `2.2250738585072014e-308`;
- smallest positive subnormal: `2^-1074`, approximately `4.9406564584124654e-324`;
- largest finite value: `(2 - 2^-52) * 2^1023`, approximately
  `1.7976931348623157e308`.

Subnormals fill the gap between zero and the smallest positive normal. They
use a leading `0` rather than the implicit normal leading `1`, so they provide
**gradual underflow**: a computation loses precision progressively as it
approaches zero instead of jumping immediately from the smallest normal to
zero. Some environments deliberately flush subnormals to zero for speed, so
software that depends on them must document that assumption.

The two zeros compare equal in ordinary numeric comparison, but their signs
can affect operations such as reciprocal: in an IEEE-style model,
`1 / +0` is `+infinity` and `1 / -0` is `-infinity`. Signed zero is a useful
reminder that a bit pattern and a mathematical comparison result are not the
same thing.

### 2.3 Why `0.1` is not generally exact

The decimal fraction `0.1` is exactly `1/10`. In binary it has a repeating
expansion:

```text
0.1 = 0.0001100110011001100110011..._2
```

There is no finite binary significand that ends this expansion exactly. A
binary64 conversion therefore chooses a nearby representable value. The exact
decimal value of the usual binary64 encoding is approximately:

```text
0.1000000000000000055511151231257827021181583404541015625
```

That is the stored value, not the short decimal spelling normally printed for
the source literal. A correctly chosen display routine may print `0.1` because
that short decimal round-trips to the same binary64 value. Display formatting
is another rounding decision and should not be confused with the stored
representation.

### 2.4 Range, overflow, and underflow

The finite range is controlled mostly by the exponent; the spacing between
nearby numbers is controlled by the significand precision and the exponent.

| Event | Exact result relative to the format | Typical IEEE-style result | Main risk |
|---|---|---|---|
| overflow | magnitude is above the largest finite value | signed infinity, or a trap if configured | later calculations may lose the fact that the value exceeded the range |
| underflow toward zero | nonzero magnitude is below the smallest normal | subnormal, then possibly zero | relative precision can become poor; a tiny result can disappear |
| cancellation | two close values are subtracted | a small result with few trustworthy leading digits | relative error can become large |
| invalid operation | no meaningful numeric result, such as `infinity - infinity` | NaN, or a trap if configured | NaN can propagate far from its origin |

Underflow is therefore not simply “negative overflow.” It is about a result
whose magnitude is too small for the available normal precision or range.
Overflow is about a result whose magnitude is too large for the finite range.

## 3. Rounding and precision

### 3.1 Rounding is the bridge from exact to representable

When an exact result is between two representable values, a rounding rule
selects one of them. Common modes are:

| Rounding mode | Meaning for a positive value between two representable values |
|---|---|
| round to nearest, ties to even | choose the nearest; on an exact halfway tie, choose the candidate whose least-significant retained bit is even |
| toward zero | discard the fractional part in the direction of zero |
| toward positive infinity | choose the least representable value no smaller than the exact value |
| toward negative infinity | choose the greatest representable value no greater than the exact value |

“Round to nearest, ties to even” is a useful default because it avoids a
systematic upward or downward bias when many exact results land exactly halfway
between candidates. For decimal integer rounding, it gives:

```text
1.5 -> 2       2.5 -> 2       3.5 -> 4       4.5 -> 4
```

The even result is selected on each tie. In a binary format, the same rule is
applied to the binary significand. Around `1.0`, the exact value `1 + 2^-53`
is halfway between `1.0` and `1 + 2^-52`; ties-to-even selects `1.0` because
its retained significand is even.

A correctly rounded operation means that the implementation returns exactly
the value that the selected rounding rule specifies for the exact mathematical
operation, subject to the format and special-value rules. Correct rounding
does not mean that the rounded result equals the exact real result.

### 3.2 Precision is finite significant information

**Precision** is the amount of significant information a representation or
calculation retains. In binary64, a normal number has 53 significant binary
bits. That is enough for roughly 15 to 17 significant decimal digits, not for
every 15-digit decimal fraction and not for arbitrary exact decimal work.

Precision is different from **accuracy**. Accuracy describes closeness to the
intended or exact value. A measurement can be precise but inaccurate when its
digits are tightly clustered around a biased value. A low-precision calculation
can occasionally be accurate for a particular value if that value is exactly
representable.

The phrase “machine epsilon” is used inconsistently. Two related quantities
should be named explicitly:

- the distance from `1.0` to the next larger binary64 value is `2^-52`;
- under round-to-nearest, the usual unit roundoff bound is `u = 2^-53`.

The **unit in the last place**, or **ulp**, is the spacing represented by the
least significant position at a particular magnitude. The spacing is not
constant across the entire number line:

```text
near 1.0:
  ... 1 - 2^-53 | 1.0 | 1.0 + 2^-52 | 1.0 + 2*2^-52 | ...

near 2.0:
  ... 2.0 - 2^-52 | 2.0 | 2.0 + 2^-51 | 2.0 + 2*2^-51 | ...
```

As the exponent increases, adjacent values become farther apart in absolute
terms. Relative spacing remains approximately bounded for normal values,
which is why floating point is often described as having roughly constant
relative precision rather than constant absolute precision.

### 3.3 Every operation can round

Even if two input values are representable, their exact sum, product, quotient,
or square root may not be. A simplified model for one correctly rounded normal
operation is:

```text
fl(x op y) = (x op y) * (1 + delta),    |delta| <= u
```

where `u` is the unit roundoff. This model is useful for error analysis, but it
has limits: it does not describe overflow, underflow near zero, NaN,
infinities, a non-nearest rounding mode, or an implementation that does not
provide the assumed correctness guarantee. It is a bound on one operation, not
a promise that a long computation has one equally small final error.

Extra precision in an intermediate result can reduce error. A **guard digit**
is an extra retained digit used to make an operation such as subtraction more
reliable. A fused multiply-add can similarly compute `a*b + c` with one final
rounding instead of rounding the product and then rounding the sum separately.
Those are implementation or algorithm choices, not automatic properties of
every floating-point expression.

## 4. NaN and infinities

### 4.1 NaN: not a number

**NaN** is a special floating-point value used for an undefined or invalid
numeric result, or for a deliberately missing numeric value. In an IEEE-style
model, examples that produce NaN include:

```text
0 / 0                 -> NaN
+infinity - infinity  -> NaN
0 * infinity          -> NaN
sqrt(negative value)  -> NaN, if the operation is defined in the real domain
```

NaN is unordered. The usual comparisons satisfy:

```text
NaN == NaN  -> false
NaN <  x    -> false
NaN >  x    -> false
NaN <= x    -> false
NaN >= x    -> false
NaN != NaN  -> true
```

The exact payload and whether a signaling NaN raises an exception are
environment details. Portable code should use an explicit `isNaN` predicate
when it wants to detect NaN; it should not search for a value equal to NaN.
Many ordinary operations propagate a quiet NaN, so the first invalid operation
may be earlier than the place where the final NaN is observed.

### 4.2 Infinities: signed unbounded results in the format's extended set

`+infinity` and `-infinity` are not very large finite values. They are special
values that represent a directed result beyond the finite range or a permitted
division by zero. They have ordering behavior useful for limits, but they do
not contain enough information to recover the finite magnitude that overflowed.

Typical IEEE-style results include:

```text
finite positive / +0 -> +infinity
finite negative / +0 -> -infinity
finite + +infinity  -> +infinity
+infinity + -infinity -> NaN
```

An environment may trap instead of producing a special value. A program that
needs portability must document whether exceptional arithmetic is represented,
raised, saturated, or rejected.

### 4.3 Arc's bounded numeric context

The repository's current `spec/numeric-semantics.md` records the following
provisional Arc 0.1 context:

- `float` is the host's IEEE-754-like double-precision value;
- NaN and infinities are preserved by the host arithmetic implementation;
- `float -> int` is explicit and rejects non-finite or out-of-range values;
- mixed `int`/`float` arithmetic requires an explicit conversion.

These statements are context for this learning record. They do not turn the
record into a complete Arc conformance specification, and they do not claim
that the native runtime, all targets, or final self-hosted implementation are
already available.

## 5. Numerical error

### 5.1 What “error” means

Let `x` be the exact value and `x_hat` be a computed or stored approximation.
The **absolute error** is:

```text
absolute error = |x_hat - x|
```

For nonzero `x`, the **relative error** is:

```text
relative error = |x_hat - x| / |x|
```

Absolute error answers “how many units away?” Relative error answers “how
large is the error compared with the value itself?” A one-unit absolute error
is serious for a true value of `0.1` but negligible for a true value of
`10^12`; a relative error is not useful at `x = 0`, where an absolute bound or
an application-specific scale is needed.

An **ulp error** counts the distance in representable steps near the result.
It is useful for comparing correctly rounded implementations, but the size of
one ulp changes with the exponent. ULP error is not interchangeable with
relative error near zero, at a binade boundary, or for special values.

### 5.2 Sources of numerical error

| Source | Meaning | Example |
|---|---|---|
| input or measurement error | the supplied data already differs from reality | a sensor reports `20.01` instead of the physical value |
| representation error | an exact input is not in the format's representable set | binary64 stores decimal `0.1` nearby |
| roundoff error | an operation's exact result is rounded | the exact sum falls between two representable values |
| truncation or discretization error | a continuous process or infinite series is approximated by a finite one | stopping a numerical integral after a finite number of steps |
| cancellation | nearly equal large terms erase significant leading digits | computing `sqrt(1+x) - 1` for tiny `x` |
| overflow or underflow | the exponent range is exceeded at either end | a product becomes infinity or a tiny result becomes zero |
| model error | the mathematical model omits a relevant phenomenon | treating air resistance as zero in a long flight calculation |

Not all error is floating-point error. Increasing precision cannot repair a
wrong physical model or an incorrectly measured input.

### 5.3 Forward error, backward error, conditioning, and stability

The **forward error** compares the algorithm's output with the exact desired
answer. A **backward error** asks a different question: for which nearby input
would the computed output be exact? Backward error is often easier to bound and
is a powerful way to judge numerical algorithms.

The **condition** of a problem measures how much the exact answer can change
when the input changes slightly. A well-conditioned problem is insensitive to
small input changes; an ill-conditioned problem can amplify tiny input errors.

An algorithm is **numerically stable** when its computed result is controlled
by reasonable input and roundoff perturbations, often expressible as the exact
answer to a nearby problem. A stable algorithm cannot make an ill-conditioned
problem insensitive, but it can avoid adding unnecessary error.

This gives a useful separation:

```text
input perturbation --condition of the problem--> unavoidable sensitivity
                              ^
                              |
computed operations --stability of the algorithm--> avoidable amplification
```

**Catastrophic cancellation** occurs when subtracting nearly equal quantities
removes leading significant digits. The absolute error may remain small while
the relative error of the small difference becomes large. Cancellation is a
warning sign, not a proof that every subtraction is bad: subtracting exact or
well-correlated values can still be safe, and a mathematically ill-conditioned
problem can remain difficult even with a stable algorithm.

### 5.4 Relationships among the concepts

| Relationship | Precise comparison | Practical consequence |
|---|---|---|
| exact real number versus representable floating-point number | the exact value belongs to the mathematical domain; the stored value belongs to a finite format | conversion can create representation error before arithmetic begins |
| rounding versus numerical error | rounding is the rule that selects a representable value; the difference from the exact value is one source of numerical error | changing the rounding mode changes the error pattern but does not make the format infinite |
| precision versus accuracy | precision is retained significant information; accuracy is closeness to the intended value | a precise but biased result can be inaccurate; more digits do not fix bad inputs |
| absolute error and relative error | absolute error uses the original unit; relative error scales by the exact magnitude | choose the metric that matches the application's tolerance and scale |
| overflow versus underflow | overflow exceeds the upper magnitude range; underflow approaches the lower magnitude range | overflow often creates infinity; underflow can pass through subnormals and then zero |
| NaN and infinities | both are special values; infinity is ordered by direction, while NaN is unordered | `isFinite` and `isNaN` checks are different; infinity is not a NaN |
| ulp and relative error | ulp is a local representable-step distance; relative error is scale-normalized distance from the exact value | a fixed ulp tolerance is not a universal relative tolerance |
| cancellation and condition | cancellation is an operation-level loss of leading digits; conditioning is a property of the mathematical problem | algebraic reformulation can help a stable algorithm, but it cannot cure an intrinsically ill-conditioned problem |
| conditioning and stability | conditioning describes unavoidable input sensitivity; stability describes how much error the algorithm adds | assess the problem and the algorithm separately |
| guard digits and precision | a guard digit supplies temporary extra information for a vulnerable operation; general precision is the format's retained information | local extra precision can improve subtraction without changing the whole data type |
| finite arithmetic and special values | finite results use ordinary sign/exponent/significand rules; NaN and infinity use reserved encodings | finite-only proofs need explicit preconditions excluding overflow, underflow, NaN, and infinity |

## 6. Practical worked examples

### Worked example: 0.1

The exact decimal values `0.1` and `0.2` are not finite binary fractions. A
typical correctly rounded binary64 calculation therefore behaves like this:

```text
exact mathematical sum:       0.1 + 0.2 = 0.3
binary64 expression result:   0.1 + 0.2 = 0.30000000000000004
comparison:                   (0.1 + 0.2) == 0.3  -> false
```

The result is not random. Each literal is rounded on conversion, and the
addition is rounded again. Printing with fewer digits may hide the difference,
while an exact decimal or integer-cents representation may be the correct
choice for a monetary invariant.

For a money amount, a safer design is often:

```text
store $12.34 as 1234 integer cents
add 1234 + 99 = 1333 cents
format 1333 as $13.33
```

If fractional rates or very large ranges are required, a decimal type with a
documented rounding policy may be more appropriate. The choice is a domain
contract, not a claim that binary floating point is universally wrong.

### Worked example: rounding

Suppose the available values near `1.0` are spaced by `2^-52` above `1.0`.
The exact value `1 + 2^-53` is halfway between `1.0` and `1 + 2^-52`:

```text
1.0 ---------------- midpoint ---------------- 1.0 + 2^-52
                         1.0 + 2^-53
```

Under round-to-nearest, ties-to-even, the midpoint rounds to `1.0`. The rule
does not say that every nearby value rounds down; values closer to the upper
candidate round up. At a different binade boundary the absolute spacing also
changes, so a tolerance expressed only as a fixed decimal number can be
misleading.

### Worked example: precision at a large magnitude

Binary64 has 53 significant binary bits. At `2^53`, the spacing between
adjacent representable integers is `2`, so:

```text
2^53 + 0  -> representable
2^53 + 1  -> rounds to a neighboring representable value, commonly 2^53
2^53 + 2  -> representable
```

Thus a binary64 value can exactly represent many small integers and still fail
to represent every integer once the magnitude grows. “It has a large range”
does not mean “it preserves unit precision across that range.”

### Worked example: catastrophic cancellation

Consider the mathematically equivalent expressions:

```text
direct:  sqrt(1 + x) - 1
stable:  x / (sqrt(1 + x) + 1)
```

For `x = 10^-16`, the exact answer is about `5 * 10^-17`. In a binary64
calculation, `1 + x` may round to `1.0` before the square root, making the
direct expression evaluate to `0.0`. The rationalized expression avoids
subtracting two nearly equal numbers and retains a useful nonzero result.

The transformation does not create information that was absent from the input;
it avoids discarding significant digits during an ill-conditioned operation.

### Worked example: summation

Let `a = 10^16`, `b = -10^16`, and `c = 1`. The exact sum is `1`, but
floating-point addition is not generally associative:

```text
(a + b) + c = (10^16 + -10^16) + 1 = 0 + 1 = 1

a + (b + c) = 10^16 + (-10^16 + 1)
             = 10^16 + -10^16
             = 0              (the +1 is too small at that magnitude)
```

Possible mitigations include pairwise summation, sorting by magnitude where
appropriate, compensated algorithms such as Kahan summation, or a higher-
precision accumulator. None is a universal replacement for choosing an error
bound that matches the application.

### Worked example: infinity and NaN

An IEEE-style extended-value model distinguishes these cases:

```text
1.0 / +0.0       -> +infinity       overflow or directed division result
0.0 / 0.0        -> NaN             invalid operation
+infinity - 5.0  -> +infinity       infinity remains directed
+infinity - +infinity -> NaN        undefined difference of equal infinities
NaN + 5.0        -> NaN             ordinary propagation
```

An implementation may raise an exception instead of returning a special
value, so code must use the numeric contract of its language and runtime. A
finite-range algorithm should check for non-finite results at a boundary rather
than allowing a NaN to silently pass through many later calculations.

### Worked example: absolute versus relative error

Suppose an exact result is `1000` and the computed result is `1000.1`:

```text
absolute error = |1000.1 - 1000| = 0.1
relative error = 0.1 / 1000 = 0.0001 = 0.01%
```

For an exact result of `0.001` with the same absolute error, the relative error
would be `100`, or `10,000%`. The same absolute difference therefore has very
different significance at different scales. At or near zero, use an absolute
tolerance or a combined criterion such as:

```text
|x_hat - x| <= absolute_tolerance + relative_tolerance * |x|
```

The tolerances must come from the application's units and risk, not from a
blind universal constant.

## 7. Common misconceptions

### “0.1 is represented exactly in binary floating point.”

False for ordinary finite binary formats such as binary32 and binary64.
`1/10` has a repeating binary expansion, so conversion rounds it to a nearby
representable value. A decimal display may still print the short text `0.1`.

### “More decimal digits always mean more accuracy.”

False. More displayed digits can expose stored noise or a precise result of an
inaccurate model. Accuracy depends on closeness to the intended value, input
quality, conditioning, algorithmic stability, and rounding—not only on the
number of characters printed.

### “Rounding error is the same as a bug.”

False. Rounding is an expected part of finite arithmetic. It becomes a bug
when the algorithm ignores its magnitude, violates a stated tolerance, uses an
unsuitable representation, or mishandles a special value. A correctly rounded
operation can still be part of an inaccurate overall algorithm.

### “NaN is equal to itself.”

False in IEEE-style numeric comparison: `NaN != NaN` is true and ordinary
ordering comparisons with NaN are false. Use an explicit `isNaN` predicate.

### “Infinity is just a very large finite number.”

False. Infinity is a reserved special value with no recoverable finite
magnitude. It can participate in directed operations, and expressions such as
`infinity - infinity` can produce NaN.

### “Floating-point addition is associative.”

False in general. Each grouping can round at a different point, as the
`10^16`, `-10^16`, and `1` example demonstrates. Algebraic identities over the
real numbers cannot all be applied unchanged to finite floating-point values.

### “A small relative error is always harmless.”

False. A small local error can be amplified by an ill-conditioned problem,
repeated millions of times, or fed into a threshold, branch, geometric
predicate, or financial invariant. The required tolerance is domain-specific.

### “One epsilon is a universal floating-point tolerance.”

False. ULP spacing depends on magnitude; absolute and relative error answer
different questions; values near zero need special treatment; and NaN and
infinity are not ordinary finite values. A comparison policy should state its
scale, tolerance, and special-value behavior.

## 8. Knowledge-check questions and answers

### 1. What are the three conceptual components of a normal finite binary floating-point encoding?

**Answer:** A finite encoding with a sign, exponent, and significand. The
stored fraction and biased exponent determine a scaled significand; normal
values also have an implicit leading `1`.

### 2. What is the usual unbiased tie rule for a correctly rounded operation?

**Answer:** Round to nearest, ties to even. This selects the closer
representable value and uses the even retained significand on an exact tie.

### 3. What is NaN?

**Answer:** A not-a-number value. It represents an invalid or undefined
numeric result in an IEEE-style model and is unordered with ordinary values.

### 4. What does overflow mean in floating-point arithmetic?

**Answer:** A value beyond the largest finite magnitude. The result may become
signed infinity or may raise a configured exception.

### 5. How is relative error defined for a nonzero exact value?

**Answer:** Absolute error divided by the magnitude of the exact value:
`|x_hat - x| / |x|`.

### 6. What is catastrophic cancellation?

**Answer:** Cancellation of nearly equal leading digits. The resulting
absolute error may be small while the relative error of the small difference is
large.

### 7. Why is precision different from accuracy?

**Answer:** Precision describes how much significant information is retained;
accuracy describes closeness to the intended value. A calculation can be
precise but biased, or accurate for a special exactly representable value with
limited general precision.

### 8. Why are `isNaN` and `isFinite` preferable to ordinary equality tests for special values?

**Answer:** NaN is not equal to itself, and infinity is a special non-finite
value rather than an ordinary large number. Explicit predicates state the
intended classification directly.

### 9. What is the difference between conditioning and stability?

**Answer:** Conditioning describes the mathematical problem's sensitivity to
input changes; stability describes how much additional error the algorithm's
operations introduce. An algorithm can be stable even when the problem is
ill-conditioned.

### 10. Why can `a + b + c` depend on parentheses?

**Answer:** Floating-point addition rounds intermediate results, and rounding
is not generally associative. Different groupings can discard different small
terms before the final addition.

## 9 Evidence coverage matrix

| Requirement or claim | Coverage in this record | Bounded reproducible evidence | Honest boundary |
|---|---|---|---|
| Exact authoritative definition | The contiguous `Arc.md` sentence is reproduced in Section 1 | `tests/test_learning_task_16.py` checks the exact definition string | The record does not edit or replace `Arc.md` |
| Floating-point representation | Binary64 sign/exponent/fraction layout, normal/subnormal/special encodings, range, signed zero, and `0.1` conversion | Focused test checks representation vocabulary, binary layout, and subnormal/ULP terms | The diagram is an instructional model, not a new Arc ABI commitment |
| Rounding | Four common modes, ties-to-even, correctly rounded operation, midpoint example, and guard digits | Focused test checks rounding vocabulary and the worked rounding example | Actual target rounding modes are not implemented by this record |
| Precision | Significand bits, binary64 decimal range, machine-epsilon naming, ULP spacing, and large-magnitude integer example | Focused test checks precision, significand, ULP, and the `2^53` worked example | Precision claims are format-specific and do not promise exact decimal arithmetic |
| NaN | Encoding, invalid-operation examples, unordered comparison, propagation, and detection | Focused test checks NaN vocabulary, misconceptions, and answered checks | The record does not claim every runtime's trap or payload behavior |
| Infinities | Encoding, signed direction, overflow context, operations, and distinction from NaN | Focused test checks infinity vocabulary, worked special values, and misconceptions | A language may trap instead of materializing an infinity |
| Numerical error | Absolute, relative, ULP, forward/backward error, sources, conditioning, stability, cancellation, and propagation | Focused test checks error relationships, cancellation, and summation examples | No universal tolerance or domain-specific safety claim is made |
| Comparisons and relationships | Section 5.4 compares exactness, rounding, precision, errors, special values, cancellation, conditioning, stability, and guard digits | Focused test checks the relationship phrases and heading | Relationships explain reasoning; they do not prove a compiler implementation |
| Practical worked examples | `0.1`, midpoint rounding, `2^53`, cancellation, summation, NaN/infinity, and absolute/relative error | Focused test checks all named worked examples | Examples are explanatory and not Arc application test cases |
| Diagrams | Binary64 bit layout, local representable spacing, rounding midpoint, and error-flow diagram | Focused test checks fenced text diagrams and the bit-layout label | Text diagrams are not executable specifications |
| Common misconceptions | Eight misconception sections correct frequent claims about exactness, accuracy, error, NaN, infinity, associativity, and tolerance | Focused test checks each misconception phrase | Corrections are bounded to this curriculum topic |
| Answered knowledge checks | Ten questions with explicit `Answer` paragraphs | Focused test checks representative exact answer phrases | Questions are study evidence, not an external certification |
| Reproducible evidence | Red and green focused test commands plus `git diff --check` are recorded in Section 10 | Run from the Arc repository root with the stated Python command | No full-suite, audit regeneration, or native-build result is inferred |

## 10. Bounded reproducible evidence

All commands in this section are run from `E:\Gpt Obsidian\Arc` and are
deliberately limited to the public learning-record seam.

### Red test-first run

The test was added before the learning record existed:

```text
python -m unittest tests.test_learning_task_16 -v
```

Expected red result captured on 2026-11-29:

```text
Ran 4 tests in 0.005s
FAILED (errors=4)
FileNotFoundError: ... docs\learning\task-016-floating-point-and-numerical-error.md
```

The four errors were intentional missing-record failures, not missing
compiler behavior.

### Green focused run

After the Markdown record was added, the same focused command is the bounded
verification gate:

```text
python -m unittest tests.test_learning_task_16 -v
```

Expected green result:

```text
Ran 4 tests in ...s
OK
```

The test reads one UTF-8 Markdown artifact and checks its public instructional
content. It does not import compiler modules, execute Arc source, or inspect
private implementation details.

### Formatting and scope check

```text
git diff --check
```

The focused change is limited to this record and its public-artifact test. No
compiler source, `Arc.md`, audit, tracker, or main `Project.md` file is part of
the Task 16 change. The record is not a substitute for regenerating a roadmap
audit, and no audit or tracker status is silently inferred from this local
test.

## 11. Implementation and sequencing boundaries

This is a learning milestone only.

- Python 3.13.17 remains a **temporary Stage 0** bootstrap language. The
  Python test is a document check; it does not make Python the Arc target or a
  permanent compiler dependency.
- The **reference evaluator** remains a separate semantic oracle. Nothing in
  this record adds floating-point operations to the evaluator or treats the
  examples as evaluator conformance evidence.
- This record is **not compiler implementation** evidence. It does not change
  the lexer, parser, type checker, IR, runtime, native backend, or standard
  library.
- **Native x86-64 Linux/ELF compilation is not claimed.** The current host and
  toolchain limitation remains unchanged, and no native executable evidence is
  required for this learning record.
- **Arc self-hosting is not claimed.** The self-hosting roadmap and bootstrap
  dependency boundaries remain unchanged.
- Task 812 remains `completed_out_of_sequence`; this learning record does not
  satisfy, reorder, supersede, or justify skipping any Part XL task.
- Task 17 is outside this record and is not started. This record therefore
  preserves the requested global sequence boundary after Task 16.

**Verification conclusion:** Floating-point representation has been explained
as a finite sign/exponent/significand encoding; rounding and precision have
been separated from accuracy; NaN and infinities have been classified; and
numerical error has been analyzed through absolute/relative/ULP measures,
cancellation, conditioning, stability, and worked examples. The focused
public-artifact test supplies bounded evidence for the record while preserving
the Stage 0, reference-evaluator, native, self-hosting, and Task 812
out-of-sequence boundaries.
