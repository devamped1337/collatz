---
name: theory/g2_divergence/L16173_pressure_and_peak_height
desc: |
  Counting larger competitors at intermediate dates bounds the
  growth of an odd path and the slopes of three weighted endpoint
  sums. A parity count bounds the length of a simple shortcut
  path in terms of its maximum height. A uniform positive
  competitor fraction remains unproved.
tags: []
sources: []
id: L16173
statement: |
  Use binary logs, theta=log 3, beta=theta-1. On positive integers
  T halves evens and sends odd x to (3x+1)/2. On positive odds set
  g(x)=v_2(3x+1), F(x)=T^(g(x)) x, x_i=F^i(x), G_i=sum_{j<i}g(x_j),
  D_m(x)=2^G_m x_m/3^m and P_m(y)=sum_{x_m=y} D_m(x)^(-2).
  (a) For m>=1, y=x_m and each 0<=i<m choose an integer k_i>=0.
  Among positive odd z with F^(m-i)z=y, G_{m-i}(z)=G_m-G_i and
  z=x_i mod 2*3^k_i, let N_i count those above x_i and U_i be
  their fraction. Then 1+2*3^k_i N_i <= 2^(G_m-G_i-m+i), and
  log((y+1)/(x+1))/beta <= sum_i 1/(1+2*3^k_i N_i) <= m-sum_i U_i.
  (b) For m>=2, K>beta, s_m(y)=min(K,(log y)/m), take b_m equal to
  m, log m or 1. Respectively admit starts with log x=o(m), x<=m^A
  for some fixed A, or x bounded. Let V be the supremum of limsups
  of s_m(x_m) on admitted subsequences m tending to infinity.
  For lambda>0 form Z_m by summing D_m(x)^(-2) 2^(lambda b_m s_m(x_m))
  over all positive odd starts and adding 1. Under these normalized
  weights let u_m(lambda) be the expectation of sum_i U_i/m, zero
  at the extra atom. Put Phi(lambda)=limsup_m (log Z_m)/b_m.
  As lambda tends to 0+ in the first case or infinity in the others,
  0<=V=lim Phi(lambda)/lambda<=beta(1-liminf_lambda liminf_m u_m(lambda)).
  For alpha>V, sum_{y>=2^(alpha m)} P_m(y) decays exponentially,
  faster than any inverse power, or to zero respectively. The
  corresponding decay fails for 0<alpha<V.
  (c) Put p=1/theta, s=-p log p-(1-p)log(1-p). A shortcut path
  with distinct vertices including endpoints and maximum H has
  length O(H^s 2^(-c(log H)^(1/3))) for some absolute c>0. On an
  odd escape max_{i<=m} x_i > m^(1/s) 2^(c'(log m)^(1/3)) eventually
  for some absolute c'>0. The supremum of P_m tends to zero iff
  no positive orbit escapes. At P_m(y)>=eta>0 every minimizer of
  D_m among arrivals starts at x<=2/eta, eventually only at escaping
  starts. For two independent arrivals sampled proportionally to
  D_m^(-2), the expected fraction of i<m with distinct x_i tends
  to zero uniformly over these y for each fixed eta.
  [map: shortcut T and odd return F]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T10:46:49Z
updated: 2026-12-27T10:55:41Z
---

# theory/g2_divergence/L16173_pressure_and_peak_height

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L16173_pressure_and_peak_height/_proof|_proof]]: Compare reverse paths of equal remaining duration. A centered
walk between two height bounds controls simple histories and the
mass retained by a fixed source.

[[theory/g2_divergence/L16173_pressure_and_peak_height/evidence/_index|evidence/]]: Compare periodic rows with direct arrivals, enumerate reverse
competitors and check the clock and height calculations on
ordinary and edited paths.

***

**A faster path leaves fewer opportunities for a larger odd site to
reach the same endpoint in the same remaining time. The comparison
also bounds three rates of growth of weighted endpoint sums.**

## Statement

All logs are binary. Write $\theta=\log 3$ and $\beta=\theta-1$.
On positive integers $T$ halves evens and sends odd $x$ to $(3x+1)/2$.
On positive odds set $g(x)=v_2(3x+1)$, $F(x)=T^{g(x)}x$ and
$$
 x_i=F^i x,\quad G_i(x)=\sum_{j<i}g(x_j),\quad
 D_m(x)=2^{G_m(x)}x_m/3^m,\quad P_m(y)=\sum_{x_m=y}D_m(x)^{-2}.
$$

**(a) Comparison at a cut.** Fix $m\ge1$, $y=x_m$. For each
$0\le i<m$ choose an integer $k_i\ge0$, possibly depending on the
path. Take all positive odd $z$ satisfying
$$
 F^{m-i}z=y,\quad G_{m-i}(z)=G_m(x)-G_i(x),\quad
 z\equiv x_i\pmod{2\cdot3^{k_i}}.
