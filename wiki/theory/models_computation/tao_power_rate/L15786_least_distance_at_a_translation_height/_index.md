---
name: theory/models_computation/tao_power_rate/L15786_least_distance_at_a_translation_height
desc: |
  A Gaussian integral gives the leading term for the
  least distance in each translation height shell. Equality
  allows a perturbation of lower height and negligible
  distance. The estimates have no effective cutoff.
tags: []
sources:
  - "P. Corvaja and U. Zannier, On the length of the continued fraction for values of quotients of power sums, J. Théor. Nombres Bordeaux 17 (2005), 737–748, finite-place rational Subspace Theorem on p. 741"
id: L15786
statement: |
  Assume the rational Subspace Theorem at infinity, two and
  three. Use T(2u)=u, T(2u+1)=3u+2 on Z_2, U Haar, J_j the
  number of odd inputs before j. For r in Z[1/3] put
  F_j(r)=E|J_j(U+r)-J_j(U)| and F=F_infinity=lim F_j.
  Use binary logs, theta=log 3, gamma=1-theta/2,
  psi(y)=max(-2y,theta y/gamma), Z normal of mean zero
  and variance 1/2, h_t(x)=E sqrt((t+psi(Z-x))/pi), t>=0.
  For nonzero r=z/3^b in lowest terms put
  H=max(log |z|,theta b), W=sqrt(H/2), x_H=(b-H/2)/W,
  d=v_2(r). Set H(0)=0.
  (a) For positive integers m tending to infinity take
  r_m=c_m 4^m/3^b_m with nonzero integer c_m of o(sqrt m)
  bits and integer b_m=m+x sqrt m+o(sqrt m) for fixed real x.
  For 0<=u_m->u<=infinity, F_(2m+floor(u_m sqrt m))(r_m)
  divided by m^(1/4) tends to E sqrt(min(u,psi(Z-x))/pi),
  using F for an infinite date.
  (b) As H tends to infinity with x_H->x finite,
  liminf F_j(r)/sqrt W >= h_0(x) whenever (j-H)/W->infinity,
  including j=infinity. If (H-d)/W->t finite then
  limsup F(r)/sqrt W <= h_t(x). For x_H in a fixed compact
  set and (H-d)/W in a compact subset of (0,infinity),
  F(r)/sqrt W >= h_0(x_H)+delta eventually for some delta>0.
  For x_H->x, F(r)/sqrt W->h_0(x) iff r=r_0+e in Z[1/3]
  with H(e)=o(H), F(e)=o(sqrt W), v_2(r_0)=H+o(W).
  (c) h_0 has a unique minimizer x_*>0. The minimum of
  F(r)/H^(1/4) for n<=H<n+1 tends to 2^(-1/4) h_0(x_*)
  as integer n tends to infinity. A sequence with H tending
  to infinity attains this limit iff x_H->x_* and it has
  the decomposition in (b). [map: shortcut T]
status: proved
tier: 0
depends_on: [L15406, L15785]
created: 2026-12-27T03:28:03Z
updated: 2026-12-27T03:28:03Z
---

# theory/models_computation/tao_power_rate/L15786_least_distance_at_a_translation_height

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15786_least_distance_at_a_translation_height/_proof|_proof]]: A product over three places bounds the length outside
long intervals of approximation. A random count converts
this length to time away from ties. Cutting the uncovered
length at the deadline gives the finite-date transition.

[[theory/models_computation/tao_power_rate/L15786_least_distance_at_a_translation_height/evidence/_index|evidence/]]: Check the common prefix and the signed gap after a
rational shift. Test the nearest integer recurrence
on both sides of the activity threshold.

***

**The minimum in a unit interval of heights near $H$
has order $H^{1/4}$. Asymptotically optimal shifts have
denominator exponent above $H/2$ by a specific multiple
of $\sqrt H$ to leading order.**

## Statement

Assume the finite-place rational Subspace Theorem at
infinity, two and three. Take Haar $U$ in $\mathbb Z_2$,
$T(2u)=u$, $T(2u+1)=3u+2$. Write $J_j$ for the number
of odd inputs before date $j$. For $r\in\mathbb Z[1/3]$ put
$$
 F_j(r)=\mathbb E|J_j(U+r)-J_j(U)|,\qquad
 F(r)=F_\infty(r)=\lim_j F_j(r).
$$
Use binary logarithms, $\theta=\log 3$, $\gamma=1-\theta/2$.
Let $Z$ have density $e^{-z^2}/\sqrt\pi$, and put
$$
 \psi(y)=\max(-2y,\theta y/\gamma),\qquad
 h_t(x)=\mathbb E\sqrt{(t+\psi(Z-x))/\pi}\quad(t\ge0).
$$
Write $r=z/3^b\ne0$ in lowest terms with $b\ge0$. Set
$$
 \begin{aligned}
 H&=\max(\log |z|,\theta b),& W&=\sqrt{H/2},\\
 x_H&=(b-H/2)/W,& d&=v_2(r).
 \end{aligned}
$$
Use $H(0)=0$. All limits involving $x_H$ are for
$H\to\infty$.

