---
name: theory/models_computation/tao_power_rate/L16208_uncertainty_of_long_gap_records
desc: |
  On a simple odd record starting at polynomial height, the
  total empirical gap entropy given a residue grows at least
  as the square of the logarithm of the length, even at the
  first power of three at least that length.
tags: []
sources: []
id: L16208
statement: |
  Consider positive odd records 2^g_i x_(i+1)=3x_i+1 with N
  positive gaps, total S, distinct departures, distinct arrivals
  and lg x_0=O(lg(2N)), lg=log2. This includes fixed escaping
  prefixes and growing least laps rotated to the minimum. Put
  k>=1, m=3^(k-1), D=lg N, theta=lg 3, h=h2(1/theta), using
  binary entropy. Let G=N H(g_i | x_i mod m) empirically.
  Sample Z uniformly by date from all S shortcut outputs and
  set A=S H(parity Z | Z mod 3^k). Let E count the fewest
  parity errors by one table on those residues. Let R count
  positive gap assignments of total S to labelled source tokens
  mod m producing the arrival histogram mod 3^k by the same
  congruence. Then G<=A<=S h2(E/S)<=E lg(e S/E), zero at E=0.
  As N tends to infinity require limsup lg m/D<=sigma<1/h.
  For F_sigma=(1-h sigma)^2/(2 lg theta), liminf G/D^2>=F_sigma,
  liminf E/D>=F_sigma, liminf lg R/D^2>=F_sigma/2, the last improved to F_sigma
  if 3^k=o(D). For N<=m<3N eventually G>3D^2/1600.
  If at least (delta-o(1))N arrivals have size <=N^(B+o(1)),
  B>0, 0<delta<=1, then delta<=Bh and for
  sigma<delta/h, liminf G/N>=theta(delta-h sigma)/(B-sigma).
  At B=2 and delta=sigma=1 eventually G/N>.079 and E/S>1/200.
  On a fixed escape put v=limsup lg x_j/j. The bound F_sigma for G
  can use theta/(theta-v) instead of theta inside the logarithm,
  giving infinity for v=0. If lg x_j<=(C+o(1))j^gamma with C>0
  and 0<gamma<1, put c=theta(1-h sigma)/(C(1-gamma)).
  Then liminf G/(N^(1-gamma)D)>=c and liminf E/N^(1-gamma)
  >=c/gamma. [map: shortcut T]
status: proved
tier: 0
depends_on: [L16207]
created: 2026-12-27T11:52:43Z
updated: 2026-12-27T11:55:10Z
---

# theory/models_computation/tao_power_rate/L16208_uncertainty_of_long_gap_records

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16208_uncertainty_of_long_gap_records/_proof|_proof]]: Encode distinct endpoints using a short history and fitted gap laws.
Average overlapping windows and bound the minimum on a lap with
a rational integral. Edited escapes illustrate the role of the rule.

[[theory/models_computation/tao_power_rate/L16208_uncertainty_of_long_gap_records/evidence/_index|evidence/]]: Check ternary gap codes, window weights, integer estimates for
the classification bound and edited trajectories.

***

**Even for $N\le m<3N$ possible source residues, two
histograms and the total duration leave more
than polynomially many gap assignments on long simple
records starting at polynomial height.**

## Statement

Use the shortcut $T(x)=x/2$ on evens and $(3x+1)/2$ on odds.
Take records of $N$ consecutive odd returns
$$
 2^{g_i}x_{i+1}=3x_i+1,\quad 0\le i<N,\qquad S=\sum_i g_i,
$$
with positive odd integers $x_i$ and positive integer gaps.
Require distinct departures $x_0,\ldots,x_{N-1}$, distinct
arrivals $x_1,\ldots,x_N$, and $\lg x_0=O(\lg(2N))$, where
$\lg=\log_2$. This includes prefixes of a fixed escape and
primitive nontrivial laps rotated to their minimum. The
minimum is below $N^{16}$ for all sufficiently large such
laps, with no explicit onset here.

Take $k\ge1$ integral, $m=3^{k-1}$, and $D=\lg N$. Let
$\theta=\lg 3$, $h=h_2(1/\theta)<19/20$, where $h_2$ is
binary entropy in bits. Draw $i$ uniformly among $N$ gaps
and $Z$ uniformly by date among all $S$ shortcut outputs.
Write
$$
 G_k=N H(g_i\mid x_i\bmod m),\qquad
 A_k=S H(Z\bmod2\mid Z\bmod 3^k).
