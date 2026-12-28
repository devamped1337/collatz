---
name: theory/g0_cycles/L15504_adaptive_slices_for_odd_spread
desc: |
  The largest odd site of any nontrivial positive integer
  cycle exceeds 3.14491 times the least. This uses an explicit
  prime estimate, a finite cycle exclusion, and two subset
  sizes chosen from the distances between words. Wider cycles
  remain possible.
tags: []
sources:
- "Pierre Dusart, Estimates of some functions over primes without R.H., arXiv:1002.0442 (2010), Proposition 5.1"
id: L15504
statement: |
  Assume sum_{p prime <= y} ln p < (1+1/36260)y for every real
  y>0. Use T(2z)=z, T(2z+1)=3z+2 on positive integers.
  Using also the finite exclusion L13714(c1), every cycle
  other than {1,2} has largest odd site X and smallest odd
  site m satisfying X>3.14491m. Under the prime bound alone,
  for integers A and K>=1, |A ln 2-K ln 3|>2^(-5040)K^(-4.12),
  with 2^(-512) in place of 2^(-5040) for K>=2^(2^24).
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13496, L13714, L14542, L15438, L15485, L15499]
created: 2026-12-26T09:47:52Z
updated: 2026-12-26T09:52:10Z
---

# theory/g0_cycles/L15504_adaptive_slices_for_odd_spread

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15504_adaptive_slices_for_odd_spread/_proof|_proof]]: The integer period and its odd count are coprime in
the required range. Apply the rank construction with
a new phase cutoff, then compare the two word bounds
starting at the end of the finite exclusion.

[[theory/g0_cycles/L15504_adaptive_slices_for_odd_spread/code|code]]: Choose two complementary subset sizes after fixing the
distances between words. Both entropy estimates then
have small gradients at the same pair of distances.

[[theory/g0_cycles/L15504_adaptive_slices_for_odd_spread/evidence/_index|evidence/]]: Compute upper bounds for the logarithms of least common
multiples through 64 million. Check the cubic factors,
two entropy estimates, and cycle inequalities.

[[theory/g0_cycles/L15504_adaptive_slices_for_odd_spread/height|height]]: Three cubic factors give a two-sided logarithm estimate
with exponent 4.12 and explicit constants. An integer
sieve bounds the denominator through 64 million.

***

**Every nontrivial positive integer cycle has odd spread
above $3.14491$** under the prime bound and finite exclusion
below.

## Statement

Assume that for every $y>0$,
$$
           \vartheta(y)=\sum_{p\le y,\ p\ \mathrm{prime}}\ln p
                         <(1+1/36260)y .
$$
On the positive integers use $T(2z)=z$, $T(2z+1)=3z+2$.
For any cycle other than $\{1,2\}$, let $m$ and $X$ be
the smallest and largest odd sites. Using L13714(c1) for
the finite range, we have
$$
                            X>3.14491m .
$$
The logarithm estimate proved under the prime bound alone
is, for integers $A$ and $K\ge1$,
$$
               |A\ln2-K\ln3|>2^{-5040}K^{-4.12}.
$$
For $K\ge2^{2^{24}}$ the right side improves to
$2^{-512}K^{-4.12}$.

## What it says

The number $K$ of odd sites in a least period can be
arbitrary. The finite exclusion covers $2\le K\le2^{2^{24}}$.
Above that range the logarithm estimate gives
$3m<2^{512}K^{5.12}$. This controls the length of the word
needed to recover a sum of three normalized sites.

The word estimate first fixes how many single bits and
marked pairs differ. It splits the single bits into two
blocks. On the first block it counts positions omitted
from a support, and on the second it counts positions
included. Choosing the common density from the two observed
distances bounds both entropy costs at once.

## What it does not give

The spread assertion concerns integer cycles. It gives no
corresponding rational denominator range, no frequency
of visits above the threshold, and no exclusion of wider
cycles or escaping trajectories.

## What was on file and what is new

