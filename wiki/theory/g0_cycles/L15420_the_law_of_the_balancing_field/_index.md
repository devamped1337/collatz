---
name: theory/g0_cycles/L15420_the_law_of_the_balancing_field
desc: |
  For random horizons in the strict boundary regime, one random
  series gives both the excess critical weight and the shift of
  the balancing field. Its negative logarithm has an absolutely
  continuous law on a half-line and all absolute moments.
tags: []
sources:
  - "S. Sharma, A denominator-weighted thermodynamic formalism for the Collatz map, arXiv:2612.19161v1, Theorem 6.1 and Corollary 6.2."
id: L15420
statement: |
  Use natural logs, h=log 2, g=log 3, theta=g/h. Fix beta>0 with
  lambda=log(theta/(theta-1))-beta h>0 and z=(theta log theta
  -(theta-1)log(theta-1)-beta h(theta-1))/g<1/2. Put t_c=-z.
  Sum exp(-beta h(K-r)) b^t over distinct binary words at weight r
  and length K passing theta J_i>i for the number of ones J_i in
  every nonempty prefix, with b the reduced denominator of the
  negative shortcut fixed point. Call the sum over all lengths
  Z_r(t), and t_r the balance of log b/r<eps and log b/r>g-eps
  for fixed 0<eps<g/2. Let u(n,k) be the probability of passing
  with k ones in n Bernoulli(p0) trials, p0=1/theta, q0=1-p0.
  V(s)=sum u(n,k) over 0<=theta k-n<s, including u(0,0)=1.
  Then n^(3/2)u(n,k)=V(s)/sqrt(2 pi p0 q0)+o(1) uniformly for
  0<s=theta k-n<=log^3 n, and is O((1+s)^C) for all s>0.
  V(s)=s/m+O(1) where m is the mean height at first strict
  ascent above zero of the centered height walk.
  Take independent U uniform on (0,1) and R0,K0 independent uniform
  consistent residues modulo every positive integer. At prime p>3
  define v(p,j)=sup{a>=0: 3^R0=2^(K0-j) mod p^a} for integer j>=0,
  with exponents reduced modulo the unit periods. Let M_j be the
  product over p>3 of 1+(1-p^-z) sum_{1<=a<=v(p,j)} p^(a(z-1)).
  A=sum_{j>=0} V(U+j) exp(-lambda(U+j)) (1-2^(-U-j))^-z M_j
  divided by theta^(3/2) sqrt(2 pi p0 q0) is finite and positive
  almost surely. For integer r uniform in (R,2R], as R grows,
  (r^(3/2)(Z_r(t_c)-1), gr(t_r-t_c)-(3/2)log r) tends in law to
  (A,-log A). The law of -log A is absolutely continuous with
  support (-infinity,c] for some finite c and all absolute moments.
  At t_c the constant word has mass tending to one on a set of
  natural density one. At t_c+((3/2)log r+v)/(gr), fixed real v,
  that mass tends in law to 1/(1+exp(v)A).
  Uniformly in deterministic integer j>=0 and Y>=2, for the same
  uniform r the expected sum of p^(z-1) over primes p>=Y dividing
  D_j=3^r-2^(floor(theta r)-j) is O(Y^(z-1/2)), setting D_j=1
  when floor(theta r)-j<r. [map: shortcut T on negative rational cycles]
status: proved
tier: 0
depends_on: [L15419]
created: 2026-12-26T08:16:58Z
updated: 2026-12-26T08:16:58Z
---

# theory/g0_cycles/L15420_the_law_of_the_balancing_field

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15420_the_law_of_the_balancing_field/_proof|_proof]]: A differentiated ballot identity gives the boundary factor.
Spacing controls the primes for fixed offsets. Order counts
give moments of the limiting logarithm. The conditional series
has a nonzero derivative almost everywhere despite its jumps.

[[theory/g0_cycles/L15420_the_law_of_the_balancing_field/evidence/_index|evidence/]]: Last-bit counts agree with the differentiated ballot identity
and the multiplicity of strict records. All height comparisons
use integer powers.

***

**A random arithmetic factor describes the displacement of the
balancing field. Its logarithm has a density, even though one
factor in every term has jumps.**

## Statement

Use the histories and weights of [[theory/g0_cycles/L15419_primitive_pressure_and_critical_selection/_index|L15419]].
Each distinct binary word of weight $r$ and length $K$ passing
$\theta J_i>i$ on every nonempty prefix contributes
$e^{-\beta h(K-r)}b^t$ to $Z_r(t)$. Here $J_i$ counts prefix
ones, $b$ is the reduced denominator of its negative shortcut fixed
point, $h=\log2$, $g=\log3$, and $\theta=g/h$. The field $t_r$
balances the sums with $\log b/r<\epsilon$ and $\log b/r>g-\epsilon$
for fixed $0<\epsilon<g/2$. Keep powers. Assume
$$
 \beta>0,\quad\lambda=\log(\theta/(\theta-1))-\beta h>0,\qquad
 z=\frac{S(\theta)-\beta h(\theta-1)}g<\tfrac12,\qquad t_c=-z,
$$
where $S(x)=x\log x-(x-1)\log(x-1)$. This is exactly
$\log(\theta)/g<\zeta<1/2$ in L15419. In particular $x_*=\theta$
and $\zeta=z$.

Put $p_0=1/\theta$, $q_0=1-p_0$. Write $u(n,k)$ for the
probability of passing with $k$ ones in $n$ independent bits
of mean $p_0$. For $s>0$ define
$$
 V(s)=\sum_{0\le\theta k-n<s}u(n,k),\qquad u(0,0)=1 .
