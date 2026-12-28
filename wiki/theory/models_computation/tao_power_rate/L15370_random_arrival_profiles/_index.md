---
name: theory/models_computation/tao_power_rate/L15370_random_arrival_profiles
desc: |
  Prescribing a power of two in the first lift leaves a random
  arrival curve even though eventual visit fractions concentrate.
  Coalescing Brownian motions give all mixed moments under the
  Subspace Theorem. One positive variance bound needs no such input.
tags: []
sources:
  - "P. Corvaja and U. Zannier, On the length of the continued fraction for values of quotients of power sums (2005), p. 741, finite-place rational Subspace Theorem"
  - "J.-H. Evertse and R. G. Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), (1.1)"
id: L15370
statement: |
  Use positive T(2u)=u, T(2u+1)=3u+2, binary logs, theta=log 3,
  gamma=1-theta/2, sigma=theta/(2 sqrt(gamma)). Let H_y be first
  time at y including date zero, infinite on a miss, J_t the odd
  count before t, d_y the natural visit density, and rho=d_1.
  For positive integers n,K with n tending to infinity and K/n
  tending to a positive finite constant, set V=2^n, D=16n, R=2^K V,
  q=2^(D+K)+1, L=n+D+K, S=n+L-gamma D. Draw c uniformly among
  integers 0<=c<R/8. At c sample all V integers v with
  qV<=x=qv+2^D c<2qV uniformly. Write F_(y,c)(z) for the sample
  fraction with gamma H_y(x)<=L+z sigma sqrt(S).
  Assume the finite-place rational Subspace Theorem for (a),(b).
  Both also allow c in any one class r mod M for odd M>=1 with
  log M=o(n), optionally with gcd(c,q)=1 if gcd(r,gcd(M,q))=1.
  (a) Put a=lim sqrt(gamma K/S), b=lim sqrt(n/(gamma K)),
  d=lim sqrt((n+(1-gamma)(D+K))/S). For any fixed finite list
  of pairs (y_i,z_i), y_i positive integers and z_i real, with
  repetitions allowed,
  E_c product_i F_(y_i,c)(z_i) tends to
  (product_i (rho d_(y_i))) E product_i Phi((z_i-a B_i(1))/d).
  Phi is the standard normal CDF. The B_i are standard Brownian
  motions from b times independent standard normals, independent
  up to meeting and moving together thereafter. Convergence is
  uniform on compact threshold sets. Mean tends to rho d_y Phi(z)
  and variance has a positive limit at finite z if d_y>0.
  More precisely, h(t) rounds D/2+t sqrt(n/gamma)/2 to the nearest
  integer in [0,D], ties up. Put c_0=c mod 2^K in [0,2^K) and
  Z_j=2(j+J_K(3^j c_0+1)-(D+K)/2)/sqrt(K).
  On each compact z interval F_(y,c)(z) differs from
  rho d_y integral Phi((z-a Z_(h(t)))/d) dPhi(t)
  by o(1) in expected supremum norm for fixed y.
  (b) For any fixed finite set E of positive sites let G_E
  record the first site in E visited, or on a miss the component
  under meetings at possibly different times. The sample law of
  (G_E(v),G_E(x)) tends in mean squared total variation over c to
  two independent copies of the limiting law for uniform positive
  starts through Y as Y grows. The fraction ever hitting y from x
  tends to d_y in mean square.
  (c) Without the Subspace Theorem, for K=2^200 D and unrestricted
  c, liminf Var_c F_(1,c)(0) >= 2^(-36) rho^4.
  [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L14125, L14130, L14131, L14135, L15360, L15361, L15369]
created: 2026-12-26T09:40:41Z
updated: 2026-12-26T09:40:41Z
---

# theory/models_computation/tao_power_rate/L15370_random_arrival_profiles

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15370_random_arrival_profiles/_proof|_proof]]: Group the earlier counts before using the shared low bits.
Fourier cancellation removes a translation in each group.
Transfer the remaining deadline and take a coalescing limit.
For eventual labels use a separate comparison of two starts.

