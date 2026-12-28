---
name: theory/g2_divergence/L15467_harmonic_sums_and_even_departures
desc: |
  Harmonic sums detect the best uniform proportion of even
  departures. A local cover bound and a moving-start estimate
  give a squared logarithmic loss even for separated dates.
tags: []
sources: []
id: L15467
statement: |
  Use T(2v)=v,T(2v+1)=3v+2 on positive integers. Count even
  inputs E_n(x) before n and put D_n=n-2E_n. For 1<=x<=2^n
  sum exp(zD_n(x))/x over all starts for G_n, or over starts
  at each fixed T^n x and take the largest sum for B_n. Write
  c_* for the supremum of c with E_n>=cn-K ln(2x) everywhere
  for some K. Both limsup n^(-1) ln sums have right derivative
  1-2c_* at zero. For 0<=c<1/2 let Q_i=max_(0<=n<=N)
  exp(-(1-2c)zn)i_n(z) and M(K)=max_(0<=n<=N,x>=1)
  (cn-E_n(x)-K ln x). If K>=c/ln2, z>0 and 2Kz<1-H_2(r)
  for binary entropy at r=min(1-c,(ln2+2z(1-c))/(ln3+2z)),
  2zM(1/(2z))<=ln Q_B<=ln Q_G<=2zM(K)+O_(K,c,z)(1).
  The uniform bound at c holds iff either Q stays bounded
  in N for some positive z. For a least miss m, z>0 and
  2^n>=m, B_n>=exp(zn(2ln2/ln(3+1/m)-1))/m.
  For integer d>=1 let R be the maximum number of even dates
  at pairwise distances >=d in [0,n). Put theta=log_2 3,
  g=theta-1. For integer Q>=8, b=2theta/Q and fixed
  0<eta<1-theta(g+b)/(2g+b), log_2(x+1)<=eta n implies
  n=O_(Q,eta)(d(R+1)Q^R). At Q=30 this also holds up to
  eta<g(1-g-2b)/(1-3b). Uniformly as H=log_2(n/d) tends
  to infinity, L=max(0,log_2(log_2(x+1)/d)), one has
  R>=C max(0,H^2-L^2)-O(H log(H+2)). For fixed z>0,
  d^(-1) sum_(1<=x<=2^n) exp(-2zR)/x is at most
  exp(-2zC H^2+O_z(H log(H+2))). Here C=.04802 by an
  elementary argument and C=.04824224714425 using L13719(a).
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13719]
created: 2026-12-26T08:29:50Z
updated: 2026-12-26T08:29:50Z
---

# theory/g2_divergence/L15467_harmonic_sums_and_even_departures

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L15467_harmonic_sums_and_even_departures/_proof|_proof]]: The prefix minimizing a tilted count controls all its suffixes.
An entropy tail and a summable estimate on the other starts
compare both harmonic sums to the worst single trajectory.

[[theory/g2_divergence/L15467_harmonic_sums_and_even_departures/covers|covers]]: Two polynomial constructions bound a cover of the even dates.
Summing windows gives a bound for moving starts. The shell
estimate of L13719 gives a stronger coefficient.

[[theory/g2_divergence/L15467_harmonic_sums_and_even_departures/evidence/_index|evidence/]]: Exact margins for the two local cover estimates, parity
histograms, packing and the transfer to rounded defects.

***

**The worst uniform even proportion is visible in two
harmonic sums. A lower bound on separated even dates gives
a quantitative loss in both.**

## Statement

Use $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers.
Count odd and even departures at dates $0,\ldots,n-1$
by $J_n(x)$ and $E_n(x)$, including all repeats. Put
$D_n(x)=2J_n(x)-n=n-2E_n(x)$ and for real $z$ let
$$
 G_n(z)=\sum_{1\le x\le2^n}\frac{e^{zD_n(x)}}x,\qquad
 B_n(z)=\max_{y\ge1}\sum_{\substack{1\le x\le2^n\\T^nx=y}}
                             \frac{e^{zD_n(x)}}x .
