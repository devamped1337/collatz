---
name: theory/models_computation/tao_power_rate/L15936_copying_dates_at_the_least_minimizer
desc: |
  At the least escape minimizing corrected size, bound the
  number of copying dates with appreciable probability of a
  smaller visitor. The bound uses partitions into rotation
  words on all tied paths and keeps the visitor deadline.
tags: []
sources: []
id: L15936
statement: |
  Take T(2v)=v and T(2v+1)=3v+2 on positive integers.
  Assume an escape exists. Put theta=log_2 3, alpha=1/theta,
  J_i(x) the odd count in the first i departures, G_i=3^J_i/2^i,
  H_i=log_2 G_i. Let P be the finite set of escapes minimizing
  lim_i T^i(x)/G_i(x) among escapes and a=min P.
  For integer N>=2 let R_p be the fewest pieces partitioning
  the first N departure bits of p into words with bits
  floor(u+(i+1)alpha)-floor(u+i alpha) starting at i=0
  and a separate phase 0<=u<1 per piece. Put R=sum_(p in P) R_p.
  Fix C,epsilon>0. At 1<=k<=N/2 copy the first k bits of a.
  Set L=floor(H_k(a)/2), B=ceil((L+1)/theta). Append m>=1
  independent bits of bias alpha conditioned on theta J'_i-i>=0
  throughout, J'_i counting ones in the first i appended bits.
  Optionally pin the final gain theta J'_m-m to an attainable
  value in [0,C sqrt(m)]. A word is bad if some x>a realizing
  all k+m bits with x=a mod 2^k 3^B has T^(k+m)x=T^t w for
  integers 1<=w<x and 0<=t<=k+m+L. The number D(N) of dates k
  where the supremum of bad probabilities over these lengths and
  laws exceeds epsilon is O_(P,C,epsilon)(R_a sqrt(R)).
  This uses L328 for general N, dispensable when N=q-1 for a
  convergent denominator q of alpha. Thus R=o(N^(2/3)) suffices
  for D(N)=o(N) along the same horizons. [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L328, L14065, L14069]
created: 2026-12-27T07:43:02Z
updated: 2026-12-27T07:43:02Z
---

# theory/models_computation/tao_power_rate/L15936_copying_dates_at_the_least_minimizer

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15936_copying_dates_at_the_least_minimizer/_proof|_proof]]: Fix one lag on each pair of high intervals, then align the
two rotation partitions. Bound low pieces by parity coding
and count high excursions by their initial climbs.

[[theory/models_computation/tao_power_rate/L15936_copying_dates_at_the_least_minimizer/evidence/_index|evidence/]]: Compare phase cuts to exact subword discrepancies, test
the parity bijection and disjoint climb counts, and align
two actual paths with both signs of the lag.

***

**The count concerns one specified minimizing path. Its rotation
pieces control how many copying dates can fail the probability
test, with a square-root cost for the pieces on all tied paths.**

## Statement

Use the positive shortcut $T(2v)=v$, $T(2v+1)=3v+2$.
Write $\theta=\log_2 3$, $\alpha=1/\theta$. Let $J_i(x)$
count the odd departures before date $i$ and put
$$
 G_i(x)=3^{J_i(x)}2^{-i},\qquad H_i(x)=\log_2 G_i(x),
 \qquad F_i(x)=T^i x/G_i(x).
$$
Suppose some positive orbit escapes to infinity. Let $P$ consist
of the escapes minimizing $F=\lim_i F_i$ among escapes. This is a
nonempty finite set. Take $a=\min P$.

For each integer $N\ge2$ and $p\in P$ let $R_p$ be the minimum
number of nonempty contiguous pieces partitioning the first $N$
departure bits of $p$ into rotation words. Each piece starts at
index zero with its own phase $0\le u<1$ and has successive bits
$$
 \lfloor u+(i+1)\alpha\rfloor-\lfloor u+i\alpha\rfloor.
$$
Put $R=\sum_{p\in P}R_p$.

Fix $C,\varepsilon>0$. At each $1\le k\le N/2$ copy the first
$k$ bits of $a$. Set
$$
 L=\lfloor H_k(a)/2\rfloor,\qquad B=\lceil(L+1)/\theta\rceil.