[[theory/models_computation/tao_power_rate/L15370_random_arrival_profiles/clock_bins|clock_bins]]: Center an interval test for the first visit time at one.
Its Fourier sums are small on each odd progression of
subpower modulus. This permits averaging against an arbitrary
translated array in mean square.

[[theory/models_computation/tao_power_rate/L15370_random_arrival_profiles/evidence/_index|evidence/]]: Check the clipped progression, agreement in both site and
adjusted count, the deadline shift, the Fourier identities
on odd classes and the elementary variance constants.

[[theory/models_computation/tao_power_rate/L15370_random_arrival_profiles/shared_bits|shared_bits]]: A block of the low intercept digits produces a positive lower
bound for the variance of the fraction arriving by the central
date. At a large fixed slope exponent a short block suffices.

***

**Under the Subspace Theorem the fraction reaching one
by a central deadline has positive limiting variance for
these lifts. The fraction ever reaching one concentrates.**

## Statement

On positive integers take $T(2u)=u$, $T(2u+1)=3u+2$. Write
$H_y$ for the first time at $y$, including time zero and taking
value $\infty$ on a miss. Let $J_t$ count the odd departures
before date $t$. Write $d_y$ for the natural density visiting
$y$ and $\rho=d_1>0$. Use binary logarithms and set
$$
 \theta=\log 3,\qquad \gamma=1-\theta/2,\qquad
 \sigma=\frac{\theta}{2\sqrt\gamma}.
$$

Let $n,K$ be positive integers with $n\to\infty$ and
$K/n\to\kappa\in(0,\infty)$. Put
$$
 \begin{aligned}
 V&=2^n,\quad D=16n,\quad R=2^K V,\quad q=2^{D+K}+1,\\
 L&=n+D+K,\qquad S=n+L-\gamma D.
 \end{aligned}
$$
Draw only the integer $c$, uniformly in $[0,R/8)$. At each
$c$ take the uniform sample of all $V$ integers $v$ satisfying
$$
 x=v+2^D(2^K v+c)=qv+2^D c,\qquad qV\le x<2qV .
$$
This is a whole residue class in the interval. Use the
following notation for the index interval and for the count
and endpoint from $v$ at date $D$.
$$
 I_c=[V-2^D c/q,2V-2^D c/q),\qquad
 j_v=J_D(v),\quad y_v=T^D v .
$$
Write $\Pr_c$ for sample probability at fixed $c$ and
$\mathbb E_c$ for expectation over intercepts. Set
$$
 F_{y,c}(z)=\Pr_c\big(\gamma H_y(x)\le L+z\sigma\sqrt S\big).
$$

Parts (a) and (b) assume the finite-place rational Subspace
Theorem. Both allow restriction to $c\equiv r\bmod M$ for any
odd $M\ge1$ with $\log M=o(n)$. One may also require
$\gcd(c,q)=1$ if $\gcd(r,\gcd(M,q))=1$. Use $M=1$ for
coprimality alone.

**(a) Central deadlines.** Define positive constants by
$$
 \begin{aligned}
 a^2&=\lim\frac{\gamma K}S,\qquad
 b^2=\lim\frac{n}{\gamma K},\\
 d^2&=\lim\frac{n+(1-\gamma)(D+K)}S .
 \end{aligned}
$$
Let $\Phi$ be the standard normal distribution function. For
any fixed finite list of positive integers $y_i$ and real
$z_i$, repetitions allowed, start Brownian particles $B_i$ at
$b$ times independent standard normal variables. They move as
independent standard Brownian motions until they meet. Particles
that meet stay together and move as one from then on. Then
$$
 \mathbb E_c\prod_i F_{y_i,c}(z_i)
 \longrightarrow
 \left(\prod_i(\rho d_{y_i})\right)
 \mathbb E\prod_i\Phi\left(\frac{z_i-aB_i(1)}d\right).
 \tag{1}
