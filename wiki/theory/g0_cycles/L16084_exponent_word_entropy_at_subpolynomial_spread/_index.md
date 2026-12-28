---
name: theory/g0_cycles/L16084_exponent_word_entropy_at_subpolynomial_spread
desc: |
  On positive integer cycles of subpolynomial odd spread,
  a cubic ceiling on the minimum in the reduced period
  forces at least 4 log_2(3)/9 bits per gap in the limit
  through three quarters of log_3 of the full odd period.
  The bound uses fixed-dimensional separation.
tags: []
sources:
  - "Pietro Corvaja and Umberto Zannier, On the length of the continued fraction for values of quotients of power sums, JTNB 17 (2005), p. 741, rational Subspace Theorem"
id: L16084
statement: |
  Assume the finite-place rational Subspace Theorem as
  stated by Corvaja and Zannier (2005, p. 741). For positive odd
  integers write e(x)=v_2(3x+1), F(x)=(3x+1)/2^e(x).
  Consider any sequence of F-cycles of least periods K tending
  to infinity. Let m,X be the minimum and maximum, A the sum
  of e(x) on the cycle, and P=K/gcd(A,K). Assume X/m=K^o(1)
  and m<=P^(3+o(1)). From a uniform site take the word of l
  consecutive values of e, with binary Shannon entropy H_l.
  (a) liminf min_{1<=l<=(3/4)log_3 K} H_l/l >= 4 log_2(3)/9.
  (b) On any subsequence with log_K m tending to b, put
  t=min(1,(4-b)/2). For each fixed integer k>=1 let
  d=min(1/k,(1+(1-1/k)(1-t))/(k+1)), l=ceil((log_3 m)/(k+1)).
  For each fixed rho>0, every set of l-words of probability
  at least rho has size at least K^(d-o(1)).
  In particular liminf H_l/log_2 K >= d on that subsequence.
  [map: odd Syracuse]
status: proved
tier: 0
depends_on: [L13712, L15528]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g0_cycles/L16084_exponent_word_entropy_at_subpolynomial_spread

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L16084_exponent_word_entropy_at_subpolynomial_spread/_proof|_proof]]: Select separated occurrences of a set of words, then
project differences of integer carries. A matching in
the reduced ranks and a degree count for two lists give
the word bound at two lengths bracketing the target.

[[theory/g0_cycles/L16084_exponent_word_entropy_at_subpolynomial_spread/evidence/_index|evidence/]]: Check modular carries on positive odd paths, the two
estimates for pairs of graph edges, and concavity of
word entropy by exact integer products.

***

**Under a cubic height bound in the reduced period,
exponent words have a uniform lower entropy rate up to
a logarithmic length in the full odd period.**

## Statement

Assume the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
as stated by Corvaja and Zannier. On positive odd integers put
$e(x)=v_2(3x+1)$ and $F(x)=(3x+1)/2^{e(x)}$.
Use binary logarithms unless the base is indicated.

Consider any sequence of cycles of $F$ of least periods
$K\to\infty$. Let $m,X$ be the minimum and maximum,
$A$ the sum of $e(x)$ over a lap, and $P=K/\gcd(A,K)$.
Suppose
$$
 X/m=K^{o(1)},\qquad m\le P^{3+o(1)} .
$$
Start uniformly on the cycle and read $\ell$ consecutive
values of $e$. Write $H_\ell$ for the Shannon entropy
in bits of this word.

**(a)** The entropy satisfies
$$
 \liminf\ \min_{1\le\ell\le(3/4)\log_3 K}\frac{H_\ell}{\ell}
 \ \ge\ \frac{4\log 3}{9}.
$$

**(b)** On a subsequence with $\log_K m\to\beta$, put
$\tau=\min(1,(4-\beta)/2)$. Fix an integer $k\ge1$ and set
$$
 d_k=\min\left(\frac1k,\frac{1+(1-1/k)(1-\tau)}{k+1}\right),
 \qquad \ell=\left\lceil\frac{\log_3 m}{k+1}\right\rceil .
$$
For every fixed $\rho>0$, any set of $\ell$-words with
probability at least $\rho$ has size at least
$K^{d_k-o(1)}$. In particular
$\liminf H_\ell/\log K\ge d_k$ on that subsequence.

## What it says

Part (b) bounds the number of different words needed
to cover any fixed positive fraction of the starts.
Part (a) uses two of these lengths. The minimum and
maximum may have a growing ratio, and the fraction of
starts is measured among all $K$ sites even when $P<K$.

## What it does not give

The cubic ceiling is a hypothesis. No estimate for
linear forms in logarithms is asserted here. The
thresholds are ineffective. The argument neither
produces nontrivial cycles nor excludes cycles with
large word entropy.

## What was on file and what is new

[[theory/g0_cycles/L15529_minimum_growth_at_bounded_odd_spread/_index|L15529]]
uses projections of signed differences and entropy to
bound the minimum at fixed spreads through $4.74$.
Here the selected pieces test arbitrary word sets of
positive probability. Equal ranks are eliminated on
pairs agreeing on one list of pieces. For different
ranks a matching permits one representative per rank
in the exponential estimate. These steps allow the
spread to be subpolynomial and the conclusion to
concern the exponent words themselves.

**The search behind "new".** The comparison covered
the ledger, theory, research, and library cards for
word entropy, subpolynomial spread, exponent words,
and repeated differences. It compares the indicated
claims. No literature priority search was made.

## Standing

Author-recorded, tier 0. A working argument supplied
the two lists and the interpolation. The GPT-6 card
author read the argument and derived the proof, using
a matching to apply the result on single labels.
No independent verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.**
[[theory/g0_cycles/L13712_coupled_ternary_binary_cycle_counts_and_all_alphabet_spread_bounds/_index|L13712]]
supplies Lemma 2 of its proof for the omitted pieces
in Section 3. Its input is the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|rational Subspace Theorem on printed page 741 of Corvaja and Zannier (2005)]],
held at read status **claims checked**. The places
are infinity, two, and three, with dimension $d+1$
for a fixed positive number $d$ of omitted pieces.
[[theory/g0_cycles/L15528_signed_differences_of_exponential_labels/_index|L15528]]
bounds nonzero differences of perturbed exponential
labels in Section 2 for $\beta>2$. These inputs were
taken as stated.

## How to verify

In the [proof](_proof.md), check the loss from fixing
the separating gaps, the distinct-rank matching, and
the two different product bounds for separation.
Then check the degree classes in the pair count and
the two lengths in the interpolation. Run the
[finite checks](evidence/_index.md) for the carry
identity, pair count, and entropy inequalities.

## Roadmap

A bound through longer words would need more information
about the distribution of signed differences. The
present argument gives no unconditional cubic ceiling.
