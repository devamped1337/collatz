---
name: theory/g0_cycles/L15610_coprime_divisors_at_a_prescribed_ratio
desc: |
  The number of coprime divisor pairs near a prescribed ratio has a
  sharp exponent in probability. Both factors lie in a growing
  logarithmic window. The result leaves open the critical resolution.
tags: []
sources:
  - "P. Dusart, Estimates of some functions over primes without R.H., Theorem 6.10"
  - "K. Ford, B. Green and D. Koukoulopoulos, Equal sums in random sets and the concentration of divisors, arXiv:1908.00378v3, Lemma 2.2"
id: L15610
statement: |
  Use natural logs. For m uniform among the positive integers at most
  X, take positive parameters H,W0 with ln H / ln ln ln X tending to
  infinity, H <= ln X/(4 ln ln ln X), W0 tending to infinity and ln
  W0=o(ln H). Put xi=ln 3-1. For fixed real z and fixed s>0, count
  ordered positive coprime pairs (u,v) with uv dividing m, H/W0 <= ln
  u, ln v <= H and |ln(u/v)-z|<=H^(-s). With probability tending to
  one the count is H^(xi-s+o(1)) for 0<s<xi, and zero for s>xi. The
  lower bound holds for odd squarefree factors. The exponent bounds
  hold with each fixed positive slack. Assume Dusart Theorem 6.10 and
  Ford-Green-Koukoulopoulos Lemma 2.2.
  [map: none, divisor counts]
status: proved
tier: 0
depends_on: []
created: 2026-12-26T19:34:30Z
updated: 2026-12-26T23:10:20Z
---

# theory/g0_cycles/L15610_coprime_divisors_at_a_prescribed_ratio

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15610_coprime_divisors_at_a_prescribed_ratio/_proof|_proof]]: Bound typical small prime support, then produce many signed sums in
a logarithmic random set and transfer the count to prime divisors.

[[theory/g0_cycles/L15610_coprime_divisors_at_a_prescribed_ratio/evidence/_index|evidence/]]: Compare the signed-sum collision and translation formulas with
direct enumeration.

***

**The number of coprime divisor pairs near a prescribed ratio has a
sharp exponent in probability.**

## Statement

Choose $m$ uniformly from the positive integers at most $X$. Use
natural logarithms. Set $\xi=\log3-1$ and let the positive
parameters $H,W_0$ satisfy
$$
\frac{\log H}{\log\log\log X}\longrightarrow\infty,\quad
H\le\frac{\log X}{4\log\log\log X},\quad
W_0\to\infty,\quad \log W_0=o(\log H).
$$
An exponent with $o(1)$ in a probability statement means that each
estimate with fixed positive exponent slack holds with probability
tending to one.

Fix $z\in\mathbb R$ and $s>0$. Count ordered positive integer pairs
with
$$
 \gcd(u,v)=1,\quad uv\mid m,\quad H/W_0\le\log u,\log v\le H,\quad
 |\log(u/v)-z|\le H^{-s}.
$$
With probability tending to one the count is $H^{\xi-s+o(1)}$ for
$0<s<\xi$ and zero for $s>\xi$. For the lower bound the factors may
both be required to be odd and squarefree.

## What it says

The target can be any fixed real number, including zero. A signed
sum records which of two disjoint factors receives each prime.
Distinct coefficient vectors give distinct pairs by unique
factorization.

## What it does not give

The assertion is pointwise in $z$. It does not settle $s=\xi$,
moving targets or counts of all periods of a dynamical system.

## What was on file and what is new

[[theory/g0_cycles/L15562_counting_lengths_of_sparse_mixed_words/_index|L15562]]
counts lengths through divisors in prescribed size intervals. The
question here asks how many disjoint pairs a typical integer admits
near a prescribed logarithmic ratio. The exponent in the classical
closest-divisor problem is already known. The
[[../library/ford_green_koukoulopoulos_2023_equal_sums_in_random_sets/lemma_2_2|Lemma 2.2 of Ford, Green, and Koukoulopoulos]]
comparison concerns occupied intervals. The signed-sum multiplicity
argument is needed as well.

The corpus search on 2026-12-26 covered the lemma ledger, theory,
research and library. Search terms included sparse edits, cycle
multiplicities, denominator cost, divisor ratios and signed sums.
This comparison makes no claim of priority outside the corpus.

## Standing

Author-recorded at tier 0. The Astra author adapted the proof from
the working paper. A separate Astra reader checked the argument in
the paper and its use of prior claims. This was a reading of the
argument, without an independent proof of all inputs. No
verification record is filed.

**Dependency roles.** The two external estimates enter at different
steps. There is no cycle input.

Use
[[../library/dusart_2010_estimates_some_functions_over_primes_without_r_h/theorem_6_10|Dusart’s Theorem 6.10 on prime reciprocals]]
for the reciprocal sum in the upper estimate. Use
[[../library/ford_green_koukoulopoulos_2023_equal_sums_in_random_sets/lemma_2_2|Lemma 2.2 of Ford, Green, and Koukoulopoulos]]
for a single transfer of the lower event on the entire index set.
The two statements are used as inputs. No proof of the cited
analytic estimates is asserted here.

## How to verify

Read
[[theory/g0_cycles/L15610_coprime_divisors_at_a_prescribed_ratio/_proof|the proof]].
Check the conditioning in the collision estimate, the fresh
intervals in the repeated trials and the combined rounding error
after transfer. See the
[[theory/g0_cycles/L15610_coprime_divisors_at_a_prescribed_ratio/evidence/_index|finite checks]]
for the command and coverage.

## Roadmap

The odd squarefree choice permits the factor of two needed for
[[theory/g0_cycles/L15613_alternating_edits_and_cycle_counts/_index|the alternating construction]].
The borderline exponent remains open.
