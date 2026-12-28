---
name: theory/g0_cycles/L15418_cancellation_after_every_prefix_test
desc: |
  At fixed length and weight, a uniform word passing every prefix
  test has the gcd law of a uniform residue up to small weighted
  error. This holds also for primitive words and jointly with the
  bits outside a prescribed interval. The error averages over those bits.
tags: []
sources:
  - "C. M. Hong, Collatz Cycles Cancel at Random, Zenodo 25438736, amplification lemma and weighted inversion."
  - "S. Sharma, A denominator-weighted thermodynamic formalism for the Collatz map, arXiv:2612.19161v1, Theorem 5.3."
id: L15418
statement: |
  Use natural logs, g=log 3, theta=log_2 3, S(x)=x log x-(x-1)log(x-1).
  For positive integers r,K with x=K/r in [1+eta,theta), take a uniform
  binary word of length K with r ones passing theta J_i>i for the number
  J_i of ones in each nonempty prefix of length i. Alternatively keep only
  primitive words (not proper powers). Count distinct words separately.
  Put D=3^r-2^K, C=sum over ones at zero-based positions i of 2^i times
  3^(number of later ones), G=gcd(C,D), H=gcd(U,D) for U uniform mod D,
  M_z(D)=E H^z. Let B be the bits outside any prescribed interval of at
  least rho K positions. For fixed eta,nu>0 and 0<rho<=1 there exist
  c,a>0 such that uniformly in these rows, either law, the interval and
  0<=z<=S(x)/g-nu, the sum over m dividing D and exterior strings e of
  m^z |Pr(G=m,B=e)-Pr(H=m)Pr(B=e)| is O(exp(-c K^a) M_z(D)).
  For the same rows and any d|D the count of all weight-r words with
  d|G, even without the prefix test, is at most K^O(1) exp(r S(x))
  d^(-S(x)/g). [map: shortcut T on negative rational cycles]
status: proved
tier: 0
depends_on: []
created: 2026-12-26T08:16:58Z
updated: 2026-12-26T08:16:58Z
---

# theory/g0_cycles/L15418_cancellation_after_every_prefix_test

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15418_cancellation_after_every_prefix_test/_proof|_proof]]: Delete a suffix for large divisors. For smaller ones, sum the Fourier
bounds over starting residues. Expand the prefix restrictions and
control repeated interior failures in pairs. Invert over divisors
with the full moment weight.

[[theory/g0_cycles/L15418_cancellation_after_every_prefix_test/evidence/_index|evidence/]]: Exact recovery of exterior and gcd counts by inclusion-exclusion
on interior failures. A forced completion tests the limitation
on conditioning.

***

**Requiring every prefix multiplier to exceed one still allows a
weighted random-residue comparison for the cancellation factor.**

## Statement

