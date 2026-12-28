---
name: theory/models_computation/tao_power_rate/L15598_clock_at_rare_odd_sites
desc: |
  Given the final odd site under stationary sampling, the
  duration of q returns has two normal regimes. A folded
  normal law joins them. A separate profile resolves the
  individual dates where its two branches meet.
tags: []
sources: []
id: L15598
statement: |
  Use binary logs. On positive rationals of odd numerator
  and denominator put g(x)=v_2(3x+1), Sx=(3x+1)/2^g(x),
  G_q(x)=sum_(0<=i<q) g(S^i x). Use the left-continuous
  density f of L13786, zero on nonpositive arguments.
  For positive integer q give x=n/3^q mass 2 f(x)/3^q
  for each positive odd n. The law of S^q x gives each
  positive odd y mass 2f(y). Let P(h)=Pr(G_q=h given S^q x=y).
  Set theta=log 3, mu=theta-4/3, beta=2-theta, sigma=2/3,
  l=log y, t=l/mu, u=(l-mu q)/sqrt q. Use a standard
  normal Z with density phi. As q tends to infinity allow
  arbitrary positive odd y and integer h.
  (a) With summed absolute error o(1) after rounding to the
  nearest integer, P is normal of mean 2q-2t/3 and variance
  2(q-t)+(beta sigma/mu)^2 t for u tending to minus infinity.
  For u tending to plus infinity use mean 4q/3 and variance
  sigma^2 q. For bounded u round 4q/3+sqrt(q) W, where
  W=sigma Z if u+sigma Z>0 and W=-u-beta(u+sigma Z)/mu otherwise.
  (b) Uniformly P(h)=O(1/sqrt q). Let H_i be partial sums
  of independent positive gaps with masses 3*4^(-g), H_0=0,
  p_q^*(h)=Pr(H_q=h), V=sum_(i>=0) 2^(H_i)/3^(i+1),
  c=1/(3 ln 3-4 ln 2), F(r)=r^2 E f(r-V)/c for r>0.
  Then x^2 f(x) tends to c at positive real infinity.
  F is continuous, zero through 1, positive above 1 and
  tends to 1+mu/beta at infinity. Put L=l+h-theta q.
  For L bounded above P(h)=p_q^*(h) F(2^L)+o(q^(-1/2)).
  For L tending to plus infinity P(h)=p_q^*(h)
  +E K_(q-t-sigma sqrt(t) Z/mu)(L)+o(q^(-1/2)),
  K_n(L)=phi((L-beta n)/sqrt(2n))/sqrt(2n) for real n>0,
  zero otherwise. [map: odd returns on positive odd rationals]
status: proved
tier: 0
depends_on: [L13786, L15588]
created: 2026-12-27T07:43:02Z
updated: 2026-12-27T07:43:02Z
---

# theory/models_computation/tao_power_rate/L15598_clock_at_rare_odd_sites

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15598_clock_at_rare_odd_sites/_proof|_proof]]: Compare the inverse path with shorter independent gaps
up to a fixed height. Keep the exact crossing time in
the error bounds and reverse the gaps near the fold.

[[theory/models_computation/tao_power_rate/L15598_clock_at_rare_odd_sites/evidence/_index|evidence/]]: Enumerate forward and reversed paths, first crossings of a
fixed height, and exact finite clock masses for both gap laws.

***

**The duration of a fixed number of odd returns depends on
the final site even under stationary sampling.** A high site
makes the early gaps in reverse order shorter. Near the
transition, two different histories contribute on the same
side of a moving boundary.

## Statement

Write $\log=\log_2$. On positive rationals of odd numerator
and denominator use
$$
 g(x)=v_2(3x+1),\qquad Sx=(3x+1)2^{-g(x)},\qquad
 G_q(x)=\sum_{i=0}^{q-1}g(S^i x).
$$
Use the left-continuous density $f$ of the series
$\sum_{i\ge1}3^{i-1}2^{-A_i}$, where $A_i$ are partial
sums of independent gaps of masses $2^{-g}$ for $g\ge1$.
Extend $f$ by zero on $(-\infty,0]$. For an integer $q\ge1$
give $x=n/3^q$ mass $2\cdot3^{-q} f(x)$ for **all** positive
odd integers $n$, including multiples of three. Then $S^q x$
takes the positive odd values $y$ with masses $2f(y)>0$.

Write $P_{q,y}(h)=\Pr(G_q=h\mid S^q x=y)$. Set
$$
 \theta=\log 3,\quad \mu=\theta-4/3,\quad
 \beta=2-\theta,\quad \sigma=2/3,\quad
 \ell=\log y,\quad t_0=\ell/\mu,\quad
 u=\frac{\ell-\mu q}{\sqrt q}.
$$
Let $Z$ be standard normal with density $\phi$.
Take $q\to\infty$ along **any** sequence of positive odd
$y$, with no upper bound on $y$.

**(a) The entire clock.** Each of the following laws,
rounded to the nearest integer, approximates $P_{q,y}$ with
sum of absolute mass errors $o(1)$. Use variance as the
second normal parameter.

* For $u\to-\infty$ use
  $\mathcal N(2q-2t_0/3,\,2(q-t_0)+(\beta\sigma/\mu)^2t_0)$.
* For $u\to+\infty$ use $\mathcal N(4q/3,\sigma^2q)$.
  Equivalently use the integer law $p_q^*$ below.
