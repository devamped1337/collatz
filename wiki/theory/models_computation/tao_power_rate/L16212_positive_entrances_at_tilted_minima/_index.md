---
name: theory/models_computation/tao_power_rate/L16212_positive_entrances_at_tilted_minima
desc: |
  Subbarao's finite incoming weights, routed to the first
  tilted minimum, give the natural law there with the exact
  discount to arrival. Intervals retain an extra boundary term.
tags: []
sources: []
id: L16212
statement: |
  Let S on positive odd x remove all twos from 3x+1. Set
  b=3x/(3x+1), A_s p(y)=sum_(Sx=y)b(x)^s p(x), u_j=A_1^j(1/x),
  J=ceil(log_3 x), w(x)=u_J(x), c(x)=b(x)u_max(0,J(Sx)-1)(x).
  Use L14130's tilted minimum L(x). Stop at its first visit with
  product B(x) of b over prior odd departures. H_s sends unit mass
  at x to B(x)^s at L(x). For finite odd domains D containing the
  odds through Y>=1, closed under S except at fixed points of L,
  put f_D(y)=w(y)-sum_(x in D,Sx=y)c(x) on D, zero elsewhere.
  For s>=0, H_s f_D converges in l^1 with error smaller than every
  inverse log power of Y locally uniformly in s. Its limit e_s(z)
  is kappa times the natural mean of B(x)^s [L(x)=z] over positive
  integers, kappa=ln(4/3)/2. (27/40)^s e_0<=e_s<=e_0, e_0=kappa
  times the label law. For D the odd interval through X, total
  incoming mass tends to kappa+ln(3/2)/4, of which the mass
  reaching one without exit tends to kappa times the density
  reaching one. [map: S and positive shortcut T]
status: proved
tier: 0
depends_on:
- L14130
- L14170
created: 2026-12-28T02:49:54Z
updated: 2026-12-28T02:49:54Z
---

# theory/models_computation/tao_power_rate/L16212_positive_entrances_at_tilted_minima

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16212_positive_entrances_at_tilted_minima/_proof|_proof]]: The finite balance formula gives norm convergence.
A signed flux at an interval boundary identifies the
limit against each bounded function of the landing site.

[[theory/models_computation/tao_power_rate/L16212_positive_entrances_at_tilted_minima/evidence/_index|evidence/]]: Check positivity, signs of outflow, and the decrease of
resolved mass between the intervals through three and nine.

***

**The incoming mass at a tilted minimum has an exact natural
mean. The minimum need not be the least site ever visited.**

## Statement

Use the shortcut $T$ and let $Sx$ be the odd part of $3x+1$
on odd $x>0$. On positive integers let $\Lambda(x)$ be the
site at the first minimum of $2^{j/16}T^jx$. Write
$\mathcal H_0=\{z:\Lambda(z)=z\}$ and
$\mathcal H=\{z\in\mathcal H_0:3\nmid z\}$. These sites are
odd. Use the natural law $\varpi$ of $\Lambda$ from
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]].
Put $\kappa=\tfrac12\ln(4/3)$.

On odd sites set
$$
\begin{aligned}
 b(x)&=3x/(3x+1),&
 (A_s p)(y)&=\sum_{Sx=y}b(x)^s p(x),\qquad s\ge0,\\
 u_j&=A_1^j(1/x),&
 J(x)&=\lceil\log_3 x\rceil,\\
 w(x)&=u_{J(x)}(x),&
 c(x)&=b(x)u_{\max(0,J(Sx)-1)}(x).
\end{aligned}
$$
Here $1/x$ denotes the initial mass function. Let $B(x)$ be
the product of $b$ over odd departures **before** the first
visit to $\Lambda(x)$, ignoring initial halvings. Write
$H_s\delta_x=B(x)^s\delta_{\Lambda(x)}$. For finite odd
domains $D$ use Subbarao's nonnegative weights
$$
        f_D(y)=w(y)-\sum_{x\in D:Sx=y}c(x)\quad(y\in D)
$$
extended by zero. Suppose $D$ contains the odd sites through
$Y\ge1$ and $Sx\in D$ for each $x\in D\setminus\mathcal H_0$.
For every $A>0$ and $s_0\ge0$,
$$
 \sup_{0\le s\le s_0}\|H_s f_D-e_s\|_1\ll_{A,s_0}(1+\ln Y)^{-A}.
$$
For bounded real $U$ on $\mathcal H_0$ the natural mean below
exists among all positive starts, with
$$
 \sum_z U(z)e_s(z)=\kappa d\bigl(B(x)^s U(\Lambda(x))\bigr),
 \qquad (27/40)^s e_0\le e_s\le e_0=\kappa\varpi.
$$
Moreover $e_s(z)/e_0(z)=1+O_{s_0}(1/z)$ for $z\in\mathcal H$.

For the full odd interval $I_X$ through $X$, the total mass of
$f_{I_X}$ tends to $\kappa+\tfrac14\ln(3/2)$. Its mass on the
starts reaching one without exit tends to $\kappa\rho$,
where $\rho$ is the natural density of the basin of one.

## What it says

One possible $D$ consists of sites through $X$ staying below
or at $X$ up to their first visit to $\mathcal H_0$. It contains
the odds through $X^{1/17}$. Indeed at most $16\log_2 x$ steps
precede the visit, and each at most doubles the current site.
On these domains the weights divided by their sum give the
ordinary label law in the limit after transport with $s=0$.

## What it does not give

The interval admits immediate exits. Its mass in the basin
resolved within the interval need not increase at each enlargement.
The denominator in its limiting proportion differs from $\kappa$.
No effective bound on the unresolved mass follows here.

## What was on file and what is new

Muralidhara Subbarao gives the
[[../library/subbarao_2026_collatz_companion/proposition_15_2|positive representation]]
and the [[../library/subbarao_2026_collatz_companion/proposition_16_1|finite boundary formula]]
for a set defined by a potential. He gives the resolved mass
on p. 86 and uses the raw denominator on p. 90 in his
[[../library/subbarao_2026_collatz_companion/theorem_16_2|exit and collision estimates]].
Here the outward crossing gives the raw denominator's limit.
Here the observation sites are those of the tilted minimum.
Identifying the discounted mass at each site uses the crossing
calculation for a noninvariant observable.

## Standing

Proved, tier 0. The derivation uses the
[[theory/models_computation/tao_power_rate/L14170_norms_of_inverse_mass_differences/_proof|period estimates and crossing sum]]
of L14170 and the law and sparsity in L14130.
The paper's lemma on products over distinct odd departures
supplies the explicit factor $27/40$. The transfer is derived
here. The source argument and the choice of tilted sites have
independent mathematical readings (GPT-6).

## How to verify

Check the outward crossing term and the finite approximation
of the observable in a prescribed progression. The
[[theory/models_computation/tao_power_rate/L16212_positive_entrances_at_tilted_minima/evidence/_index|small domains]]
give exact checks of the signs.

## Roadmap

The [[theory/models_computation/tao_power_rate/L16213_harmonic_increments_and_time_to_a_cycle/_index|time to a cycle]]
can now be measured under a positive law comparable with
reciprocal mass at the tilted minima.
