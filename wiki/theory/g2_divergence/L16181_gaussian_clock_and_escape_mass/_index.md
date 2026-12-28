---
name: theory/g2_divergence/L16181_gaussian_clock_and_escape_mass
desc: |
  A record clock has a Gaussian limit independent of its site.
  A tapered parity reading recovers escape density in fewer
  than five times the binary length in shortcut steps. At a
  Gaussian deadline the adaptive mean retains a known fraction.
tags: []
sources: []
id: L16181
statement: |
  Use T(2x)=x,T(2x+1)=3x+2 on positive integers, binary log,
  theta=log 3, gamma=1-theta/2, sigma=theta/(2 gamma^(3/2)),
  beta=2^(-14), A=2^24. Put x_i=T^i x, b_i=x_i mod 2 and
  D_t(x)=(1-beta)t-theta sum_{0<=i<t} b_i. For x>A let t_x
  maximize D from zero through first entrance into [1,A] inclusive
  or forever in its absence. It exists uniquely and y_x=x_{t_x}>A/2.
  Sample through X uniformly with n=log X or log x, or with weights
  1/x and n=log x, optionally restricting to odd starts and
  renormalizing. Omit x<=A. As X grows, for every set B of sites and
  fixed real c or +infinity the probability of y_x in B and
  t_x<=n/gamma+c sigma sqrt(n) tends to pi(B) Phi(c) for one
  probability pi and standard normal CDF Phi. Each nonempty set with
  x in B iff Tx in B for all x has positive density pi(B). Visitors to
  any positive site coprime to 3 have positive lower natural density.
  Escape to infinity has density rho, zero iff no start escapes,
  with rho<=1-2^(-(67+2*3^(2^160-1))).
  If all starts through F>=A are bounded, put J=floor(log F),
  B(j)=min(1,4096 j^(-3/2)). Count N_j integers y in [2^j,2^(j+1))
  above F with D_i(y)<=0 for 1<=i<=j, optionally deleting certified
  bounded sites. For any integer K>=J, rho and the number of escapes
  through X divided by X are bounded by
  2^157(sum_{J<=j<K} 2^(-j) N_j +64 B(K) 2^(-K/20))
  <=2^164 B(J) F^(-1/20).
  For a nonempty open arc I, J_I is the integral of squared modulus
  on I with normalized circle length. Set c_i=b_i times the product
  of 3x_l/(3x_l+1) over odd sites before i. For some fixed U_I>0
  put Z(a,h)=min(1,U_I J_I(sum_{i>=0} psi((i-a)/h)c_i z^i)),
  psi zero outside [1,8], one on [2,7], linear between. For integer
  h=h(n), sqrt(n)=o(h), h=o(n), a=floor(n/gamma), its mean tends
  to rho and mean square error against the escape indicator tends
  to zero. The final date is eventually below 5 ceil(n).
  For real fixed c, H=floor(n/gamma+c sigma sqrt(n)), h tending
  to infinity with h=o(sqrt(n)), look for the first s<=H with x_s<=n.
  Determine t_x by entrance or s+ceil(2 log n/beta)+1, whichever is
  earlier. Return zero if s is missing, certification exceeds H, or
  t_x+8h>H. Otherwise return Z(t_x,h). Its first two moments tend
  to rho Phi(c). The same limits hold with the same availability
  rule and J_E capped at one, tapering the c_i at relative dates
  i-t_x by a piecewise linear trapezoid with knots (k,0),(2k,1),
  (h-k,1),(h,0), zero elsewhere, k=ceil(sqrt(h)), if measurable E
  contains up to null sets a compact set of positive length admitting
  approximation at every large h by o(log h/log log h) arcs with
  symmetric difference of normalized length <=h^(-2).
  [map: shortcut T]
status: proved
tier: 0
depends_on:
- L16179
- L16180
created: 2026-12-27T10:48:46Z
updated: 2026-12-27T10:55:41Z
---

# theory/g2_divergence/L16181_gaussian_clock_and_escape_mass

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L16181_gaussian_clock_and_escape_mass/_proof|_proof]]: Remove one ternary digit by entropy and express the record array as a
fair convolution with summable signed sources. The normal limit
separates the clock from the record site. Use a predictor after the
record to recover escape mass on two schedules.