[[theory/g0_cycles/L15499_fixed_distance_bounds_for_odd_spread/_index|L15499]]
gives $3.139$ for every period, including rational cycles
of small reduced denominator, under a weaker prime bound.
Here the two blocks and a sharper height estimate give
the larger integer ratio. The conditional approach to four
in [[theory/g0_cycles/L15500_odd_spread_near_four/_index|L15500]]
uses a different logarithm hypothesis and does not specify
a first period.

For the logarithms,
[[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700(a)]]
gives exponent $79/19$ and constant $2^{-53}$ at all $K$.
The exponent $4.12$ already occurs with an unspecified
constant, as noted in the
[[../library/wu_wang_2014_irrationality_measure_log3/theorem_1|library comparison with Wu and Wang's Theorem 1]].
Here the constants and the crossover to the second bound
are explicit. The two extra cubic factors preserve the
integral denominators.

**The search behind "new".** On 2026-12-26 a search of
the ledger, theory, research, and library for odd spread,
largest odd site, $X/m$, $3.139$, $3.1449$, complementary
slices, and $4.12093$ found no duplicate of the integer
bound. The logarithm comparison also uses the results
listed in L14700. No external priority search was made.

## Standing

Author-recorded, tier 0. Astra mathematical writers developed
the complementary slices, the dependence on both distances,
and the three-cubic integral in working texts. Separate
Astra readers, independent of the respective writers and
the card author, checked the integer application and the
two ranges of the integral argument. A further Astra reader,
independent of the writers and the card author, checked
the integer proof and both logarithm bounds on the card
and ran the full evidence. The Astra card author read those
arguments, derived the word and logarithm bounds and
their application here, and recomputed the sieve and
numerical bounds. The prime estimate and the finite
cycle certificates are taken as stated. No independent
verification record is filed.

**Dependency roles.**

* [[theory/g0_cycles/L13714_full_window_all_alphabet_spread_and_binary_sixfold_eightfold_exclusions/_index|L13714(c1)]]
  at tier 0 supplies the exclusion at ratio $3.83525$
  through $2^{2^{24}}$ odd sites.
* [[theory/g0_cycles/L14542_crossings_force_long_odd_gaps/_index|L14542]]
  at tier 0 gives coprimality of the least period and odd
  count at reduced denominator one.
* [[theory/g0_cycles/L13496_collective_cycle_margin/_index|L13496(a)]]
  at tier 1 bounds the number of periodic sites below
  $6m$, without a verification floor on the minimum.
* [[theory/g0_cycles/L15485_all_period_odd_spread_above_three/_index|L15485]]
  at tier 0 supplies the rank argument for triple sums.
  The phase and visit checks are given here.
* [[theory/g0_cycles/L15438_odd_cycle_visits_above_three/_index|L15438]]
  at tier 0 supplies only the finite subset polynomial
  identities for the two blocks.
* [[theory/g0_cycles/L15499_fixed_distance_bounds_for_odd_spread/_index|L15499]]
  at tier 0 supplies the weighted deletion and signed
  difference arguments, adapted here through $P\le0.14n$.
  Its real polynomial bound is used only in the all-$K$
  logarithm estimate.
* [[../library/dusart_2010_estimates_some_functions_over_primes_without_r_h/proposition_5_1|Dusart, Proposition 5.1]]
  supplies the stated prime hypothesis in both logarithm
  estimates, applied at $h^{1/a}$ for prime powers through
  $h\ge64\,000\,000$. The cycle proof uses only the
  large-$K$ estimate. The library records **claims checked**.
  The card author read the result page and did not verify
  the published proof.

## How to verify

In the [height estimate](height.md) check the divisibility
after scaling, both rounding directions, and both integer
cases. In the [word estimate](code.md) check the wider
range of paired letters, the single linear factor across
the two blocks, and the minority entropy before revealing
a word. In the [cycle proof](_proof.md) check the offset
span and the margins at the cutoff. Run the full
[finite checks](evidence/_index.md) for the sieve.

## Roadmap

The two cost estimates constrain the number of active
positions. A further increase in the cutoff would require
enough savings in both estimates, or a shorter window
recovering the terminal sums.
