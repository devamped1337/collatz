---
name: theory/models_computation/tao_power_rate/L16155_products_at_moving_shifts_and_lags
desc: |
  For two shifted rows the lag product of binary length
  differences has a uniform leading term up to the full
  observation length. Time averaging retains the phase
  at the chosen lag. The general shift uses a Subspace
  Theorem assumption.
tags: []
sources:
- Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem, Annals of Mathematics 177 (2013), 513-590, equation (1.1).
id: L16155
statement: |
  Use binary logs, T(2u)=u, T(2u+1)=3u+2 on positives,
  J_t the odd count before t, R(y)=3y+2^v_2(y),
  L_i(y)=floor(log R^i(y)), b_i(y)=2+L_i(y)-L_(i+1)(y).
  Let x be uniform on integers in [X,2X), B=log X, theta=log 3,
  c=2-theta, N=floor(2B/c), V_i=b_i(x)-b_i(x+k). Take k=1,
  or assume the rational Subspace Theorem at infinity, two,
  and three and take integers k>=1 with log k=o(B). Put
  C_k=2/sqrt(pi) times the limiting fair mean absolute gap
  between J_t at shift k and at zero. It is finite and positive.
  Let mu be the weak limit of the octave law restricted to escaping
  starts y of lim_i log(R^i(y)/(3^i y)), with mass e. Each cycle
  A has basin density d_A. Write lambda_A,R_A(h) for its cyclic
  means of b_i and b_i b_(i+h) in the odd clock, M=sum d_A lambda_A,
  K(t)=max(0,c-dist(t,Z)). Set
  G(h)=sum d_A R_A(h)+e K(h theta)-M^2-2ecM
  -integral K(h theta+u-v) dmu(u)dmu(v).
  For either r=0 or r=floor(B/8), uniformly for integers
  0<=h<=N, the expectation of sum_(r<=i<N-h) V_i V_(i+h)
  divided by C_k sqrt(N) is (1-2h/N)_+ G(h)+o(1).
  With p the total mass of nontrivial cycles,
  G(2)=3M-p-M^2-2ecM+e(1-e)(3c-1), positive iff some
  positive start misses one. For any two escaping starts
  with absolute log ratio below 1-2c-136923/1000000,
  all their lag-two products vanish. [map: shortcut T and lift R]
status: proved
tier: 0
depends_on: [L14150, L15409, L15410, L15412, L15502, L16115]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16155_products_at_moving_shifts_and_lags

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16155_products_at_moving_shifts_and_lags/_proof|_proof]]: Restrict to permanent disagreement. Approximate late rows
by fixed periodic words and translated rotations, and
average their products on every lag interval.

[[theory/models_computation/tao_power_rate/L16155_products_at_moving_shifts_and_lags/evidence/_index|evidence/]]: Enumerate circular product means with independent shifted
rows. Test count agreement, power bounds, and the small
odd sites by integer iteration.

***

**The mean product of two length-increment differences retains
the phase of the lag even when both the lag and the distance
between starts vary.**

## Statement

Use binary logarithms and positive integers. Set
$$
 \begin{gathered}
 T(2u)=u,\qquad T(2u+1)=3u+2,\qquad
 J_t(y)=\sum_{j<t} (T^j y\bmod 2),\\
 R(y)=3y+2^{v_2(y)},\qquad L_i(y)=\lfloor\log R^i(y)\rfloor,
 \qquad b_i(y)=2+L_i(y)-L_{i+1}(y).
 \end{gathered}
$$
Draw $x$ uniformly among the integers in $[X,2X)$ and put
$$
 B=\log X,\quad \theta=\log 3,\quad c=2-\theta,\quad
 N=\lfloor 2B/c\rfloor,\qquad V_i=b_i(x)-b_i(x+k).
$$
Take $k=1$. Under the additional finite-place rational Subspace
Theorem at infinity, two, and three, allow any positive integer
$k$ with $\log k=o(B)$. Define
$$
 C_k=\frac{2}{\sqrt\pi}\lim_{t\to\infty}
       \mathbb E_{\rm fair}|J_t(v+k)-J_t(v)|,
$$
using uniform $v$ modulo $2^t$ at fixed $k$. This is finite
and positive.