$$
Call $c\ge0$ admissible if some $K$ gives
$$
 E_n(x)\ge cn-K\ln(2x)
 \qquad (n\ge0,\ x\ge1).
 \tag{1}
$$
Let $c_*$ denote the supremum of admissible $c$.
Then $0\le c_*\le1/2$ and both functions
$\limsup_{n\to\infty}n^{-1}\ln i_n(z)$, $i=B,G$, have
right derivative $1-2c_*$ at zero.

### Finite time

Fix $0\le c<1/2$. For integer $N\ge0$ let
$$
 Q_i=\max_{0\le n\le N}e^{-(1-2c)zn} i_n(z),\qquad
 M(K)=\max_{0\le n\le N,\ x\ge1}
                (cn-E_n(x)-K\ln x).
$$
Suppose $K\ge c/\ln2$, $z>0$ and
$$
 2Kz<1-H_2(r),\qquad
 r=\min\left(1-c,\frac{\ln2+2z(1-c)}{\ln3+2z}\right)
$$
where $H_2$ is binary entropy in bits. Uniformly in $N$,
$$
 2z M(1/(2z))\le\ln Q_B\le\ln Q_G
         \le2z M(K)+O_{K,c,z}(1).
$$
At this $c$, admissibility is equivalent to boundedness
in $N$ of either $Q_i$ at some $z>0$, and also to
boundedness of both at every sufficiently small fixed
$z>0$. This includes $c=c_*$ when $c_*<1/2$.

If $m$ is the least positive integer never visiting one,
then for $z>0$ and $2^n\ge m$,
$$
 B_n(z)\ge m^{-1}
          \exp\left(zn\left(\frac{2\ln2}{\ln(3+1/m)}-1\right)\right).
$$

### Separated dates

For integer $d\ge1$ let $R_n(x;d)$ be the maximum size of
a subset of even departure dates before $n$ at pairwise
distances at least $d$. For integer $Q\ge8$ put
$$
 \theta=\log_2 3,\qquad \gamma=\theta-1,\qquad b=2\theta/Q,
 \qquad \eta_Q=1-\theta\frac{\gamma+b}{2\gamma+b}.
$$
Fix $0<\eta<\eta_Q$. At $Q=30$ one may also take
$0<\eta<\gamma(1-\gamma-2b)/(1-3b)$. Then
$$
 \log_2(x+1)\le\eta n\ \Longrightarrow\
 n\ll_{Q,\eta}d(R_n(x;d)+1)Q^{R_n(x;d)}.
$$
Write $H=\log_2(n/d)$ and
$L=\max(0,\log_2(\log_2(x+1)/d))$.
Uniformly as $H\to\infty$,
$$
 R_n(x;d)\ge C\max(0,H^2-L^2)-O(H\log(H+2)).
$$
For every fixed $z>0$,
$$
 \frac1d\sum_{x=1}^{2^n}\frac{e^{-2zR_n(x;d)}}x
 \le \exp\{-2zCH^2+O_z(H\log(H+2))\}.
$$
Here $C=.04802$ by the elementary proof and
$C=.04824224714425$ using
[[theory/g2_divergence/L13719_uniform_covering_record_exact_endpoint_renewal_and_paid_move_coupling/_index|L13719(a)]].
In particular, taking $d=1$ gives
$$
 \ln B_n(z)\le\ln G_n(z)
 \le zn-2zC(\log_2 n)^2+O_z(\ln n\ln\ln n).
$$

[map: shortcut T]

## What it says

The finite comparison allows the failure of a candidate
bound (1) to grow with the horizon. The largest subtotal
at one endpoint detects the same limiting slope as the
sum over all endpoints. The local estimate applies even
when the starting height in bits is a fixed fraction of
the horizon. For instance at $Q=30$ it gives at least
$(H-O(\log(H+2)))/\log_2(30)$ separated even dates
for $\log_2(x+1)\le .17n$.

