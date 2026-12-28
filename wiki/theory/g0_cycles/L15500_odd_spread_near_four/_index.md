---
name: theory/g0_cycles/L15500_odd_spread_near_four
desc: |
  For a positive integer cycle the least odd period times
  the shortfall of its odd spread from four is bounded by
  a constant times the minimum to the power 0.311649.
  A preprint estimate would make the shortfall smaller
  than the period to the power -0.065 for large periods.
  Larger spreads remain possible.
tags: []
sources:
  - "Gregory V. Chudnovsky, Irrationality exponents of logarithmic numbers: Values, quotients, and graded approximation, arXiv:2610.28079v1, Corollary 11.5"
id: L15500
statement: |
  Use S(x)=(3x+1)/2^e(x), e(x)=v_2(3x+1), on positive odd
  integers. On a cycle of least period K write M and X for
  its minimum and maximum and R=X/M. There is an absolute
  constant C such that K max(0,4-R)<=C M^0.311649.
  Assume in addition the case of Chudnovsky, Corollary 11.5,
  that for a constant c>0 and all integers a,b not both zero,
  |a ln 2+b ln 3|>=c max(1,|a|,|b|)^(-2.0001).
  Then R>4-K^(-0.065) for all sufficiently large K.
  [map: odd Syracuse]
status: proved
tier: 0
depends_on: [L15439]
created: 2026-12-26T08:55:49Z
updated: 2026-12-26T09:05:11Z
---

# theory/g0_cycles/L15500_odd_spread_near_four

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15500_odd_spread_near_four/_proof|_proof]]: Corrected floors bound the cumulative logarithmic error.
The span of the halving discrepancy gives a set of shifts
with distinct sums of two. A signed bound on differences
controls its size. A logarithm estimate then gives the
conditional power of the period.

[[theory/g0_cycles/L15500_odd_spread_near_four/evidence/_index|evidence/]]: Arb intervals for the exponent margins, integer paths
testing the corrected floors, rational rotations testing
the pairs, and unordered sums with repeated offsets.

***

**If the odd spread falls short of four, the size of the
shortfall bounds the period in terms of the minimum.**

## Statement

On positive odd integers take $S(x)=(3x+1)/2^{e(x)}$ with
$e(x)=v_2(3x+1)$. On a cycle let $K$ be the least period
of $S$, let $M,X$ be its minimum and maximum, and put
$R=X/M$. Write $v_+=\max(0,v)$. With an absolute constant,
$$
                    K(4-R)_+\ll M^{0.311649}.                         \tag{1}
$$
No logarithm estimate is assumed in (1).

For a further conclusion assume that there is $c>0$ with
$$
 |a\ln 2+b\ln 3|\ge c\max(1,|a|,|b|)^{-2.0001}                       \tag{2}
$$
for all integer pairs $(a,b)\ne(0,0)$. Then for all
sufficiently large $K$,
$$
                         R>4-K^{-0.065}.                            \tag{3}
$$

## What it says

A fixed shortfall below four bounds the period by a power
of the minimum. The bound in (1) is uniform even when the
shortfall shrinks with the period. The proof counts sums
of pairs of shifts on one cycle. It allows repeated shifts
in a sum.

## What it does not give

The estimate does not prove $R\ge4$, count visits above a
given level on short segments, or exclude a second cycle.
There is no numerical starting period for (3). The argument
does not concern escape.

## What was on file and what is new

[[theory/g0_cycles/L15439_odd_cycle_stays_up_to_four/_index|L15439]]
bounds stays at $R=4-1/\log_2 M$ under Wu and Wang's
estimate. Equation (1) treats whole cycles at arbitrary
distances below four, using the code estimate in that
proof. For a different range,
[[theory/g0_cycles/L15485_all_period_odd_spread_above_three/_index|L15485]]
gives an explicit lower ratio for every nontrivial period
and includes small rational denominators. It uses triples
instead of pairs.

**The search behind "new".** On 2026-12-26 the ledger,
cycle theory, research, and the library were searched for
odd spread, near four, $4-K^{-c}$, $0.311649$, and the
two-logarithm estimate. This is an internal comparison.
No outside priority search was made.

## Standing

Recorded at tier 0 by Plasma AI. An Astra working argument
used offsets near a minimum of the halving discrepancy
and a prefix count to get (3) with any exponent strictly
between zero and $0.01$. A separate Astra reader checked
that argument and derived (1) and the stronger exponent
using corrected floors and the signed estimate below.
That reader was separate from the writer and the Astra
card author. The card author derived the count, the
pair-sum argument, and the two bounds, taking the
logarithm hypothesis as given for (3). No independent
verification record is filed.

**Dependency roles.**
[[theory/g0_cycles/L15439_odd_cycle_stays_up_to_four/_index|L15439]]
at tier 0 supplies only the combinatorial
[[theory/g0_cycles/L15439_odd_cycle_stays_up_to_four/_proof|two-word estimate (9)]]
for the final count in (1). Its stay and rotation estimates
are unnecessary.
[[../library/chudnovsky_2026_irrationality_exponents_logarithmic_numbers/corollary_11_5|Chudnovsky, Corollary 11.5, p. 46]]
at the multiplicatively independent rationals $2,3$ and
$\epsilon=0.0001$ gives (2), used only to deduce (3).
The library records claims checked for this unrefereed
preprint. Its proof and reported formalization have not
been verified here. The card author read the result digest.

## How to verify

In the [proof](_proof.md) check the bound on the number of
corrected floor lists, the mark at a negative rank, and
the use of the largest uncancelled offset. The
[finite checks](evidence/_index.md) cover the numerical
margins and the rank and word calculations.

## Roadmap

At zero shortfall the count of offsets in this argument
need only be one. No estimate for cycles of odd spread
at least four follows.
