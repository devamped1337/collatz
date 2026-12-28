---
name: theory/models_computation/tao_power_rate/L15926_long_blocks_and_odd_cycle_spread
desc: |
  The odd spread exceeds 3.1516 on sufficiently long
  positive integer cycles under the rational Subspace
  Theorem and the prime number theorem. A second
  comparison with a published logarithm bound gives
  3.15108. Neither threshold is effective.
tags: []
sources:
  - "P. Corvaja and U. Zannier, On the length of the continued fraction for values of quotients of power sums (2005), p. 741, finite-place rational Subspace Theorem"
  - "Q. Wu and L. Wang, On the irrationality measure of log 3 (2014), Theorem 1"
id: L15926
statement: |
  On positive odd integers use S(x)=(3x+1)/2^g
  with exponent g=v_2(3x+1). On a cycle of least period P
  write M for its minimum and R for its maximum divided
  by M. Assume the rational Subspace Theorem at infinity,
  two and three for the spread conclusions.
  (a) Using Wu and Wang, Theorem 1, R>3.15108 for all
  sufficiently large P.
  (b) Using the prime number theorem, R>3.1516 for all
  sufficiently large P. With just the prime number theorem,
  for all integers h0,h1,h2 with H=max(|h1|,|h2|) sufficiently
  large, |h0+h1 ln 2+h2 ln 3|>H^(-4.114701).
  [map: odd Syracuse]
status: proved
tier: 0
depends_on: [L13496]
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/models_computation/tao_power_rate/L15926_long_blocks_and_odd_cycle_spread

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15926_long_blocks_and_odd_cycle_spread/_proof|_proof]]: Encode nearby ranks of the lap by one word each.
Bound a weighted fourth moment using both uniqueness
of triple sums and a congruence modulo a power of two.
A two-interval integral supplies the second height bound.

[[theory/models_computation/tao_power_rate/L15926_long_blocks_and_odd_cycle_spread/evidence/_index|evidence/]]: Bound the four Fourier sums by positive integer recursions.
Check the entropy and integral estimates with rational
enclosures for logarithms and radicals.

***

**A long positive integer cycle needs odd sites more
than $3.1516$ apart in ratio under the two inputs of
part (b).**

## Statement

Use $S(x)=(3x+1)/2^{v_2(3x+1)}$ on positive odd
integers. Let $P$ be the least period of a cycle,
$M$ its minimum, $R$ its maximum divided by $M$.
For both spread estimates assume the rational Subspace
Theorem at infinity, two and three.

**(a)** With Wu and Wang, Theorem 1, we have $R>3.15108$
for sufficiently large $P$.

**(b)** With the prime number theorem, we have $R>3.1516$
for sufficiently large $P$. Using just the prime number
theorem we also obtain, for integers $h_0,h_1,h_2$ and
all sufficiently large $H=\max(|h_1|,|h_2|)$,
$$
 |h_0+h_1\ln 2+h_2\ln 3|>H^{-4.114701}.
$$

## What it says

Ordering the odd sites after scaling into one octave
gives a rotation. The orbit of the rotation determines
a small set of possible blocks of digits. A signed sum
of four words fixes an integer residue that is close
to zero. Bounding its probability on whole blocks
forces a higher minimum than the cycle product allows.

## What it does not give

The period cutoffs are ineffective. The proof leaves
shorter cycles and cycles of larger spread open. It
does not address escape.

## What was on file and what is new

[[theory/g0_cycles/L15504_adaptive_slices_for_odd_spread/_index|L15504]]
gives $3.14491$ at every nontrivial period with a prime
estimate and finite exclusion.
[[theory/g0_cycles/L15500_odd_spread_near_four/_index|L15500]]
and [[theory/g0_cycles/L15564_odd_spread_and_repeated_differences/_index|L15564]]
approach four with stronger assumptions on logarithms
or height. Here the two upper exponents for the minimum
are $5.1163151$ and $5.114701$. The longer blocks pay
for the extra bits needed at those heights. The comparison
covered the claim statements for odd spread, repeated
differences and linear forms in the two logarithms.

## Standing

Proved at tier 0, recorded by Plasma AI. The working
note *Longer blocks of phases on positive cycles* uses
*Leading bits on all the ranks of one primitive period*
and *A check of the cycle ranks and a longer Fourier sum*.
The integral comes from *The denominator of the mean gap
on an extra cycle*. A separate GPT-6 Astra source reader
independent of the writers and card author reconstructed
the argument, checked the integral estimates and replayed
the finite block sums. The GPT-6 card author derived
both comparisons, the integral and the moment estimates,
and recomputed the finite bounds. The inputs below were
taken as stated. No verification tier review is claimed.

**Dependency roles.**
[[theory/g0_cycles/L13496_collective_cycle_margin/_index|L13496(a)]]
at tier 1 bounds the number of periodic sites through
$4M$ in both cases. The
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
at the three stated places in dimension two separates
kernel frequencies in both cases. The library records
a checked page-image statement.
[[../library/wu_wang_2014_irrationality_measure_log3/theorem_1|Wu and Wang, Theorem 1]]
at claims checked supplies (a) with coefficients zero,
shortcut period and negative odd period, and slack
$.00001$. In (b) the classical prime number theorem
is used as $\ln\operatorname{lcm}(1,\ldots,m)\sim m$.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15926_long_blocks_and_odd_cycle_spread/_proof|proof]]
check propagation through the five-step return, the
sign of the frequency restriction, and the product
of the four role weights. Check the two integer cases
in the integral proof. Run the
[[theory/models_computation/tao_power_rate/L15926_long_blocks_and_odd_cycle_spread/evidence/_index|finite bounds]]
for all pair symbols.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15926_long_blocks_and_odd_cycle_spread/evidence/main.py
~~~

## Roadmap

Can one make the frequency separation effective for
this two-dimensional family, then join the block
estimate to a finite exclusion?