$$
Convergence is uniform on compact sets of thresholds. The
mean tends to $\rho d_y\Phi(z)$. For every finite $z$ the
variance tends to a strictly positive number if $d_y>0$.

The low $K$ bits of $c$ suffice for a common approximation to
the curves. Let $c_0$ be the least nonnegative residue modulo
$2^K$ and let $h(t)$ be the nearest integer in $[0,D]$ to
$D/2+t\sqrt{n/\gamma}/2$, taking the larger integer at a tie.
Put
$$
 \begin{aligned}
 Z_j&=\frac{2}{\sqrt K}
 \left(j+J_K(3^j c_0+1)-\frac{D+K}{2}\right),\\
 P_n(z,c_0)&=\int_{\mathbb R}
 \Phi\left(\frac{z-aZ_{h(t)}}d\right)\,d\Phi(t).
 \end{aligned}
$$
For fixed $y$ and $A>0$,
$$
 \mathbb E_c\sup_{|z|\le A}
 \big|F_{y,c}(z)-\rho d_y P_n(z,c_0)\big|\to0 .
 \tag{2}
$$

**(b) Eventual visits.** For a fixed finite set $E$ of positive
integers let $G_E$ be the first site visited in $E$, including
date zero. On a miss record the component as a separate kind
of label. Two paths are in one component if they meet, possibly
at different dates. Write $\mu_E$ for the limiting law for
uniform positive starts through $Y$ as $Y\to\infty$.
For sample law $\mathcal L_c$ and total variation measured
by the supremum over events,
$$
 \mathbb E_c\, d_{\rm TV}
 \big(\mathcal L_c(G_E(v),G_E(x)),\mu_E\otimes\mu_E\big)^2\to0 .
 \tag{3}
$$
In particular $\Pr_c(H_y(x)<\infty)$ tends to $d_y$ in mean
square over $c$.

**(c) Elementary variance.** Without the Subspace Theorem, for
$K=2^{200}D$ and unrestricted $c$,
$$
 \liminf_{n\to\infty}\operatorname{Var}_c F_{1,c}(0)
 \ge 2^{-36}\rho^4 .
 \tag{4}
$$

## What it says

The limiting mean at a fixed standardized deadline agrees
with that of the first lift in
[[theory/models_computation/tao_power_rate/L15361_independent_samples_from_one_progression/_index|L15361(b)]].
That result draws the multiplier as well as the intercept.
Here a single choice of multiplier at each size makes the
deadline fractions fluctuate even as the sample size grows.
A bounded fraction converging in probability to a constant
would have variance tending to zero. Thus (4) alone rules out
extending the concentration in that time law to every
prescribed multiplier in its large range.

In (1) repeated entries give every mixed moment. They determine
the limiting law of each finite vector of fractions, since
polynomials approximate continuous functions on a compact cube.
The random variation in (2) comes from one common set of parity
counts for the whole sample. The formula uses only finitely
many Brownian paths for each moment.

## What it does not give

The approximation is on bounded standardized time intervals.
Letting $z$ grow after the limit in the mean gives $\rho d_y$.
The eventual mass is $d_y$. The argument does not decide
whether $\rho=1$. It also gives no limit for each individually
chosen intercept or for unrestricted growing lists of targets.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15369_prescribed_sparse_moduli/_index|L15369]]
uses a reflected prefix with modulus $2^D b-1$ and retains
the reflected count and endpoint for the eventual label law.
The positive prefix here gives a different law at central
deadlines. With the multiplier prescribed at each size, the
fractions measured in one random class have the mixed
moments (1).
[[theory/models_computation/tao_power_rate/L14139_marks_in_a_redrawn_residue_class/_index|L14139]]
weights each class by its population and tests marks invariant
outside a finite set. Our intercepts select a vanishing
proportion of the classes, and the first visit time changes
along the path.
[[theory/models_computation/tao_power_rate/L15313_geometric_occupation_and_profiles/_index|L15313]]
uses coalescing paths to sample marks at powers of $4/3$.
Here the starting positions come from the earlier arrival
time, and the final normal distribution function comes from
a remaining segment of the orbit.