## What it does not give

The squared logarithmic loss permits $c_*=0$. The value
$c=1/2$ needs separate treatment since $G_n(z)\ge
(\cosh z)^n$. The moving-start restriction matters too.
For $x=2^n-1$ every one of the first $n$ inputs is odd.

## What was on file and what is new

[[theory/g2_divergence/L13535_linear_even_floor_equivalent_forms/_index|L13535]]
relates a positive even proportion to mixed moments and
[[theory/g2_divergence/L13536_few_even_steps_counts_and_fibers/_index|L13536]]
counts starts with few even steps.
[[theory/g2_divergence/L14329_endpoint_slope_of_inverse_price_moments/_index|L14329]]
recovers information on $c_*$ from inverse prices.
[[theory/models_computation/tao_power_rate/L15018_two_thresholds_for_even_departures/_index|L15018]]
identifies the height and entrance thresholds in (1).
The harmonic sum in
[[theory/models_computation/L15208_harmonic_rigidity_of_invariant_sets/_index|L15208]]
measures changes of invariant membership. Here the two
sums count complete forward paths with reciprocal starting
weight, and the finite estimate tests each $c<1/2$.

[[theory/g2_divergence/L13534_squared_log_even_step_floor/_index|L13534]]
gives an effective squared logarithmic bound with coefficient
$1/400$ at $d=1$ and an explicit subtraction for the
starting height.
[[theory/g2_divergence/L14620_rational_slope_floor_from_few_even_steps/_index|L14620]]
gives more than $(\log_2 n)/17$ even dates for integers
at $\log_2 x\le .21921n$ and $n\ge2^{1000}$.
It also covers odd denominators. Our local comparison
at $Q=30$ gains in the count and allows spacing, on a
smaller height range and without an explicit threshold.
It adapts the weighted polynomial method of
[[theory/g2_divergence/L13718_dual_use_rational_slope_and_degree_sixteen_projective_floors/_index|L13718(a)]]
by allowing a larger budget for the free linear coefficients.

[[theory/g2_divergence/L14385_even_runs_and_sums_of_even_dates/_index|L14385(2)]]
gives bounds for sumsets of centers covering the dates.
With a singleton addend it gives order $(H-L)^2$ when
$H-L$ is large. L13719(a) already gives the larger
coefficient used here for fixed starts. The additions
here include the $H^2-L^2$ estimate at moving starts
and the harmonic loss, uniform in the spacing.

**The search behind "new".** On 2026-12-26 the ledger,
theory, research and library pages were searched for
even steps, separated dates, covering estimates, inverse
prices, endpoint slopes and harmonic sums, including the
numerical coefficients above. This compares results in
that corpus. No outside priority is claimed.

## Standing

Recorded at tier 0. Astra working arguments proposed the
harmonic comparison and the two local constructions.
A separate Astra reader checked these arguments. The
card author rederived them and restricted the rounded
shell calculation to the portion available at a moving
start. The reader also checked that restriction. No
independent verification record is filed.

**Dependency roles.** The larger coefficient uses the
shell inequality and numerical lower certificate in the
[[theory/g2_divergence/L13719_uniform_covering_record_exact_endpoint_renewal_and_paid_move_coupling/_proof|proof of L13719(a)]],
at tier 0. The elementary version and the finite estimate
are proved here. Other cards above are comparisons.

## How to verify

In the [finite estimate](_proof.md) check the suffix
bound and the absorption of the tail in $j$. In the
[cover proof](covers.md) check the two possible leading
degrees of the quadratic construction, then integrate
only shells past the initial displacement. The
[finite checks](evidence/_index.md) cover the numerical
margins, the parity sums, the shifted trajectory identity
and the cover calculation.

## Roadmap

A positive lower bound on $c_*$ would require a loss
linear in $n$ at some positive tilt. The cover
construction alone gives a loss on a smaller scale.
