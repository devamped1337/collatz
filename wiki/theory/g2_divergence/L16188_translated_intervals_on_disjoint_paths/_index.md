---
name: theory/g2_divergence/L16188_translated_intervals_on_disjoint_paths
desc: |
  Four parity blocks suffice to count starts whose multiplier
  stays above a polynomial cutoff, even on merging paths.
  A first contraction argument then bounds visits by disjoint
  paths in every translated interval.
tags: []
sources: []
id: L16188
statement: |
  Use T(2v)=v, T(2v+1)=3v+2 on positive integers. Write x_i=T^i x,
  J_t(x)=# of odd x_i for 0<=i<t, alpha=0.94045.
  (a) For every integer n>=1, any interval of 2^n consecutive
  positive integers has O(2^(alpha n)) starts x satisfying
  3^J_t(x)/2^t>=n^(-12) at every integer 0<=t<=4 floor(n/3).
  (b) For every set D of positive integers with T(D) contained in D
  and T injective on D, every interval I of X>=1 consecutive
  positive integers satisfies |I intersect D|=O(X^alpha).
  (c) If x_i tends to infinity, let y_j be its successive odd
  sites indexed from zero. For integers k,t>=0 each of
  max_(0<=i<=t) x_(k+i) and max_(0<=j<=t) y_(k+j) is at least
  a constant times (1+t)^(1/alpha). All constants are absolute.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T11:49:20Z
updated: 2026-12-27T11:55:10Z
---

# theory/g2_divergence/L16188_translated_intervals_on_disjoint_paths

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L16188_translated_intervals_on_disjoint_paths/_proof|_proof]]: Count parity words by four observations. Two-coordinate separation
bounds the missing symbol, and separate weights on the two sides of
each block minimum control the cost of completion. Compress the starts
failing the local test by their first contracting iterate.

[[theory/g2_divergence/L16188_translated_intervals_on_disjoint_paths/evidence/_index|evidence/]]: Check variable parity weights, the packing exponent and entropy.

***

**In any interval of $2^n$ consecutive starts, only
$O(2^{0.94045n})$ can keep their multiplier above the cutoff
through four blocks. The paths may merge.**

## Statement

On positive integers let $T(2v)=v$, $T(2v+1)=3v+2$, $x_i=T^i x$,
$J_t(x)=\#\{0\le i<t:x_i\text{ odd}\}$ and $\alpha=0.94045$.
The constants below are absolute.

**(a) Local test.** For every integer $n\ge1$ and interval $I$
of $2^n$ consecutive positive integers,
$$
 \#\left\{x\in I:
 \min_{0\le t\le4\lfloor n/3\rfloor}\frac{3^{J_t(x)}}{2^t}
 \ge n^{-12}\right\}\ll 2^{\alpha n}.
$$

**(b) Disjoint paths.** Suppose $D$ is a set of positive integers
with $T(D)\subseteq D$ and $T$ injective on $D$. For every
interval $I$ of $X\ge1$ consecutive positive integers,
$$
 |I\cap D|\ll X^\alpha.
$$
This includes any union of pairwise vertex-disjoint escaping
paths and cycles, including the cycle through one.

**(c) Maxima.** If $x_i\to\infty$, index its odd sites $y_j$
from zero. For all integers $k,t\ge0$,
$$
 \min\left\{\max_{0\le i\le t}x_{k+i},
            \max_{0\le j\le t}y_{k+j}\right\}
 \gg (1+t)^{1/\alpha}.
$$

## What it says

The interval may start arbitrarily far above zero. Put
$\kappa=1/\log_2 3$ and let $h$ be the binary entropy of
$\kappa$ in bits. Since $1/\alpha>2000/1881>1/h$, the maximum
on either clock grows faster than $t^{1/h}$ times any fixed
power of $\log t$.

## What it does not give

The maximum may occur before the last date. Part (a) alone
does not bound how many paths share a late image. Part (b)
uses injectivity when the multiplier first falls below the
cutoff.

## What was on file and what is new

[[theory/g2_divergence/L15440_weighted_projections_of_parity_windows/_index|L15440]]
already gives a stronger packing exponent below $0.905947$
using the rational Subspace Theorem. Its multiplier estimate
runs to a fixed multiple of $n$. Here (a) uses the specific
short horizon $4\lfloor n/3\rfloor$ and the proof includes
its own two-coordinate separation argument.
[[theory/spine_potential/L13531_two_parity_windows_half_floor/_index|L13531(a)]]
supplies the position-dependent correlation estimate in squared
form. The proof below derives it again to vary the weights on
opposite sides of each block minimum.

## Standing

Proved, tier 0. The working notes on four parity blocks on open
paths give the local estimate and its conversion to (b) and (c).
A GPT-6.3 Astra reader independent of the source and card writers
examined the source argument, including translation, separation
and the optimization, taking finite arithmetic checks as given.
This reading covers the source only. The [proof](_proof.md)
includes the auxiliary polynomial argument and uses no prior
claim as a premise.

## How to verify

Check the omitted block estimate for a difference of two
differences, then the first failure recursion. From the
repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L16188_translated_intervals_on_disjoint_paths/evidence/main.py
~~~

The [finite checks](evidence/_index.md) compare weighted pairs
through seven bits and bound the logarithms in the entropy
and tilt calculations. They do not give an effective starting
scale for separation.

## Roadmap

The local test also applies to points of positive variation in
[[theory/g2_divergence/L16189_sum_over_initial_rays/_index|L16189]].
To prove [[theory/spine_potential/L529_no_divergent_orbit/_index|L529]]
one would still need to exclude a path with sparse visits and
large maxima.