$$
Let $N_i$ count the members above $x_i$ and $U_i$ be their
fraction of this whole class. Then
$$
 1+2\cdot3^{k_i}N_i\le 2^{G_m(x)-G_i(x)-(m-i)},\qquad
 \frac{\log((y+1)/(x+1))}{\beta}
 \le\sum_{i<m}\frac1{1+2\cdot3^{k_i}N_i}\le m-\sum_{i<m}U_i.
$$

**(b) Pressure.** Fix $K>\beta$ and $s_m(y)=\min(K,(\log y)/m)$
for $m\ge2$. In each row let $V$ be the supremum of upper limits
of $s_m(F^m x)$ along subsequences $m\to\infty$ with the indicated
restriction on the varying start.

| $b_m$ | Admitted starts | Limit of $\lambda$ | Decay |
|---|---|---|---|
| $m$ | $\log x=o(m)$ | $0^+$ | exponential |
| $\log m$ | $x\le m^A$ for some fixed $A$ | $+\infty$ | faster than any inverse power |
| $1$ | bounded $x$ | $+\infty$ | convergence to zero |

For $\lambda>0$ use all positive odd starts in
$$
 Z_m=1+\sum_x D_m(x)^{-2}2^{\lambda b_m s_m(x_m)},\qquad
 \Phi(\lambda)=\limsup_{m\to\infty}\frac{\log Z_m}{b_m}.
$$
Normalize these weights by $Z_m$. Write $u_m(\lambda)$ for the
expectation of $m^{-1}\sum_{i<m}U_i$, zero at the extra atom.
With the indicated outer limit,
$$
 0\le V=\lim_\lambda\frac{\Phi(\lambda)}{\lambda}
 \le\beta\left(1-\liminf_\lambda\liminf_{m\to\infty}u_m(\lambda)\right).
$$
The row's decay holds for $\sum_{y\ge2^{\alpha m}}P_m(y)$ when
$\alpha>V$ and fails for $0<\alpha<V$.

**(c) Simple paths and peaks.** Put $p=1/\theta$ and
$s=-p\log p-(1-p)\log(1-p)$. A shortcut segment whose vertices
including endpoints are distinct, of maximum height $H$, has length
$$
 O\left(H^s2^{-c(\log H)^{1/3}}\right).
$$
On an escaping orbit from an odd start,
$\max_{0\le i\le m}x_i>m^{1/s}2^{c'(\log m)^{1/3}}$ eventually.
Both constants $c,c'>0$ are absolute.

The supremum of $P_m$ tends to zero exactly when no positive orbit
escapes to infinity. For fixed $\eta>0$ at any $P_m(y)\ge\eta$,
each minimizer of $D_m$ among arrivals starts at $x\le2/\eta$.
Eventually all such minimizers start on escaping orbits.
Draw two arrivals independently with probabilities
$D_m(x)^{-2}/P_m(y)$. The expected fraction of dates $i<m$ with
distinct odd sites tends to zero uniformly over these endpoints.

## What it says

In (a) the comparison starts anew at each cut. When $k_i\le i$,
the congruence allows copying the last $k_i$ incoming gaps.
For larger $k_i$ it is only a residue test. If the double lower
limit in (b) is at least $1/4$, the corresponding speed is at most
$3\beta/4$. Part (c) excludes even an envelope
$C m^{1/s}(\log m)^A$ on an escape for fixed $C>0$ and $A\ge0$.

## What it does not give

The lower bound $1/4$ is hypothetical. Two full histories in (c)
do not sample the fresh competitors in (a). The slower edited
paths in the proof match a total excess of duration over odd count.
Their gaps of sizes one and two do not reproduce an independent
law giving positive probability to larger gaps. There is no tail
assertion at $\alpha=V$ or lower height bound at every individual
late site.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13906_remaining_times_at_a_first_meeting/_index|L13906]]
compares remaining times at first meetings. Here a whole class of
competitors at each cut enters a pressure bound.
[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]]
gives the elementary $H^s$ bound.
[[theory/g2_divergence/L15440_weighted_projections_of_parity_windows/_index|L15440]]
gives a stronger power saving on visits in intervals with arithmetic
inputs. Part (c) improves the elementary count for a whole segment.

## Standing

Proved, tier 0. The card author developed the [proof](_proof.md)
from working notes on squared slopes and reverse comparisons. The
derivation uses spacing in each residue class, a first visit for
the lower pressure bound and a centered parity walk for the height
estimate. A GPT-6.3 Astra reader independent of the source writer
and the card author examined the source argument, including the
distinction between the two sampling rules. No independent
verification record or formal proof is filed.

**Dependency roles.** None. The comparisons supply no premises.

## How to verify

Check the backward remainder recursion, both orders of limits in
(b), and the loss from keeping the parity walk in a narrow interval.
From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L16173_pressure_and_peak_height/evidence/main.py
~~~

The [finite checks](evidence/_index.md) cover row bounds, comparisons,
the fourth moment of a walk and edited rules. They cannot establish a limiting
competitor fraction.

## Roadmap

To deduce [[theory/spine_potential/L529_no_divergent_orbit/_index|L529, exclusion of escape]]
one could prove uniform decay of the peaks. Even ruling out positive
exponential speed alone would leave slower escape open.