[[theory/g2_divergence/L16181_gaussian_clock_and_escape_mass/evidence/_index|evidence/]]: Check the record arithmetic, word and terminal counts, prefix
survival and the second differences of the two tapers.

***

**A tapered parity reading recovers the density of escape in
fewer than five times the binary length in shortcut steps. With
an adaptive observation at a Gaussian deadline, the mean retains
a known fraction of that density.**

## Statement

Use $T(2x)=x,T(2x+1)=3x+2$ on positive integers and binary logs.
Set
$$
 \theta=\log 3,\quad \gamma=1-\theta/2,\quad
 \sigma=\frac{\theta}{2\gamma^{3/2}},\quad
 \beta=2^{-14},\quad A=2^{24}.
$$
Write $x_i=T^i x$, $b_i=x_i\bmod2$ and
$D_t(x)=(1-\beta)t-\theta\sum_{0\le i<t}b_i$.

**(a) Date and site.** For $x>A$, maximize $D_t(x)$ from date
zero through first entrance into $[1,A]$ inclusive, or over all
dates if there is no entrance. The maximizing date $t_x$ exists
uniquely and $y_x=x_{t_x}>A/2$. Sample $A<x\le X$ uniformly
with $n=\log X$ or $n=\log x$, or proportionally to $1/x$ with
$n=\log x$. Each law also permits restricting to odd starts and
renormalizing. There is one probability $\pi$ on the sites such
that for every set $B$ of sites and fixed
$c\in\mathbb R\cup\{+\infty\}$, as $X\to\infty$,
$$
 \Pr\{y_x\in B,\ t_x\le n/\gamma+c\sigma\sqrt n\}
 \longrightarrow \pi(B)\Phi(c)
$$
with $\Phi$ the standard normal distribution function.

Every nonempty set $B$ with $x\in B\iff Tx\in B$ for all $x$
has positive natural and logarithmic densities equal to $\pi(B)$.
Visitors to each positive integer coprime to three have positive
lower natural density. In particular the density $\rho$ of the set
$\mathcal E=\{x:T^t x\to\infty\}$ vanishes exactly when
$\mathcal E$ is empty, and
$$
 \rho\le1-2^{-(67+2\cdot3^{2^{160}-1})}.
$$

**(b) Prefix counts.** Suppose all starts through $F\ge A$ have
bounded orbits. Put $J=\lfloor\log F\rfloor$ and
$B(j)=\min(1,4096j^{-3/2})$. Count in $N_j$ the integers
$y\in[2^j,2^{j+1})$ above $F$ with $D_i(y)\le0$ for every
$1\le i\le j$. One may delete any certified bounded sites.
Both $\rho$ and $\#(\mathcal E\cap[1,X])/X$ for every $X\ge1$
are bounded above, for any integer $K\ge J$, by
$$
 2^{157}\left(\sum_{j=J}^{K-1}2^{-j}N_j+
 64B(K)2^{-K/20}\right)
 \le 2^{164}B(J)F^{-1/20}.
$$

**(c) Fixed observation.** For measurable $E$ on the unit circle
use $J_E(H)=\int_E|H|^2dm$ with normalized length $m$. Put
$$
 c_i=b_i\prod_{0\le l<i,\ b_l=1}\frac{3x_l}{3x_l+1}.
$$
Let $\psi$ vanish outside $[1,8]$, equal one on $[2,7]$ and
interpolate linearly on the two remaining intervals. For every
nonempty open arc $I$ there is a fixed $U_I>0$ such that the
following holds for all the averages in (a). Use
$$
 Z(a,h)=\min\left(1,U_I J_I\left(
 \sum_{i\ge0}\psi((i-a)/h)c_i z^i\right)\right).
$$
For $a=\lfloor n/\gamma\rfloor$ and any positive integer
$h=h(n)$ with $\sqrt n=o(h)$ and $h=o(n)$,
$$
 \mathbb E Z(a,h)\to\rho,\qquad
 \mathbb E (Z(a,h)-1_{\mathcal E}(x))^2\to0.