Use natural logarithms, $g=\log 3$, $\theta=\log_2 3$, and
$S(x)=x\log x-(x-1)\log(x-1)$ for $x>1$.
At length $K$ and weight $r$ write $x=K/r$. Index from zero and set
$$
 C(w)=\sum_{i:w_i=1}2^i3^{\#\{j>i:w_j=1\}},\qquad
 D=3^r-2^K,\qquad G=\gcd(C(w),D).
$$
For fixed $\eta>0$ take $1+\eta\le x<\theta$.
Use equal probabilities on the words with $\theta J_i>i$ for all
$1\le i\le K$, where $J_i$ counts ones in the first $i$ bits.
Alternatively restrict to primitive words, those which are not proper
powers. Distinct surviving rotations count separately.
On odd-denominator rationals these words give the negative fixed
points $-C(w)/D$ of the corresponding iterates of the shortcut map
with branches $z/2$ and $(3z+1)/2$. Their reduced denominator is $D/G$.

Put $H=\gcd(U,D)$ with $U$ uniform modulo $D$, including zero. Then
$$
 M_z(D)=\mathbb E H^z
 =\prod_{p^b\parallel D}
 \left(1+\sum_{i=1}^b\frac{p^{iz}-p^{(i-1)z}}{p^i}\right).
$$
Fix $0<\rho\le1$ and $\nu>0$. Before sampling, choose any interval
of at least $\rho K$ positions. Let $B$ be all bits outside it.
For some $a,c>0$ depending only on $\eta,\rho,\nu$, uniformly over
these choices, both laws, and $0\le z\le S(x)/g-\nu$,
$$
 \sum_{m\mid D}m^z\sum_e
 \left|\Pr(G=m,B=e)-\Pr(H=m)\Pr(B=e)\right|
 \ll e^{-cK^a}M_z(D).                                             \tag{1}
$$
Here $e$ runs through exterior strings. For every $d\mid D$, among
**all** words with these $K,r$ we also have
$$
 \#\{w:d\mid G\}\le K^{O(1)}e^{rS(x)}d^{-S(x)/g}.                 \tag{2}
$$

## What it says

In particular $\mathbb E G^z=M_z(D)(1+O(e^{-cK^a}))$.
One can retain any fixed number of prefix heights at predetermined
times by leaving a longest intervening interval free. Its total
weight follows from the exterior and $r$. The comparison with
$H$ includes all the prime powers in $D$ simultaneously.

## What it does not give

The inner sum in (1) averages the absolute conditional error over $B$.
Take $r=8n$, $K=12n$, and observe the prefix $1^{8n}$. The remaining
$4n$ bits must be zero. This word survives and is primitive. Both
$C=3^{8n}-2^{8n}$ and $D$ are divisible by five, so the conditional
probability of $5\mid G$ is one while $\Pr(5\mid H)=1/5$.
Nor is (1) a relative error estimate for each individual atom.

## What was on file and what is new

[Hong's weighted inversion](https://doi.org/10.5281/zenodo.25438736)
compares gcd laws on unrestricted fixed-weight words, including
primitive words. Its full fractional-moment comparison with an entropy
margin treats $1/2\le r/K<1/\theta$. Here $r/K>1/\theta$ and all
prefixes must pass. The cyclic deletion in
[Sharma's Theorem 5.3](https://arxiv.org/abs/2612.19161v1)
and the [[research/models_computation/tao_power_rate/critical_cycle_counts|short prefix count at critical weight]]
explain (2). The new estimate here is (1).

[[theory/g0_cycles/L14456_critical_products_and_cancellation/_index|L14456]]
gives a limsup for moments on the positive side.
[[theory/g0_cycles/L14507_rational_cycles_with_a_prescribed_numerator/_proof|Lemma 2 of L14507]]
controls individual frequencies. The
[[research/models_computation/tao_power_rate/exact_cycle_denominators|two-period sieve]]
uses one free block to count additional cancellation after imposing
a prescribed divisor. Here an expansion over failures keeps a block
available even though the test runs through the entire word.

**The search behind "new".** On 2026-12-26 the ledger, theory,
research, and library were searched for weighted cancellation,
gcd laws and moments, $M_z(D)$, $G^s$, prefix tests, L14456, Sharma,
and Hong's census. The comparison includes the two cited texts.
There was no wider literature search or claim of priority.

## Standing

Proved at tier 0. An Astra working argument gave the comparison
by expanding the prefix restrictions. Other Astra readers examined
the free block, the conditioning, and the full argument separately
from the writer and the card author. The Astra card author read
the whole working argument and derived (1) and (2), using suffix
deletion for (2). The readings carry no independent verification
tier.

**Dependency roles.** The proof adapts Hong's amplification and
weighted inversion and derives the needed estimates in full. The
card author read the cited passages of Hong and Sharma for the
methods and comparison. Their wider theorems were not checked.
No external cancellation theorem or cycle bound is assumed.

## How to verify

In the [[theory/g0_cycles/L15418_cancellation_after_every_prefix_test/_proof|proof]]
check the term containing every failure before dividing by survival
probability. The [[theory/g0_cycles/L15418_cancellation_after_every_prefix_test/evidence/_index|finite check]]
compares the expansion with direct enumeration, keeping the exterior
and the gcd atom.

## Roadmap

[[theory/g0_cycles/L15419_primitive_pressure_and_critical_selection/_index|L15419]]
uses the relative moment to evaluate the large-denominator part
of the partition sum. The estimate here requires a fixed positive
distance below the entropy threshold.