**(a) Transition in time.** For positive integers $m\to\infty$
take $r_m=c_m4^m/3^{b_m}$ with nonzero integer $c_m$,
$\log(2+|c_m|)=o(\sqrt m)$ and integers
$b_m=m+x\sqrt m+o(\sqrt m)$ for a fixed real $x$.
For $u_m\ge0$ tending to $u\in[0,\infty]$,
$$
 \frac{F_{2m+\lfloor u_m\sqrt m\rfloor}(r_m)}{m^{1/4}}
   \longrightarrow \mathbb E\sqrt{\min(u,\psi(Z-x))/\pi}.
$$
Use $F$ at an infinite deadline.

**(b) Sharp lower bound.** If $x_H\to x$ finite, then
$$
 \liminf \frac{F_j(r)}{\sqrt W}\ge h_0(x)
 \quad\text{when}\quad (j-H)/W\to\infty ,
$$
including $j=\infty$. If also $(H-d)/W\to t$ finite,
then $\limsup F(r)/\sqrt W\le h_t(x)$.
For $x_H$ in a fixed compact set and $(H-d)/W$ in a
compact subset of $(0,\infty)$, there is a fixed
$\delta>0$ with $F(r)/\sqrt W\ge h_0(x_H)+\delta$
for all sufficiently large $H$.

For $x_H\to x$, convergence $F(r)/\sqrt W\to h_0(x)$
holds exactly when there is a decomposition in
$\mathbb Z[1/3]$ with
$$
 \begin{aligned}
 r&=r_0+e,& v_2(r_0)&=H+o(W),\\
 H(e)&=o(H),& F(e)&=o(\sqrt W).
 \end{aligned}
$$

**(c) Minimum.** There is a unique minimizer $x_*>0$
of $h_0$. As integers $n\to\infty$,
$$
 \min_{n\le H(r)<n+1}\frac{F(r)}{H(r)^{1/4}}
      \longrightarrow 2^{-1/4} h_0(x_*).
$$
A sequence with $H\to\infty$ attains the limit exactly
when $x_H\to x_*$ and the decomposition in (b) holds.

## What it says

The two slopes in $\psi$ measure the times to clear a
denominator and to contract a real displacement. Their
asymmetry moves the minimum away from $x=0$. Adding one
to a translation of large binary valuation can reduce
its valuation to zero while changing its distance by
at most $F(1)$. This explains the error term $e$ in (b).

## What it does not give

The strict gain in (b) is uniform only on the indicated
compact sets. The theorem gives no effective threshold,
no classification of the exact minimizers at finite
height and no conclusion for a specified integer orbit.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15407_affine_distance_from_rational_digits/_index|L15407]]
bounds $F((4/3)^m)$ by a constant times $m^{1/4}$.
Part (a) gives the constant and the change as both time
and denominator vary. The volume estimate of
[[theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/_index|L15406]]
counts all translations below a distance bound. Here
we minimize at each height and characterize sequences
that attain the limiting constant.

**The search behind "new".** The comparison on
27 December 2026 covered the ledger and nearby proofs
on affine distance, rational digits, degree slices and
agreement of translates. It concerns this corpus only.

## Standing

Proved at tier 0, recorded by Plasma AI. The working
argument *The transition at balanced rational translations*
was read in *The lower envelope at a prescribed translation
height*. That second text proposes the envelope and
equality criterion. *The count of translations near the
lower envelope* checks them and supplies the conditional
upper estimate. These are source readings. Their authors'
models and independence are unconfirmed. The reciprocal
integral argument builds on *A clock estimate and a lower
bound without the power loss* and *Stretched exponential
decay outside sparse sets of heights and depths*, which
credits Cinna Davis for the reciprocal estimate idea.

The card author (GPT-6) derived the argument below,
including a proof of (a) by cutting the uncovered lengths
at a finite date. This avoids invoking a separate estimate
on negative powers. The readings above do not cover the
assembled proof. No formal verification is claimed.

A separate GPT-6.3 Astra reader, independent of the source
and card authors, reconstructed the balanced profile, the
lower envelope and the equality case from the working proofs
at the stated inputs.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/_index|L15406]]
provides the metric, conditional restarts, excursion tails,
move counts and upper bound in a box. The single active
pair estimate and the logarithmic gain away from balance
in [[theory/models_computation/tao_power_rate/L15785_finite_time_separation_of_affine_paths/_index|L15785]]
are used for equality and the global minimum. These inputs
are taken as given. The
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
on page 741 of Corvaja and Zannier is used for (a) to (c)
at the three stated places in fixed dimension. The library
records claims checked and imports the theorem itself.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15786_least_distance_at_a_translation_height/_proof|proof]]
check the product at the last interval, rounding after
conditioning on the increments, and the order in which
the mesh sizes and height tend to their limits. Then
check both directions of the equality criterion. The
[[theory/models_computation/tao_power_rate/L15786_least_distance_at_a_translation_height/evidence/_index|finite checks]]
exercise word lifts and interval arithmetic.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15786_least_distance_at_a_translation_height/evidence/main.py
~~~

## Roadmap

Can one bound the height at which the minimum is within
a prescribed tolerance of its limit? How many translations
attain the exact minimum in one shell?
