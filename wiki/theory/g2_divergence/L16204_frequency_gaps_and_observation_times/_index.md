---
name: theory/g2_divergence/L16204_frequency_gaps_and_observation_times
desc: |
  On a fixed escape, o(log N) approximating arcs at all large
  scales force growing energy. A Gaussian clock estimate allows
  earlier observations. A different sample of actual starts
  recovers the escape density with a shorter bounded reading.
tags: []
sources: []
id: L16204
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
  Escape to infinity has density rho, zero iff no start escapes.
  For uniform sampling (also odd), n=log X, the same joint probability
  is Phi(c)(pi(B)+O(n^(-1/150))) uniformly in B, |c|<=ln(n)/10 or
  c=+infinity. One may shift the finite deadline by O(n^.45).
  For a measurable set E, J_E is the integral of squared modulus
  on E with normalized circle length. Set c_i=b_i times the product
  of 3x_l/(3x_l+1) over odd sites before i. For every open nonempty arc I and some fixed U_I>0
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
  (h-k,1),(h,0), zero elsewhere, k=ceil(sqrt(h)), for E below with
  the all-length hypothesis or the local test at the window lengths.
  For uniform sampling, also odd, n=log X, c=-ln(n)/10,
  h=floor(n^(1/4)), each of the two moments divided once by Phi(c)
  tends to rho. With any fixed a<1/gamma the chance of t_x<=an
  tends to zero.
  On a fixed positive odd escape, take the first N coefficients
  c_i or all with factor exp(-i/N), optionally replacing c_i by b_i.
  For each 0<eps<1, J_E of this series is >> (log N)^(1-eps)
  if measurable E contains modulo null sets a compact K of positive
  measure approximable at every large N by o(log N) arcs with
  symmetric difference <=1/N. One can use E union its conjugate.
  Alternatively along lengths N let m=log N, d=floor(m/(10000 ln m)).
  Require unions U of o(d) arcs missing o(1) of K and measurable W with excess
  over E at most N^(-2). Outside o(d) equal grid cells of length 1/d,
  U minus W is covered up to null sets by intervals of length <=4m^(-12)
  with at most o(ln m) centers per grid cell.
  For uniform sampling through X restricted to k=Lj initial bits
  in j=floor((n-sqrt(n))/L) blocks of length L with one 1 among the
  first six positions per block from the right and all other bits zero,
  n=log X, L>=6 fixed integral or growing to infinity with L=o(n),
  the sample size is asymptotic to X 2^(-k)6^j. At k the site has law
  within O(2^(-sqrt(n))) in total variation of uniform on all positive
  integers prime to 3 through Y=X3^j/2^k. Restart the fixed reading
  at k resetting losses and using log Y. Its mean tends to rho with
  vanishing mean square error by date (1+theta/(L gamma)+o(1))n.
  [map: shortcut T]
status: proved
tier: 0
depends_on:
- L16203
created: 2026-12-27T11:51:33Z
updated: 2026-12-27T11:55:10Z
---

# theory/g2_divergence/L16204_frequency_gaps_and_observation_times

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L16204_frequency_gaps_and_observation_times/_proof|_proof]]: Move paired roots in a Fourier predictor to cover small gaps. Count
tilted records by removing a ternary digit and summing a fair array
with signed errors. Elementary logarithm separation gives a uniform
clock estimate. Compare uniform and selected inputs.

[[theory/g2_divergence/L16204_frequency_gaps_and_observation_times/evidence/_index|evidence/]]: Check record words, taper differences, time separation and reverse selectors.

***

**The record clock gives an early estimate of escape density by
averaging rare observations. Changing the sample of starts gives
an even shorter schedule with bounded readings.**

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
$\mathcal E$ is empty.

For uniform sampling, also relative to odd starts, with $n=\log X$,
the joint probability above equals
$$
 \Phi(c)\left(\pi(B)+O(n^{-1/150})\right)
$$
uniformly over all $B$ for $|c|\le(\ln n)/10$ or $c=+\infty$.
The estimate allows an additional $O(n^{0.45})$ shift of a finite
deadline. The error is absolute on the scale $\Phi(c)$, including
when $\pi(B)=0$.

**(b) Frequency sets.** Write $J_E(H)=\int_E|H|^2\,dm$ with
normalized circle length $m$. For a fixed positive odd start
$x$ that escapes put
$$
 c_i=b_i\prod_{0\le l<i,\ b_l=1}\frac{3x_l}{3x_l+1},\qquad
 F(z)=\sum_{0\le i<N}c_i z^i\quad\text{or}\quad
 F(z)=\sum_{i\ge0}e^{-i/N}c_i z^i.
$$
Suppose measurable $E$ contains, modulo null sets, a compact
$K$ of positive measure. At every large integer $N$ assume some
union of $o(\log N)$ arcs differs from $K$ in measure by at most
$1/N$ in symmetric difference. For $0<\epsilon<1$,
$$
 J_E(F)\gg_{K,x,\epsilon}(\log N)^{1-\epsilon}.