$$
Append $m\ge1$ independent bits of bias $\alpha$ conditioned on
$Y_i=\theta J'_i-i\ge0$ throughout, with $J'_i$ the number
of ones in the first $i$ appended bits. One may also condition
on $Y_m=z$ at any attainable $0\le z\le C\sqrt m$.

Call the word bad if some integer $x>a$ realizing all $k+m$ bits
satisfies
$$
 x\equiv a\pmod{2^k3^B},\qquad T^{k+m}x=T^t w
$$
for integers $1\le w<x$ and $0\le t\le k+m+L$.
Count in $D(N)$ the dates $k$ where the supremum of bad
probabilities over all these lengths and laws exceeds $\varepsilon$.
Then
$$
 D(N)\ll_{P,C,\varepsilon} R_a\sqrt R.                       \tag{1}
$$
For $N=q-1$ with $q$ a convergent denominator of $\alpha$ this
needs no irrationality measure. In particular $R=o(N^{2/3})$
along any sequence of horizons implies $D(N)=o(N)$ there.

## What it says

A smaller visitor with appreciable probability forces a comparison
with another date on a minimizing path. On a pair of intervals
with large gain, the lag cannot vary. Each new climb into such
an interval uses many boundaries of the rotation partition.

## What it does not give

The estimate does not establish $R=o(N^{2/3})$ on actual escapes.
The experiment excludes $x=a$, samples the continuation
and keeps a deadline. It gives no law for the continuation of $a$
itself or for visitors of unrestricted duration.

## What was on file and what is new

[[theory/g2_divergence/L14065_copied_cuts_before_shorter_arrivals/_index|L14065]]
counts good pairs of a minimizing start and a date along a
subsequence. Here we count failures on the least minimizing
start at each horizon in terms of the rotation partitions.
[[theory/g2_divergence/L14067_unrestricted_visitors_on_least_binary_representatives/_index|L14067]]
and
[[theory/g2_divergence/L14068_first_contact_through_a_copied_prefix/_index|L14068]]
study unrestricted visitors on least representatives with fixed
ternary precision and a length restriction under the finite-place
Subspace Theorem. Their use of good cuts does not count these failures.
[[theory/g2_divergence/L14074_upward_variation_from_individual_states/_index|L14074]]
gives qualitative criteria for sublinear variation.

**The search behind "new".** The internal comparison covered
claim statements and draft cards on copied prefixes, good cuts,
critical rotations and minimizing escapes. No literature priority
is claimed.

## Standing

Proved at tier 0, recorded by Plasma AI. The working notes
*A finite count of the cuts lost to projection* and
*Finite cut count and the cost of low excursions* supply the
interval argument and its optimization. A separate GPT-6 Astra
reader checked the projection, lag separation, common pieces
and disjoint climbs in the source argument. The GPT-6 card
author reconstructed the proof and absorbed the logarithmic cost
by a lower bound on the partition size. The source reading does
not certify the rewrite. No formal proof or independent verification
record is filed.

**Dependency roles.** At tier 0 the
[[theory/g2_divergence/L14065_copied_cuts_before_shorter_arrivals/_proof|proof of L14065 through (4)]]
gives finiteness, the gain estimates and the uniform projection.
[[theory/g2_divergence/L14069_two_paths_along_a_critical_rotation/_index|L14069 (1)]]
at tier 0 bounds close comparisons along two rotation words.
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]
at tier 1 separates the lags away from the convergent horizons.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15936_copying_dates_at_the_least_minimizer/_proof|proof]]
check the exclusion of zero lag, the sign of the ternary exponent,
and the number of partition boundaries charged by each climb.
Run the [[theory/models_computation/tao_power_rate/L15936_copying_dates_at_the_least_minimizer/evidence/_index|finite checks]]
from the repository root.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15936_copying_dates_at_the_least_minimizer/evidence/main.py
~~~

## Roadmap

Can the multiplicity of comparisons between separated intervals
be bounded when the total number of rotation pieces is merely
sublinear?