$$
The strict upper cutoff matters. For $s=\theta k-n>0$ one has
$n^{3/2}u(n,k)\ll(1+s)^C$, and uniformly for $0<s\le(\log n)^3$,
$$
 n^{3/2}u(n,k)=\frac{V(s)}{\sqrt{2\pi p_0q_0}}+o(1).
$$
As $s\to\infty$, $V(s)=s/m+O(1)$ for the mean $m>0$ of the first
strictly positive height of the centered walk $\theta J_i-i$.

Independently sample a uniform real $U$ in $(0,1)$ and two Haar
integers $R_0,K_0$. The latter are independent uniform residues
modulo every positive integer, consistent under reduction.
For primes $p>3$ and integers $j\ge0$ use the same exponents
at every prime and offset. Set
$$
 \begin{aligned}
 v(p,j)&=\sup\{a\ge0:3^{R_0}\equiv2^{K_0-j}\pmod{p^a}\},\\
 M_j&=\prod_{p>3}\left(1+(1-p^{-z})
                  \sum_{i=1}^{v(p,j)}p^{i(z-1)}\right).
 \end{aligned}
$$
Take integer powers $a$, reducing exponents modulo the periods
of the units and allowing infinite valuations. The series
$$
 A=\frac1{\theta^{3/2}\sqrt{2\pi p_0q_0}}
 \sum_{j\ge0}V(U+j)e^{-\lambda(U+j)}
                 (1-2^{-U-j})^{-z}M_j
$$
is positive and finite almost surely.

For $r$ chosen uniformly among integers in $(R,2R]$,
$$
 \left(r^{3/2}(Z_r(t_c)-1),\ gr(t_r-t_c)-\tfrac32\log r\right)
 \ \Longrightarrow\ (A,-\log A).
$$
The law of $-\log A$ is absolutely continuous with support
$(-\infty,c]$ for a finite $c$. It has all absolute moments.
The constant word has mass tending to one at $t_c$ on a set of
horizons of natural density one. At
$t=t_c+(\tfrac32\log r+v)/(gr)$ with fixed real $v$, this mass
tends in law to $(1+e^v A)^{-1}$.

A bound used in the limit holds uniformly in each deterministic
integer $j\ge0$. Set $K=\lfloor\theta r\rfloor-j$ and
$D_j(r)=3^r-2^K$ if $K\ge r$, or $D_j(r)=1$ otherwise. For the
same uniform $r$ and $Y\ge2$,
$$
 \mathbb E\sum_{\substack{p\mid D_j(r)\\p\ge Y}}p^{z-1}
 \ll Y^{z-1/2}.
$$

## What it says

For a typical horizon the shift is positive, of leading size
$3\log r/(2gr)$. After centering, the fluctuations have the same
scale as the transition width. Two random exponents generate the
arithmetic part of the entire limit. Resampling them independently
at each offset would change the joint model.

## What it does not give

Absolute continuity does not bound the density or imply its
continuity. The moment assertion concerns the limiting logarithm.
No convergence of moments of the finite sums follows here. The
prime estimate fixes $j$ before sampling $r$. It cannot simply
be applied at an offset selected from the sample.

## What was on file and what is new

[Sharma's Theorem 6.1 and Corollary 6.2](https://arxiv.org/abs/2612.19161v1)
describe the balance and the transition relative to that balance.
The [[research/models_computation/tao_power_rate/critical_cycle_counts|critical counts]]
and [[theory/g0_cycles/L14456_critical_products_and_cancellation/_index|L14456]]
study denominators and cancellation at the exponential scale.
Here the limit resolves the displacement from $t_c$ down to
scale $1/r$ for randomly chosen horizons.

**The search behind "new".** On 2026-12-26 the ledger, theory,
research, and library were searched for the balancing field,
arithmetic displacement, critical pressure, ballot coefficients,
renewal at height $s$, gcd moments, and Sharma. The comparison
includes the cited paper. No wider literature search or priority
claim is intended.

## Standing

Proved at tier 0. An Astra writer gave the joint limit and
regularity argument. Separate Astra readers examined the ballot
estimate, limiting law, and full argument independently of the
writer and card author. The Astra card author read and derived
the full argument, using the differentiated series identity for
the local estimate and bounded exits for the record heights.
No independent verification tier is assigned.

**Dependency roles.** [[theory/g0_cycles/L15419_primitive_pressure_and_critical_selection/_index|L15419]] supplies
the arithmetic approximation, displacement to additive $o(1)$
after multiplying by $gr$, and derivative bound for a fixed
$z<v<1/2$. The local estimate, prime bounds, and absolute
continuity are proved here. The card author read the cited
pressure passages for comparison only.

## How to verify

The [[theory/g0_cycles/L15420_the_law_of_the_balancing_field/_proof|proof]] separates truncation in
prime powers, primes, and offsets. Check that a uniform bound
for fixed offsets is used before a union bound. The
[[theory/g0_cycles/L15420_the_law_of_the_balancing_field/evidence/_index|finite checks]] compare the
differentiated series with prefix counting and test the strict
record cutoff.

## Roadmap

[[theory/g0_cycles/L15421_exceptional_horizons_and_all_critical_mixtures/_index|L15421]] treats exceptional horizons
and the positive moments of $A$ under an explicit hypothesis
on shifted primes. The present distributional limit needs no
such hypothesis.