**The search behind "new".** A targeted search on 2026-12-26
covered the ledger, theory, research, and library Markdown
for random arrival profiles, prescribed slopes and multipliers,
shared digits, coalescing rows and Brownian motions, and the
modulus $2^{D+K}+1$. The comparison also used the paper on
common digits. There was no outside literature search or
assessment of priority.

## Standing

Proved at tier 0, recorded by Plasma AI. A supplied working
text gives the lift with a random multiplier. An anonymous
reader's report addresses that text. Its independence is
unestablished. It does not cover the prescribed multiplier
law. This result is a joint deduction. Separate Astra
readers derived the count comparison, a fixed-ratio Brownian
description, and the cancellation for bins of arrival times.
The card authors derived the mixed moments, the common
approximation, the positive label argument, and the arithmetic
restrictions. The elementary covariance test is a separate
deduction following a quantitative refinement by an Astra
reader. These are paper arguments using the inputs below
at their recorded standing. No formal proof or independent
verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]]
gives the limiting label law and positive mass at one.
[[theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label/_index|L14131]]
gives the ordinary times of visits and tilted minima.
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
controls agreement in both site and adjusted count and gives
the error-function limit used in (c).
[[theory/models_computation/tao_power_rate/L15361_independent_samples_from_one_progression/_index|L15361]]
supplies the prefix timing estimates in its proof.
[[theory/models_computation/tao_power_rate/L15360_timed_arrivals_at_sparse_moduli/_index|L15360]]
supplies the one-progression comparison in its proof §2,
including the elementary version for (c). For (a) and (b),
[[theory/models_computation/tao_power_rate/L14125_joint_progression_comparison_for_translated_inputs/_index|L14125]]
removes a power of three with a fixed exponent margin.
The proof of
[[theory/models_computation/tao_power_rate/L15369_prescribed_sparse_moduli/_index|L15369]]
supplies the comparison on an odd class,
the grouping criterion for (b), and the coprimality sieve.
Through L14125 and the separated pair estimate used by L15369,
these arguments assume the rational Subspace Theorem in
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|Corvaja and Zannier, p. 741]]
and [[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|Evertse and Ferretti (1.1)]],
with fixed independent forms in fixed dimension at
$\infty,2,3$. The library checked the statements and imports
the theorem. The Brownian input for (a) is the proposition
`tracks_coalescing_rows` in
`paper/parts/p02_two_starts/several_tracks.tex`, used for
finitely many copies of the row $(1)$ on one uniform word.
Part (c) uses neither that proposition nor the Fourier estimate
in the proof of (a).

## How to verify

Read the [[theory/models_computation/tao_power_rate/L15370_random_arrival_profiles/_proof|proof of the profile and label laws]],
including the [[theory/models_computation/tao_power_rate/L15370_random_arrival_profiles/clock_bins|shift estimate for the earlier arrival time]].
Check that a comparison of two exponents preserves both the
adjusted count and the site. The
[[theory/models_computation/tao_power_rate/L15370_random_arrival_profiles/shared_bits|elementary variance argument]]
uses only a short part of the common word. Run the
[[theory/models_computation/tao_power_rate/L15370_random_arrival_profiles/evidence/_index|finite checks]]
from the repository root.

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15370_random_arrival_profiles/evidence/main.py
```

## Roadmap

The formulas leave the visiting density at one unevaluated.
Even if it is one, the central fractions still fluctuate.
Positivity of the variance alone therefore cannot detect a
miss. For uniform precision through arbitrarily late deadlines
one would also have to handle the mass after the central scale.