$$
The last date $a+8h$ is below $5\lceil n\rceil$ for large $n$.

**(d) Adaptive observation.** Fix $c\in\mathbb R$, set
$H=\lfloor n/\gamma+c\sigma\sqrt n\rfloor$, and take positive
integer $h\to\infty$ with $h=o(\sqrt n)$. Find the first
$s\le H$ with $x_s\le n$. Certify $t_x$ by comparing scores
through entrance or $s+\lceil2\log n/\beta\rceil+1$, whichever
comes first. Return zero if no such $s$ occurs, certification
exceeds $H$, or $t_x+8h>H$. Otherwise return $Z(t_x,h)$. For this
output $V$ under each sampling rule in (a),
$$
 \mathbb E V\to\rho\Phi(c),\qquad
 \mathbb E V^2\to\rho\Phi(c).
$$
One can assign zero on any fixed finite initial range of starts.

The same two limits hold with the same availability rule if the
successful reading is replaced by
$$
 \min\left(1,J_E\left(\sum_{i\ge0}\psi_h(i-t_x)c_i z^i\right)\right).
$$
Here $k=\lceil\sqrt h\rceil$, and $\psi_h$ is piecewise linear
through $(k,0),(2k,1),(h-k,1),(h,0)$ and vanishes outside $[k,h]$.
Require that $E$ contain up to null sets a compact set of positive
length approximable for every sufficiently large $h$ by a union
of $o(\log h/\log\log h)$ arcs with symmetric difference of
normalized length at most $h^{-2}$.

## What it says

The record tracks the number of odd steps up to a stopping rule.
Its site and normalized date become independent. On the fixed
schedule the reading distinguishes bounded futures from escapes
with vanishing mean square error. Even with $c<0$ in (d), dividing
the average by $\Phi(c)$ recovers the full density.

## What it does not give

An unavailable observation in (d) gives no classification of that
start. The power estimate in (b) is vacuous at $F=2^{30}-1$.
The separate strict upper bound in (a) does not imply $\rho=0$.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]]
and
[[theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label/_index|L14131]]
give related density and clock results for tilted minima and first
visits. Here the mark comes from maximizing $D_t$ through entrance.
The variable split for a ternary digit has a precedent in
[[theory/models_computation/tao_power_rate/L15379_count_errors_with_an_explicit_deadline/_index|L15379]].
[[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index|L13795]]
gives stronger explicit visitor bounds, and
[[theory/models_computation/tao_power_rate/L15073_maximal_visit_sums_in_every_interval/_index|L15073]]
has stronger ineffective exponents. Part (b) retains the finite
prefix counts. The earlier working note on arc energy recovers the
density with a schedule ending at $41\lceil\log X\rceil$. Parts (c) and (d) locate the
observation relative to the Gaussian clock.

## Standing

Proved, tier 0. The statement and argument come from the working
note *Reflected poles, frequency windows with holes, and the
descent clock*. The card author derived the record limit by
counting parity words, proved tightness by octave estimates and
separated the two futures on finite sets of record sites. A
GPT-6.3 Astra reader independent of the source writer and the card
author examined the source argument and the accompanying code. The
reading used the finite calculations as inputs. No independent
verification record or formal proof is filed.

**Dependency roles.**
[[theory/g2_divergence/L16179_poles_from_reflected_cycles/_index|L16179]]
supplies the affine identity, parity coding and loss bound.
[[theory/g2_divergence/L16180_escape_energy_on_thin_windows/_index|L16180]]
supplies the predictor and its error argument on the plateau of
each taper.

## How to verify

Check the summability of the errors in the reverse counts, the
entrance cutoff and the time needed to certify the record.
From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L16181_gaussian_clock_and_escape_mass/evidence/main.py
~~~

The [finite checks](evidence/_index.md) test records, parity words,
survival counts and taper identities. They cannot establish the
limiting independence or determine the escape density.

## Roadmap

By (a) and (c), ruling out escape in
[[theory/spine_potential/L529_no_divergent_orbit/_index|L529]]
would follow from proving that the fixed mean tends to zero.
The observation formulas leave that estimate open.
