---
name: theory/models_computation/tao_power_rate/L16056_common_frequencies_of_length_bits
desc: |
  A common set of time frequencies captures binary length
  increments from every positive start. On neighbors this
  bounds the discarded lag-two sum in first absolute moment.
  The sum on the retained frequencies is unevaluated.
tags: []
sources: []
id: L16056
statement: |
  Use binary logs, theta=log 3, gamma=1-theta/2,
  h=H_2(1/theta) with H_2 binary entropy, R(y)=3y+2^v_2(y),
  L_i(y)=floor(log R^i(y)), b_i(y)=2+L_i(y)-L_(i+1)(y).
  Write H=ceil(log M) and hat v(k)=M^(-1) sum_(0<=i<M)
  v_i exp(-2 pi sqrt(-1) ik/M). For every integer M>=3
  there is a set Omega_M of bins mod M obtainable by finite
  search of size O(M^(h/(2+2h)) H^50) such that for every
  positive integer y and integer r>=0, v_i=b_(r+i)(y)
  has sum_(k outside Omega_M) abs(hat v(k))^2=O(1/H).
  Allowing the set to depend on y,r, size O(H^50)
  gives error O(1/log H). Take x uniform on integers in
  [X,2X), N=floor((log X)/gamma), r=floor((log X)/8),
  M=N-r, V_i=b_(r+i)(x)-b_(r+i)(x+1). As X grows,
  E abs(sum_(0<=i<M-2) V_i V_(i+2) - M sum_(k in Omega_M)
  cos(4 pi k/M) abs(hat V(k))^2)=O(sqrt N/log N).
  All implied constants are absolute.
  [map: shortcut T and odd-return map R]
status: proved
tier: 0
depends_on: [L14150, L15410, L15441]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16056_common_frequencies_of_length_bits

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16056_common_frequencies_of_length_bits/_proof|_proof]]: Cover the cycle slopes using the logarithmic gap and
rational spacing. Approximate a perturbed rotation on
the distinct part and expand a periodic correction on a lap.

[[theory/models_computation/tao_power_rate/L16056_common_frequencies_of_length_bits/evidence/_index|evidence/]]: Compare counted shortcut steps with the odd-return lift.
Recover the circular lag-two sum using integer polynomials
evaluated at roots of unity.

***

**A single short list of Fourier bins works for every start
and every starting date at the same observation length.**

## Statement

Use binary logs and put
$\theta=\log 3$, $\gamma=1-\theta/2$, $h=H_2(1/\theta)$,
where $H_2(p)=-p\log p-(1-p)\log(1-p)$.
For positive integers $y$ define
$$
 R(y)=3y+2^{v_2(y)},\qquad L_i(y)=\lfloor\log R^i(y)\rfloor,
 \qquad b_i(y)=2+L_i(y)-L_{i+1}(y).
$$
Here $v_2$ is the exponent of two. For integer $M\ge3$
take $H=\lceil\log M\rceil$ and
$$
 \widehat v(k)=M^{-1}\sum_{i=0}^{M-1} v_i e(-ik/M),
 \qquad e(t)=\exp(2\pi\mathrm i t).
$$
There is a set $\Omega_M$ of residues modulo $M$ obtainable
by finite search such that
$$
 |\Omega_M|\ll M^{h/(2+2h)}H^{50},\qquad
 \sum_{k\notin\Omega_M}|\widehat v(k)|^2\ll H^{-1}
 \quad\text{for } v_i=b_{r+i}(y)                         \tag{1}
$$
uniformly in $y$ and integer $r\ge0$. For a set allowed to
depend on $y,r$, size $O(H^{50})$ gives squared error
$O(1/\log H)$.

Now sample an integer $x$ uniformly from $[X,2X)$, and put
$$
 N=\lfloor(\log X)/\gamma\rfloor,\qquad
 r=\lfloor(\log X)/8\rfloor,\qquad M=N-r,\qquad
 V_i=b_{r+i}(x)-b_{r+i}(x+1).
$$
As $X\to\infty$, the common set in (1) gives
$$
 \mathbb E\left|
 \sum_{i=0}^{M-3}V_i V_{i+2}
 {}- M\sum_{k\in\Omega_M}\cos(4\pi k/M)|\widehat V(k)|^2
 \right|\ll\frac{\sqrt N}{\log N}.                       \tag{2}
$$
All implied constants are absolute.

## What it says

To obtain a mean lag-two sum of order $o(\sqrt N)$ it is
necessary and sufficient that the retained signed combination
of expected squared coefficients, without the factor $M$, be
$o(N^{-1/2})$. The complement costs less than the target
scale even when the absolute error is taken before averaging.

## What it does not give

The list includes the constant bin. Its contribution and those
of the other retained bins could be significant. The finite
search need not be practical. No classification of positive
cycles is assumed.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15487_differences_of_neighboring_binary_lengths/_index|L15487]]
studies phases of individual length increments after ordering
neighbors by count. Here the variable transformed is the date
along an entire row, and the estimate is uniform before
averaging the starts.

**The search behind "new".** The comparison covers the
ledger, the local theory of length increments and cycle
counts, research pages, and library cards for length bits,
length differences, signed lag, and time frequencies. It
makes no outside priority claim.

## Standing

Proved, tier 0. Working notes supplied the cycle grouping
and the projection argument. The card author (GPT-6) derived
the estimates here, including a search bound from the least
odd site, and used the following inputs at their stated scope.
No independent verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L15410_oriented_splits_and_lifetimes/_index|L15410]]
gives the fair survival estimate at shift one.
[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]]
bounds visits to small states on a distinct segment.
[[theory/g0_cycles/L15441_cycle_counts_by_logarithmic_gap/_index|L15441(a)]]
bounds the number of cycles above a gap cutoff. Only the
elementary entropy bounds of the last two inputs are used.
The proof takes these results from their statements.

## How to verify

In the [proof](_proof.md) distinguish the slope of a lap
from its total excess. Check the normalization for a truncated
period and the multiplication by the survival probability.
The [[theory/models_computation/tao_power_rate/L16056_common_frequencies_of_length_bits/evidence/_index|finite checks]]
compare the lift with shortcut steps and the circular
products with exact Fourier calculations.

## Roadmap

The reduction leaves the signed sum on $\Omega_M$ to estimate.