$$
Either series may use $b_i$ in place of $c_i$. The hypotheses
can instead apply to $E\cup\overline E$ with complex conjugation.

An alternative local test suffices along selected lengths. Put
$m_0=\log N$, $d=\lfloor m_0/(10000\ln m_0)\rfloor$. Require a
union $U$ of $o(d)$ arcs and measurable $W$ satisfying
$m(K\setminus U)=o(1)$ and $m(W\setminus E)\le N^{-2}$.
Outside $o(d)$ cells of the equal $d$-grid, cover $U\setminus W$
up to null sets by intervals of length at most $4m_0^{-12}$
with at most $o(\ln m_0)$ centers per grid cell uniformly.

**(c) Fixed observation.** Use the original $c_i$ for every start
in (a), including bounded orbits.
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
Require the all-length approximation in (b), or the local test at
the window lengths $N=h$.

For uniform starts, also relative to odd starts, take $n=\log X$,
$c=-(\ln n)/10$ and $h=\lfloor n^{1/4}\rfloor$. Both readings give
$$
 \mathbb E V/\Phi(c)\to\rho,\qquad
 \mathbb E V^2/\Phi(c)\to\rho.
$$
For every fixed $a<1/\gamma$ the probability that $t_x\le an$
tends to zero.

**(e) A different sample.** Put $n=\log X$. Take an integer
$L\ge6$, fixed or tending to infinity with $L=o(n)$. Set
$j=\lfloor(n-\sqrt n)/L\rfloor$, $k=Lj$, $Y=X3^j/2^k$.
Keep the starts $1\le x\le X$ whose first $k$ parity bits, read
from the right in blocks of length $L$, have exactly one odd
departure per block, among its first six positions. Their number
is asymptotic to $X2^{-k}6^j$. For the uniform law on this sample,
$x_k$ is within $O(2^{-\sqrt n})$ in total variation of uniform
on all positive integers through $Y$ coprime to three, including
even ones.

Restart (c) from $x_k$ with loss product reset to one and parameter
$\log Y$. The mean tends to $\rho$ and the mean square error against
the original escape indicator tends to zero by date
$$
 k+\gamma^{-1}\log Y+o(\log Y)
 =\left(1+\frac{\theta}{L\gamma}+o(1)\right)n.
$$
For $L=6$ this is below $2.274n$ eventually. For growing $L$ the
sample has size $X^{o(1)}$.

## What it says

An example for (b) starts with a closed arc of length $1/2$ and
at stage $j\ge1$ removes from each parent a central open gap of
length $2^{-(j+4)2^j}$. The compact remainder has positive measure
and empty interior. In (d) one divides each raw moment by the
Gaussian probability once. In (e) the allowed parity words change
the population while the trajectory still uses the ordinary map.

## What it does not give

No assertion covers every positive-measure frequency set on every
escape. The early normalized readings in (d) have no bounded
variance guarantee. The shorter date in (e) does not extend to
uniform sampling of all starts by this argument.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label/_index|L14131]]
gives a related clock law for other marks.
[[theory/models_computation/tao_power_rate/L14719_rate_of_the_label_law_for_every_offset/_index|L14719]]
already controls labels without a deadline. The contribution in
(a) is the uniform error on a moving Gaussian probability scale.
The earlier working note on thin windows and the descent clock
uses $o(\log N/\log\log N)$ arcs at error $N^{-2}$ and a fixed
Gaussian parameter. No positive-measure subset of the example
above admits that arc count at all large lengths. The gain comes
from the arc count, since one can reindex the error alone.

## Standing

Proved, tier 0. The [proof](_proof.md) develops the paired roots
and Gaussian estimates from the notes on frequency gaps and the
descent clock, and derives the observation rules. A GPT-6.3 Astra
reader independent of the source and card writers examined the
source argument and verifier logic, taking the finite separation
mesh and rational comparisons as inputs. No formal verification
is claimed.

**Dependency roles.**
[[theory/g2_divergence/L16203_visibility_of_reflected_phases/_index|L16203]]
supplies the shortcut affine identity, parity coding and bound
on the loss along distinct odd departures.

## How to verify

Check the paired roots near small gaps, the truncation relative
to the Gaussian tail and the three possible lifts at each block.
From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L16204_frequency_gaps_and_observation_times/evidence/main.py
~~~

The [finite checks](evidence/_index.md) cover parity words,
records, taper coefficients, logarithmic separation and block
selection. They cannot decide the limiting escape density.

## Roadmap

By (a) and (d), proving the early normalized mean tends to zero
would resolve
[[theory/spine_potential/L529_no_divergent_orbit/_index|L529]].
The relative error does not supply that estimate.
