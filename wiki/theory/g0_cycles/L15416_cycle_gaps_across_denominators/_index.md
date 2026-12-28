---
name: theory/g0_cycles/L15416_cycle_gaps_across_denominators
desc: |
  Count signed rational cycles with a prescribed minimum
  logarithmic gap, pooling reduced denominators. One bound
  is elementary. Two conditional estimates save a power in
  the denominator range for cycles of sufficiently large period.
tags: []
sources: []
id: L15416
statement: |
  On rationals of odd denominator let T(x) be x/2 or (3x+1)/2
  by parity of the reduced numerator. Count each nonzero cycle C
  once. Write n for its least period, k for its number of odd
  departures in that period, b for its reduced denominator and
  Delta=|n ln 2-k ln 3|. Let B>=2, 0<r<=1.
  (a) The number with b<=B and Delta>=r is
  O(B^2.95 r^(-.85)+B^1.5 r^(-.95)).
  (b) Take (sigma,tau)=(.9433,.961) under the composite Weil
  bound W of L15414, or (.93523,.967) under its scalar Hecke
  norm hypothesis H for all powers P of two and Q>=3 of three.
  For R>=1 and 0<=s<2sigma, the sum of b^(-s) over cycles with
  b<=B, n>=R and Delta>=r is
  O_s(B^(2sigma-s) r^(-tau)+B^(2-s) ln(2B)/R).
  The second term can be omitted on the union of negative cycles
  and cycles with Delta<=2.
  [map: shortcut T on rationals]
status: proved
tier: 0
depends_on: [L15414, L15415]
created: 2026-12-26T08:11:36Z
updated: 2026-12-26T08:11:36Z
---

# theory/g0_cycles/L15416_cycle_gaps_across_denominators

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15416_cycle_gaps_across_denominators/_proof|_proof]]: Recur on the absolute value of a periodic site and sum
reciprocal contributions. Long positive runs pay through
their first site. The other cycles have many low visits.

[[theory/g0_cycles/L15416_cycle_gaps_across_denominators/evidence/_index|evidence/]]: Test the signed product, injectivity on periodic sites, and
the partition into long runs or many low visits on actual
cycles generated from words.

***

**A lower bound on the absolute logarithmic gap limits the number
of rational cycles across a whole range of denominators.**

## Statement

On rationals of odd denominator use $T(x)=x/2$ for even reduced
numerator and $T(x)=(3x+1)/2$ for odd reduced numerator. Count
each nonzero cycle $C$ once up to rotation. Let $n$ be its least
period, $k$ the number of odd departures in that period, and $b$
the common reduced denominator. Put
$$
 \Delta=|n\ln2-k\ln3|.
$$
Take $B\ge2$ and $0<r\le1$.

**(a)** At both signs together, with no period restriction,
$$
 \#\{C:b\le B,\ \Delta\ge r\}
 \ll B^{2.95}r^{-0.85}+B^{1.5}r^{-0.95}.
$$

**(b)** Use either of the following pairs with the indicated
hypothesis from [[theory/g0_cycles/L15414_fractions_at_two_moduli/_index|L15414]].
$$
 \begin{array}{c|cc}
 \text{hypothesis}&\sigma&\tau\\ \hline
 \text{W, composite Weil bound}&0.9433&0.961\\
 \text{H, scalar Hecke norm bound}&0.93523&0.967
 \end{array}
$$
H is required for all powers $P$ of two and $Q\ge3$ of three.
For $R\ge1$ and $0\le s<2\sigma$,
$$
 \sum_{\substack{C:\ b\le B,\ n\ge R\\ \Delta\ge r}} b^{-s}
 \ll_s B^{2\sigma-s}r^{-\tau}
       +B^{2-s}\frac{\ln(2B)}{R}.
$$
On the union of negative cycles and cycles of gap at most two
the first term alone suffices.

## What it says

Multiplying each site by $b$ gives the integer rule with odd
branch $(3x+b)/2$ on sites coprime to $b$. Conversely dividing
such a cycle by the odd $b$ gives the rational cycle. Different
cycles with the same pair $(n,k)$ all count. The second term
in (b) pays for positive cycles that repeatedly
visit a fixed bounded interval. A long run above that interval
allows the first term to cover the cycle.

## What it does not give

These bounds allow infinitely many cycles at a fixed denominator
as $\Delta$ tends to zero. They neither decide a particular
period nor give a bound for the total period of all cycles.

## What was on file and what is new

[[theory/g0_cycles/L14701_rational_cycles_of_either_sign/_index|L14701(a) gives the signed product identity]]
and bounds the minimum using the gap.
[[theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/_index|L13628 treats the collective gap of positive integer cycles]].
In [Hong, *How Many Least Periods Can Collatz Cycles Have?*](https://doi.org/10.5281/zenodo.25438707),
the theorem in “Gaps and periodic points” pools denominators
through $B$ for **positive critical** cycles with
$k=\lfloor n\log_3 2\rfloor$. Its gap count has powers
$B^{2h}r^{-h}$ with a further logarithmic saving, where
$h=H_2(\log_3 2)$ is the binary entropy. Here (b) lowers
the exponent of $B$ in the first term at the expense of a
larger exponent of $1/r$. All odd counts and both signs enter.

**The search behind "new".** On 2026-12-26 the ledger
`wiki/lemmas.md`, theory, research, and the library were searched
for rational cycles, cycle gaps, logarithmic gaps, gap counts,
least periods, reduced denominators, and $B^{2.95}$. The
comparisons above include a separate reading of Hong's text.
No general literature search was made.

## Standing

Author-recorded, tier 0. An Astra writer supplied the gap
estimates. Separate Astra readers examined the weighted argument
and the elementary application independently of that writer
and this card's Astra author. The author read both proofs, derived
the recursion and summations, and read the comparison theorem
and argument in Hong's text. No independent verification record
is filed.

**Dependency roles.** [[theory/g0_cycles/L15415_multipliers_in_rational_intervals/_index|L15415 at tier 0 gives the count of starts above a multiplier floor]].
Part (a) uses its two elementary bounds. Part (b) uses its
respective full-range bounds with the analytic hypotheses
defined in [[theory/g0_cycles/L15414_fractions_at_two_moduli/_index|L15414]]. The signed product formula
and the conversion from sites to cycles are proved here.
Hong's theorem is a comparison only.

## How to verify

In the [proof](_proof.md) check the bound on the multiplicative
corrections over several laps, the decrease in height for
irregular sites, and the treatment of low positive visits.
The [finite checks](evidence/_index.md) use actual cycles of
both signs to test the counting steps.

## Roadmap

[[theory/g0_cycles/L15417_periods_and_reduced_odd_frequencies/_index|L15417 uses the gap counts outside a thin strip of period and odd-count pairs]].
The gap cutoff leaves small linear forms to be counted separately.
