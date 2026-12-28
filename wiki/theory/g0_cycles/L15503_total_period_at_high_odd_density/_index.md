---
name: theory/g0_cycles/L15503_total_period_at_high_odd_density
desc: |
  Above a fixed odd density greater than log_3 2, bound the
  total period and number of negative rational cycles over
  divisors of one denominator or all denominators up to a
  cutoff. Both orders are attained along a sequence in the
  divisor case. There is no critical endpoint estimate.
tags: []
sources: []
id: L15503
statement: |
  On rationals of odd denominator let T(x)=x/2 on even
  numerators and (3x+1)/2 on odd numerators, in lowest terms.
  Count negative cycles once up to rotation. Write n(C) for
  the least period, k(C) for its number of odd sites, and
  b(C) for the common reduced positive denominator.
  Fix log_3 2<a<1, keep k(C)>=a n(C), and set
  h=H_2(a)/(a log_2 3) with H_2 binary entropy in bits.
  For d=1 take B>=1 integral prime to six and b(C) dividing B.
  For d=2 take B>=1 real and b(C)<=B. With L=1+log_2 B,
  sum_C n(C) <<_a B^(d h)/sqrt(L) and
  sum_C 1 <<_a B^(d h)/L^(3/2).
  For d=1 both reverse bounds up to constants depending on a
  hold at B=3^ceil(a m)-2^m for all sufficiently large
  integers m. [map: rational shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-26T08:59:15Z
updated: 2026-12-26T09:02:57Z
---

# theory/g0_cycles/L15503_total_period_at_high_odd_density

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15503_total_period_at_high_odd_density/_proof|_proof]]: A correction to the geometric cost of reversed gaps bounds
both a starting magnitude and the cost of shifting a block.
Count suffixes by their total gap and use marked parity words
for the lower bound.

[[theory/g0_cycles/L15503_total_period_at_high_odd_density/evidence/_index|evidence/]]: Enumerate high-density negative words and compare their
marked sites, shifted gap windows, and denominator spacing
with the identities in the proof.

***

**For negative rational cycles above a fixed odd density,
one count bounds all periods together and distinguishes
marked sites from whole cycles.**

## Statement

Use the shortcut map on rationals of odd denominator,
$T(x)=x/2$ for even numerator and $T(x)=(3x+1)/2$ for
odd numerator, in lowest terms. On a cycle $C$ of negative
points let $n(C)$ be the least period in shortcut steps,
$k(C)$ the number of odd sites in one lap, and $b(C)$
the common reduced positive denominator. Count each cycle
once up to rotation.

Write $\log=\log_2$ and $H_2(a)=-a\log a-(1-a)\log(1-a)$.
Fix
$$
 \log_3 2<a<1,\qquad h=\frac{H_2(a)}{a\log 3}.
$$
Keep the cycles with $k(C)\ge a n(C)$. Use either row
of the table with $B\ge1$ and $L=1+\log B$.

| $d$ | Range of $B$ | Condition |
| --- | --- | --- |
| $1$ | integer prime to six | $b(C)\mid B$ |
| $2$ | real | $b(C)\le B$ |

Then
$$
 \sum_C n(C)\ll_a\frac{B^{dh}}{\sqrt L},\qquad
 \sum_C 1\ll_a\frac{B^{dh}}{L^{3/2}}.
 \tag{1}
$$
For $d=1$ both bounds hold in reverse up to constants
depending on $a$ at
$$
 B=3^{\lceil am\rceil}-2^m
$$
for all sufficiently large positive integers $m$.

## What it says

The first sum counts periodic sites, including the even
ones. A block of reversed gaps between odd sites forces
a congruence on its start. Clearing the denominators of
two starts costs one factor $B$ when both divide $B$ and
at most $B^2$ in the other case. This accounts for the two
powers in (1).

## What it does not give

The constants depend on the fixed separation of $a$ from
$\log_3 2$ and from one. The lower construction allows
cancellation of the denominator and gives no matching
order for $d=2$. No estimate here excludes an additional
positive integer cycle.

## What was on file and what is new

[[theory/g0_cycles/L14357_total_period_at_one_complement_denominator/_index|L14357]]
bounds the total period of positive integer cycles at one
denominator of their complementary words.
[[theory/g0_cycles/L14456_critical_products_and_cancellation/_index|L14456]]
treats cancellation at fixed length and weight on the
positive side, and
[[theory/g0_cycles/L14542_crossings_force_long_odd_gaps/_index|L14542]]
uses crossings on positive rational cycles.
[[theory/g0_cycles/L14701_rational_cycles_of_either_sign/_index|L14701]]
bounds the least magnitude in an individual cycle of either sign.

For negative cycles
[[theory/models_computation/tao_power_rate/L14497_zero_classes_for_cycle_divisors/_index|L14497]]
constructs large families with a common divisor of their
word numerators, and the
[[research/models_computation/tao_power_rate/exact_cycle_denominators|exact denominator calculation]]
studies further cancellation there. Here the sum runs
over every length and every weight meeting the density
condition. The proof keeps the cost of shifting a block
when several sites are counted at one earlier start.

**The search behind "new".** On 2026-12-26 the search covered
the ledger, theory, research, and library for negative cycles,
negative rational returns, total period, sums of least periods,
periodic sites, denominator divisibility, critical density,
$29/40$, and $H_2(a)/a$. It found the comparisons above.
There was no outside priority search.

## Standing

Author-recorded, tier 0. An Astra writer gave the period
bounds in a working argument. Separate Astra readers
examined the shifted sums and gave the direct lower count
independently of the writer and this card's author. They had
worked on related cycle questions. The author read the full
period argument and derived both upper bounds, the passage
to unmarked cycles, and the matching orders for divisibility.
No independent verification record is filed.

**Dependency roles.** The proof uses elementary counting and
Stirling's formula. It derives the
[[../library/lagarias_1990_rational_cycles/theorem_2_1|periodic word formula of Lagarias]]
directly. No estimate on exact denominators or on positive
cycles enters the proof.

## How to verify

In the [[theory/g0_cycles/L15503_total_period_at_high_odd_density/_proof|proof]],
check which end of the shifted block has zero excess.
Hold the shift fixed when counting starts, then sum over
it using the cost of the discarded prefix. The
[[theory/g0_cycles/L15503_total_period_at_high_odd_density/evidence/_index|finite checks]]
test the shifts, the spacing of starts, and the lower count
with shorter returns allowed.

## Roadmap

For $b(C)\le B$ the spacing bound pays for the product of
two denominators. A uniform saving in the number of possible
starts for each gap block could improve the exponent there.