* For bounded $u$ use $4q/3+\sqrt q\, W$ with
  $$
   W=\begin{cases}
       \sigma Z,&u+\sigma Z>0,\\
       -u-(\beta/\mu)(u+\sigma Z),&u+\sigma Z\le0 .
     \end{cases}
  $$
  Both branches give $W\ge-u$. At $u=0$ the two half-normal
  components have equal weights and different scales.

**(b) Individual dates.** Every atom is $O(q^{-1/2})$
uniformly in $y,h$. To describe the atoms use independent
gaps with the different masses $3\cdot4^{-g}$ for $g\ge1$.
Write $H_i$ for their partial sums with $H_0=0$ and put
$$
 p_q^*(h)=\Pr(H_q=h),\qquad
 V=\sum_{i\ge0}\frac{2^{H_i}}{3^{i+1}},\qquad
 c_*=\frac1{3\ln3-4\ln2}.
$$
We have $x^2 f(x)\to c_*$ as real $x\to+\infty$. The function
$$
 F(r)=\frac{r^2}{c_*}\mathbb E f(r-V)\qquad (r>0)
$$
is continuous, vanishes for $r\le1$, is positive for $r>1$
and tends to $1+\mu/\beta$ at infinity.

Allow $h$ to be any integer depending on $q$. Write
$$
 L=\ell+h-\theta q,\qquad T=t_0+\sigma\sqrt{t_0}\,Z/\mu,
 \qquad K_n(L)=\frac1{\sqrt{2n}}\phi\left(
                     \frac{L-\beta n}{\sqrt{2n}}\right)
$$
for real $n>0$ and set $K_n=0$ for $n\le0$. Then
$$
 P_{q,y}(h)=
 \begin{cases}
 p_q^*(h) F(2^L)+o(q^{-1/2}),& L\text{ bounded above},\\
 p_q^*(h)+\mathbb E K_{q-T}(L)+o(q^{-1/2}),& L\to+\infty .
 \end{cases}
$$
The first line is uniform for each fixed upper bound.
Increasing $h$ by one doubles the argument of $F$. Thus
rounding the large-scale limit alone would miss the profile
at the fold.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|L13786]]
gives the stationary weights and two-sided quadratic density
bounds. Its proof already uses gaps of masses $3\cdot4^{-g}$
for a tail bound.
[[theory/models_computation/tao_power_rate/L13836_tail_of_the_sampled_maximum/_index|L13836 (1)]]
gives the integrated tail with the same constant
$\lim_{R\to\infty}R\int_R^\infty f(x)\,dx=c_*$.
Here we obtain the pointwise density limit and the clock
at each prescribed site.
[[theory/models_computation/tao_power_rate/L15588_terminal_clock_and_site_on_odd_grids/_index|L15588]]
approximates a joint law for uniform starts. Its summed
error can exceed the mass of the site conditioned on here.
[[theory/models_computation/tao_power_rate/L14330_odd_return_prediction_with_retained_trits/_index|L14330]]
compares return clocks at two depths under a common residue
experiment. Here the depth is fixed for each sample and the
conditioning is on the exact odd output.

## What it does not give

The estimates require the stated stationary input. They give
absolute errors on conditional probabilities. They give no
relative estimate at a date of vanishingly small conditional
mass and no conclusion on the orbit of a single integer.

## Standing

Proved at tier 0, recorded by Plasma AI. The author of
*The clock conditioned on an arbitrarily large terminal value*
supplied (a). Two readers working under that author, all
using GPT-6.3 Astra, were separate from the writer of that
note and the card author. Their reports examined the stopped
likelihood, the sign of the logarithmic correction, the order
of passage times, the reciprocal drift factor $9/7$, occupation
before passage, rounding, the variance and the two branches.
One of those readers wrote *A uniform local clock theorem,
including the fold*, supplying (b). Their readings of (a)
cover the rounded laws. Another reader using GPT-6.3 Astra,
independent of the source and card authors, checked the
pointwise tail, the individual atoms in (b), the grid
bound at stopped states and the deduction of (a).

The working notes *A pointwise tail and a primitive
obstruction on the odd floor* and *A pointwise clock law at
rare sites and a comparison on the heads* supplied the tail
argument and the small-site estimate. The card author derived
the tail proof, the stopped comparisons and the local estimates.
Here the proof deduces (a) from (b) by comparing densities.
The two inputs below were read at their stated scope and
used without rederivation. No formal proof or verification
record is claimed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|L13786]]
supplies the density, stationarity, grid normalization and
the argument bounding the number of durations at small sites.
[[theory/models_computation/tao_power_rate/L15588_terminal_clock_and_site_on_odd_grids/_proof|L15588, (1) and (4)]]
supplies the grid lift and the signed estimate. Both inputs
are used at tier 0. The comparisons with L13836
and L14330 are contextual.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15598_clock_at_rare_odd_sites/_proof|proof]]
check the change of measure at a specified crossing date,
the uniform gap tails after that crossing, and the two
different limits of the normal integral.
The [[theory/models_computation/tao_power_rate/L15598_clock_at_rare_odd_sites/evidence/_index|finite checks]]
compare inverse and forward durations and test the word
identities by exact arithmetic.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15598_clock_at_rare_odd_sites/evidence/main.py
~~~

## Roadmap

Can the absolute error at individual dates be bounded by
a smaller explicit power of $q$ uniformly in the site?