For an eventual cycle $A$ let $d_A$ be its natural basin
density. Take $\lambda_A,R_A(h)$ to be the respective means
of $b_i,b_i b_{i+h}$ over its cyclic word of odd sites.
Include the cycle of one, on which both means vanish. Put
$M=\sum_A d_A\lambda_A$ and let $p$ be the total mass of
the other cycles. On escaping starts $y$ put
$$
 F(y)=\lim_{i\to\infty}\log\frac{R^i(y)}{3^i y}.
$$
The octave distribution restricted to these starts, without
renormalizing, has a weak limit $\mu$ of mass $e$. The cycle
masses and $e$ sum to one.

For $K(t)=(c-\operatorname{dist}(t,\mathbb Z))_+$ define
$$
 \begin{aligned}
 G(h)={}&\sum_A d_A R_A(h)+e K(h\theta)-M^2-2ecM\\
        &-\iint K(h\theta+u-v)\,d\mu(u)\,d\mu(v).
 \end{aligned}
$$
For either $r=0$ or $r=\lfloor B/8\rfloor$,
$$
 \frac{1}{C_k\sqrt N}\,
 \mathbb E\sum_{r\le i<N-h}V_i V_{i+h}
       =(1-2h/N)_+ G(h)+o(1) .                                \tag{1}
$$
The error tends to zero along every permitted choice of $k$,
uniformly in integers $0\le h\le N$. Also
$$
 G(2)=3M-p-M^2-2ecM+e(1-e)(3c-1).                              \tag{2}
$$
It is positive if any positive start misses one and zero
otherwise. For two escaping starts $y,z$ with
$|\log(z/y)|<1-2c-136923/1000000$, all products of their
bit differences at lag two vanish.

## What it says

The spatial shift contributes through the fair absolute
count gap. The temporal lag enters both the interval length
and a periodic or rotational correlation. In particular the
lag-two test in (1) detects a positive mass of exceptions
even when only the unshifted start is sampled from the octave.

## What it does not give

The error in (1) is additive after normalization. It need
not be small relative to the answer near $h=N/2$ or at a
zero of the coefficient. No estimate here proves that every
start visits one.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L16124_adjacent_signs_and_lag_spectrum/_index|L16124]]
gives the spectrum at fixed lags for neighbors.
[[theory/models_computation/tao_power_rate/L16116_early_and_separated_products/_index|L16116]]
compares individual surviving neighbors with their own
time means, and also treats averages over lag ranges.
Here the expected product at a single moving lag is evaluated
explicitly, including for varying spatial shifts in the
conditional range.

**The search behind "new".** The comparison covers the
shifted disagreement and arrival claims, the ledger on
length products, and the single-date, separated-date, and
fixed-lag formulas. No outside priority is claimed.

## Standing

Proved, tier 0. The card author (GPT-6) read the working
calculation on rotations and rederived the transfer, including
the uncentered arrival range and the uniform interval average.
The cited probability theorems are used at their stated
scope. No independent verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L16115_delayed_pair_restart/_index|L16115]]
provides the unit-shift law, positive component masses, and
the high-prefix estimate in Section 3 of its proof.
For general shifts
[[theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/_index|L15409]]
gives the permanent label law,
[[theory/models_computation/tao_power_rate/L15410_oriented_splits_and_lifetimes/_index|L15410]]
the survival probability, and
[[theory/models_computation/tao_power_rate/L15412_arrival_times_and_meeting_lags/_index|L15412]]
the clock estimates. These three uses inherit the
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|rational Subspace Theorem at infinity, two, and three]],
held at statement level.
[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]]
gives the elementary reciprocal tail on distinct segments.
[[theory/g0_cycles/L15502_cycles_and_escaping_components/_index|L15502]]
bounds the total correction on escape for (2) and the
individual vanishing assertion.

## How to verify

Check the survival cutoff and the order of the two visit
limits in the [proof](_proof.md). The
[[theory/models_computation/tao_power_rate/L16155_products_at_moving_shifts_and_lags/evidence/_index|finite checks]]
test the product coefficients by exact circular enumeration
and compare the two clocks on actual integer starts.

## Roadmap

The asymptotic leaves open the required small order of the
unnormalized product sum relative to $C_k\sqrt N$.
