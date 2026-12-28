---
name: theory/models_computation/tao_power_rate/L15797_occupation_on_a_split_component
desc: |
  On the exceptional binary inputs with two merger classes
  the shortcut has two exact components. Inverse averages
  have a constant limit. Forward occupation counts converge
  to common Brownian local time times the mass of each set.
tags: []
sources: []
id: L15797
statement: |
  Use T(2u)=u,T(2u+1)=3u+2 on Z_2. For the group G of
  g(u)=3^a u+r, a integral and r in Z[1/3], merge rows
  at equal sites with equal a plus odd count at a common
  date. Use the L15796 Hausdorff measure mu on E where
  some pair never merges. Let p_g mark the higher of the
  two eventual classes. Set S(u)=3u, e=id,
  b=sum_(j in Z)(p_(S^j)-[j>=0]), E_i={p_e=i},
  s_i=(-1)^i and Psi_i=-s_i b for i=0,1.
  (a) The E_i are infinite conservative exact components.
  Write P f(v)=(f(2v)+f((2v-1)/3))/2 for the transfer,
  mu(f) for the integral. For every f in L^1(E_i,mu),
  P^n f differs in first norm by o(1) on E_i from
  2 mu(f) exp(-b^2/n)/sqrt(pi n). For fixed
  A=E_i intersect {p_g!=p_e}, possibly restricted to a
  fixed binary cylinder, sqrt(n) P^n 1_A stays bounded
  and tends in first norm on every finite-measure subset
  of E_i to 2 mu(A)/sqrt(pi).
  (b) For each such integrable f the sum of P^j f over
  0<=j<N divided by sqrt(N) tends to 4 mu(f)/sqrt(pi)
  almost everywhere on E_i.
  (c) From any probability density on E_i, jointly for
  finitely many such f, the position Psi_i(T^floor(Nt) u)
  and sums of f(T^j u) over 0<=j<floor(Nt), all divided
  by sqrt(N), converge in law to |B_t|/sqrt(2) and
  2 sqrt(2) mu(f) L_t^0(B), B standard Brownian motion
  with symmetric occupation density local time. Positions
  use finite-dimensional convergence, sums use uniform
  convergence in law on compacts after linear interpolation.
  [map: shortcut T on binary integers]
status: proved
tier: 0
depends_on: [L14135, L14682, L15406, L15796]
created: 2026-12-27T03:30:54Z
updated: 2026-12-27T03:30:54Z
---

# theory/models_computation/tao_power_rate/L15797_occupation_on_a_split_component

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15797_occupation_on_a_split_component/_proof|_proof]]: Integrate the tail of a surviving count gap on the
tripling section. Use the local transfer on finite sets
and a comparison of second moments to recover occupation
times jointly with the reflected position.

[[theory/models_computation/tao_power_rate/L15797_occupation_on_a_split_component/evidence/_index|evidence/]]: Test affine restarts on binary prefixes, both signs on
switched profiles, reflection of a killed walk and the
occupation factor for a lazy walk of variance rate 1/2.

***

**On either component, sets of finite positive measure
share one limiting visit count per unit mass along a
common path.** The limit is random for forward paths,
even though averaging over inverse paths gives a constant.

## Statement

Take $T(2u)=u$, $T(2u+1)=3u+2$ on $\mathbb Z_2$ and
$G$ the group of $g(u)=3^a u+r$ with $a\in\mathbb Z$,
$r\in\mathbb Z[1/3]$. Write $J_n$ for odd departures
before date $n$ and $H_g(n)=a+J_n(gu)$. Merge rows at
a common date with equal sites and equal $H$ values.
On $E$ where some pair never merges, use the Hausdorff
measure $\mu$ of
[[theory/models_computation/tao_power_rate/L15796_hausdorff_measure_of_a_split/_index|L15796]],
with diameter cost $2^{-n}\sqrt{n\ln\ln n}$ for large
$n$. Almost everywhere $p_g$ indicates membership in
the higher of the two eventual classes by $H$.

Put $e=\mathrm{id}$, $S(u)=3u$ and
$$
 P_j=p_{S^j},\qquad b=\sum_{j\in\mathbb Z}(P_j-1_{j\ge0}),
 \qquad E_i=\{u\in E:p_e(u)=i\}.
$$
Fix $i=0$ or $1$, $s_i=(-1)^i$ and $\Psi_i=-s_i b$.
The sum for $b$ has only finitely many nonzero terms
almost everywhere. Write $\mu(f)=\int f\,d\mu$ and
extend functions on $E_i$ by zero.

**(a) Components and transfer.** The shortcut preserves
$\mu$ with two infinite conservative exact components
$E_i$. On either part almost every point of any set of
finite positive measure returns to it infinitely often,
and the tail sigma algebra of iterated preimages is
trivial there. For the transfer
$\mathcal P f(v)=(f(2v)+f((2v-1)/3))/2$ and any
$f\in L^1(E_i,\mu)$,
$$
 \left\|\mathcal P^n f-
 \frac{2\mu(f)}{\sqrt{\pi n}}e^{-b^2/n}1_{E_i}\right\|_1
 \longrightarrow0.                                           \tag{1}