$$
Let $E_k$ count the fewest errors predicting the parity of
those $S$ outputs by one table on their residues modulo $3^k$.
The table can be fitted separately on each entire record.
Let $R_k$ count assignments of positive gaps of total $S$
to the individually labelled departures modulo $m$ that
give the prescribed arrival histogram modulo $3^k$ via
the return congruence. Ignore the order and pairing.
Then, with the last bound zero at zero errors,
$$
 G_k\le A_k\le S h_2(E_k/S)\le E_k\lg(e S/E_k).
$$

**Precision.** As $N\to\infty$ let $k$ vary subject to
$$
 \limsup\frac{\lg m}{D}\le\sigma<\frac1h,\qquad
 F_\sigma=\frac{(1-h\sigma)^2}{2\lg\theta}.
$$
Then
$$
 \liminf\frac{G_k}{D^2}\ge F_\sigma,\qquad
 \liminf\frac{E_k}{D}\ge F_\sigma,\qquad
 \liminf\frac{\lg R_k}{D^2}\ge F_\sigma/2.
$$
The last lower bound improves to $F_\sigma$ when $3^k=o(D)$,
including fixed precision. For $N\le m<3N$ one may take
$\sigma=1$, giving $G_k>3D^2/1600$ eventually.

**Polynomial heights.** Suppose at least $(\delta-o(1))N$
of the arrivals have size at most $N^{B+o(1)}$, for fixed
$B>0$ and $0<\delta\le1$. Then $\delta\le Bh$. Under the
stronger restriction $\sigma<\delta/h$,
$$
 \liminf\frac{G_k}{N}\ge
 \frac{\theta(\delta-h\sigma)}{B-\sigma}.
$$
For $B=2$ and $\delta=\sigma=1$, eventually $G_k/N>0.079$
and $E_k/S>1/200$.

**Slower escape.** On a fixed escape set
$v=\limsup_{j\to\infty}(\lg x_j)/j\in[0,\theta-1]$.
Under the original precision condition,
$$
 \liminf\frac{G_k}{D^2}\ge
 \frac{(1-h\sigma)^2}{2\lg(\theta/(\theta-v))},
$$
interpreted as infinity at $v=0$. If
$\lg x_j\le(C+o(1))j^\gamma$ for fixed $C>0$ and
$0<\gamma<1$, set $c_\gamma=\theta(1-h\sigma)/(C(1-\gamma))$.
Then
$$
 \liminf\frac{G_k}{N^{1-\gamma}D}\ge c_\gamma,\qquad
 \liminf\frac{E_k}{N^{1-\gamma}}\ge c_\gamma/\gamma.
$$

## What it says

A block of gaps fixes the arrival modulo a power of three
whose exponent is the block length. Distinct arrivals below
that power require distinct words. The [proof](_proof.md)
assigns the first $k-1$ letters a geometric law, then uses
the fitted gap table. Weighting overlapping blocks by
reciprocal starting dates limits how often they charge
each prediction.

## What it does not give

The condition $m\ge N$ alone would allow a table that
identifies every departure. Sufficiently fine residues
even give $R_k=1$. The many assignments at coarser
precision need not be integer trajectories in any order.
Neither escape nor an extra cycle is excluded.

## What was on file and what is new

[[theory/g0_cycles/L15910_odd_marks_and_residue_peaks/_index|L15910]](a)
already implies a polynomial bound on the cycle minimum by
comparison with the sum of logarithmic corrections.
[[theory/g2_divergence/L14393_dense_visits_with_capped_corrections/_index|L14393]]
gives a stronger restriction on polynomial heights alone at
its inputs. Here the elementary height arguments support
lower bounds on fitted gap entropy, parity errors, and route
counts even when the residue alphabet can outnumber the gaps.

## Standing

Proved, tier 0. The source is a working argument on coding
long odd records. The card author derived the distinct-word
bound, harmonic overlap coefficient, partial-height threshold,
and conversion to errors. A GPT-6.3 Astra reader independent
of the source and card writers examined the source argument,
including the integral estimate and its finite arithmetic
inequalities. No ordinary trajectory verification floor is used.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L16207_bridges_and_integer_routes/_index|L16207]]
identifies the output entropy and bounds the integer count
in terms of it. The height comparisons above are independent
of the proof.

## How to verify

Check which terminal heights make the word code injective,
then sum over windows before taking limits. From the
repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16208_uncertainty_of_long_gap_records/evidence/main.py
~~~

The [finite checks](evidence/_index.md) cover window costs,
classifier inequalities, arithmetic for the cycle bound,
and altered trajectories. They do not sample an escape.

## Roadmap

To apply these bounds to
[[theory/spine_potential/L529_no_divergent_orbit/_index|L529]],
one would still need an incompatible upper bound on actual
escaping prefixes. A bound for the independent reference
process alone would leave the fitted empirical laws open.
