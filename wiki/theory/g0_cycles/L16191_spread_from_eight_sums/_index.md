---
name: theory/g0_cycles/L16191_spread_from_eight_sums
desc: |
  Eight aligned odd labels distinguish multisets in a narrow height
  band. On any positive integer cycle other than one and two, the
  maximum odd height exceeds 1.409 and more than one eighteenth of
  the odd departures have height at least one.
tags: []
sources: []
id: L16191
statement: |
  On positive rationals of odd denominator use 2Tx=3^w x+w with w
  the parity of the reduced numerator. Take a least lap x_i with
  common reduced denominator q, length S, p ones, lambda=log2(3),
  eta=S-p lambda, s=S/p=a/n in lowest terms. Normalize s times
  the number of ones before i minus i by subtracting its minimum.
  Cut at a minimum and write h_j for this height at odd departure
  j starting from j=0, v_j for the corresponding numerator and
  R=max x_i/min x_i over all dates.
  (a) If 0<eta<1, lambda<s<=2, 0<b<1 and max h_j+b<=3-s,
  take 0<=r<n with e_r=frac(-sr)<b. All unordered sums of
  eight terms 2^(1-h_r-e_r)v_r, repetitions allowed, are distinct.
  binom(ceil(bn)+7,8)<48qn/(a ln 2-n ln 3). On 0<eta<1,
  max h_j<=3-lambda-rho for fixed rho>0 forces q >>_rho n^2.53
  as n tends to infinity.
  (b) For q=1 excluding the lap {1,2}, min x_i>2^27, n>=15601,
  0<eta<1, max h_j>1.409, more than p/18 heights h_j are >=1,
  log2 R>1.9929 and R>3.98. As S tends to infinity on such laps,
  eta tends to zero, max h_j>=3-lambda-O(n^(-253/800)) and
  R>=4-O(p^(-0.216)).
  (c) For arbitrary integers p>=1 and p<=S<=2p,
  abs(S ln 2-p ln 3)>2^(-400)p^(-4.47).
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T11:51:49Z
updated: 2026-12-27T11:55:10Z
---

# theory/g0_cycles/L16191_spread_from_eight_sums

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L16191_spread_from_eight_sums/_proof|_proof]]: Aligned odd labels distinguish all eight-term sums in a narrow band.
Counting lift paths forces a positive proportion above height one.

[[theory/g0_cycles/L16191_spread_from_eight_sums/evidence/_index|evidence/]]: Check the descent floor, ceiling budget and logarithm bounds,
test aligned sums on small words, and distinguish edited paths
from integral returns.

***

**If the odd heights stay in a narrow band, the sum of eight
suitably scaled numerators determines all eight indices with
multiplicity. An integer cycle other than one and two must
exceed height 1.409 at an odd departure.**

## Statement

Use $2Tx=3^w x+w$ on positive rationals with odd denominator, where
$w$ is the parity of the reduced numerator. On a least lap $x_i$ of
length $S$ let $q$ be the common reduced denominator and $p$ the
number of odd departures. Put
$$
 \lambda=\log_2 3,\qquad \eta=S-p\lambda,\qquad
 s=S/p=a/n,\qquad \gcd(a,n)=1.
$$
Subtract the minimum from $s\sum_{k<i}w_k-i$ for $0\le i<S$,
counting from date zero. Cut at a minimum, which is odd. At the
$j$th odd departure starting with $j=0$, write $h_j$ for this
normalized height and $v_j$ for the reduced numerator. Put
$R=\max_i x_i/\min_i x_i$ over all dates.

**(a)** Suppose $0<\eta<1$, $\lambda<s\le2$, $0<b<1$ and
$\max h_j+b\le3-s$. Select $0\le r<n$ with $e_r=\{-sr\}<b$,
using fractional parts. The unordered sums of eight terms from
$2^{1-h_r-e_r}v_r$ distinguish all multisets of selected indices,
including repetitions. In particular
$$
 \binom{\lceil bn\rceil+7}{8}<\frac{48qn}{a\ln2-n\ln3}.
$$
For $0<\eta<1$ and any fixed $\rho>0$, the bound
$\max h_j\le3-\lambda-\rho$ implies $q\gg_\rho n^{2.53}$ as
$n\to\infty$.

**(b)** If $q=1$ and the lap differs from $\{1,2\}$, then
$\min x_i>2^{27}$, $n\ge15601$, $0<\eta<1$ and
$$
 \max h_j>1.409,\qquad \#\{j:h_j\ge1\}>p/18,\qquad
 \log_2 R>1.9929,\qquad R>3.98.
$$
Along any such sequence with $S\to\infty$, $\eta\to0$ and
$$
 \max h_j\ge3-\lambda-O(n^{-253/800}),\qquad R\ge4-O(p^{-0.216}).
$$

**(c)** For arbitrary integers $p\ge1$ and $p\le S\le2p$,
$$
 |S\ln2-p\ln3|>2^{-400}p^{-4.47}.
$$

## What it says

At a possible upper lift the previous lift is forced to be zero.
This makes an error in the sum divisible by nine, while its
absolute value is at most eight. Averaging over all odd departures
then recovers the multiplicities. A separate count of incoming
words controls how often the height reaches one.

## What it does not give

The normalized height omits the varying correction from the
additive term in the shortcut. The bounds on $R$ concern actual
sites. Neither bound excludes a further cycle.

## What was on file and what is new

[[theory/g0_cycles/L15485_all_period_odd_spread_above_three/_index|L15485]]
uses aligned triples and averaging. Here eight terms allow
repetitions and we count the odd dates above a height threshold.
Under its prime and finite inputs,
[[theory/g0_cycles/L15504_adaptive_slices_for_odd_spread/_index|L15504]]
already gives an odd-site ratio above $3.14491$, hence $R>4.717365$
by taking the next shortcut from the largest odd site.
[[theory/g0_cycles/L15739_denominators_at_small_total_excess/_index|L15739]]
gives the stronger effective exponent $4.09$ for the logarithm.
Part (c) supplies its own constant for the finite comparisons.

## Standing

Proved, tier 0. The [proof](_proof.md) derives the eight-sum and
lift counts from the working notes on cycle spread and supplies
the descent and logarithm certificates. An independent GPT-6.3
Astra reader, distinct from the source and card writers, checked
the source argument and certificate algorithms on paper, taking
the numerical outputs and control data as inputs. No formal
verification is filed.

**Dependency roles.** None. The earlier bounds are comparisons only.

## How to verify

Check the sign of the aligning phase in (7), both divisibility
steps and the endpoint restriction in the incoming word count.
From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L16191_spread_from_eight_sums/evidence/main.py
~~~

The [finite checks](evidence/_index.md) cover the control paths,
descent below $2^{27}$, the excess budget, integral bounds,
continued fractions and a short word census. The census alone
cannot give the uniform or limiting assertions.

## Roadmap

To deduce [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]]
from these restrictions one still needs to exclude laps with the
required spread and many high departures.