$$
For fixed $g\in G$ let $A$ be $E_i\cap\{p_g\ne p_e\}$,
optionally intersected with one fixed binary cylinder.
For every finite-measure $C\subset E_i$,
$$
 \sqrt n\,\mathcal P^n1_A\longrightarrow
     2\mu(A)/\sqrt\pi\quad\text{in }L^1(C),\qquad
 \|\mathcal P^n1_A\|_\infty\ll_A(1+n)^{-1/2}.                 \tag{2}
$$

**(b) Pointwise inverse sums.** For each such integrable
$f$, almost everywhere on $E_i$,
$$
 \frac1{\sqrt N}\sum_{0\le j<N}\mathcal P^j f
            \longrightarrow\frac4{\sqrt\pi}\mu(f).
$$

**(c) Forward paths.** Start from any probability density
on $E_i$ with respect to $\mu$. For $t\ge0$ put
$$
 Z_N(t)=\frac{\Psi_i(T^{\lfloor Nt\rfloor}u)}{\sqrt N},
 \qquad H_N(f,m/N)=\frac1{\sqrt N}\sum_{0\le j<m}f(T^j u),
$$
interpolating $H_N$ linearly between grid points.
For every finite family of integrable $f$, jointly,
$$
 (Z_N(t),H_N(f,t))\Longrightarrow
 \left(\frac{|B_t|}{\sqrt2},2\sqrt2\,\mu(f)L_t^0(B)\right).
                                                               \tag{3}
$$
Use finitely many fixed times for the position and the
uniform topology on compact intervals for the sums.
Here $B_t$ is a common standard Brownian motion.
$L_t^0(B)$ is the continuous version of the mean-square
limit as $\epsilon\downarrow0$ of
$(2\epsilon)^{-1}\int_0^t1_{|B_s|<\epsilon}\,ds$.

## What it says

At time one the limit of each forward count divided by
the set's measure and by $\sqrt N$ is $2\sqrt2$ times
an absolute standard normal. Its mean agrees with (b).
For initial densities on both parts mixed together,
use the result conditional on the initial part, measuring
each observable on that part.

## What it does not give

The exceptional set has Haar probability zero. These
are distributional and almost sure results for its own
measure. They give no conclusion for a prescribed integer
or about the density of an integer component. The position
can be negative before scaling. Its convergence here
makes no assertion about its oscillation between tests.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14682_coalescence_metric_on_the_affine_group/_index|L14682(c)]]
computes the survival tail for a fixed pair with Haar
input.
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
also allows a growing initial count gap at integral
intercepts. L15796 identifies the singular measure,
orientation and tripling section. Here the section
turns the one-sided surviving tail into the transition
law on each shortcut component. The fixed-location
limit (2) and an integrated estimate for moving inputs
give the occupation law.

**The search behind "new".** The internal comparison
on 27 December 2026 covered the statement ledger,
including proposed claims, for affine splits, surviving
count gaps, exceptional measures and occupation times.
The comparison concerns coverage within that collection.
No literature search was made.

## Standing

Proved at tier 0, recorded by Plasma AI.

The source arguments are *Two exact components and a
reflected Brownian limit for the shortcut* and *Local
time and pointwise dual averages on the two shortcut
components*. One Astra reader independent of the writer
and card author checked the former through its transfer
estimate (9) assuming the inputs.
*Audit of the interlacing law and finite
simultaneous returns* checks the latter through the
joint limit and points out the need to distinguish
the exceptional law from integer density. That reading
predates this card. Its model and independence from
the source writer are unconfirmed, as are the source
writers' models.

The card author (GPT-6) reconstructed the proofs,
using L14135 to exhaust the moving survival mass and
deriving the Brownian occupation identity by second
moments. The source readings do not cover the assembled
proof or certify these substitutions.

A separate GPT-6.3 Astra reader, independent of the source
and card authors, reconstructed the components and occupation
laws through the normalization of local time from the working
proofs at the stated inputs.

**Dependency roles.** The following inputs are used at
tier 0 without rederiving them. L15796 supplies the
exceptional measure, labels and tripling section in
(a), the move clock in the survival calculation and
the reversal estimate in (a) to (c). L14682(c) supplies
the fixed-pair survival probability. L14135 supplies
the moving survival limit and the short-horizon bound
in (b).
[[theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/_index|L15406]]
supplies the upper estimate for translations in its
proof (3), used for the profile in (a) and (c). No
finite-place hypothesis is used.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15797_occupation_on_a_split_component/_proof|proof]]
check the two signs in (6), the switch count in (8),
the order of averaging in (11) and (14), and the
normalization in (15) and (16). The
[[theory/models_computation/tao_power_rate/L15797_occupation_on_a_split_component/evidence/_index|finite checks]]
cover the prefix identities and discrete calculations.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15797_occupation_on_a_split_component/evidence/main.py
~~~

## Roadmap

Does (2) hold pointwise almost everywhere for each
fixed anchor without averaging in time?
