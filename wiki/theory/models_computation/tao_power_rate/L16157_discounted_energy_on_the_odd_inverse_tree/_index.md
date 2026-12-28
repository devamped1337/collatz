---
name: theory/models_computation/tao_power_rate/L16157_discounted_energy_on_the_odd_inverse_tree
desc: |
  At exponents approaching two from either side, cost
  on the odd tree of first visits has a sharp asymptotic.
  Every nearly minimizing flow has the same joint energy
  law of site height and amplitude. The coefficient still
  depends on the density of starts that reach one.
tags: []
sources: []
id: L16157
statement: |
  For positive odd x let Ux be the odd part of 3x+1 and V
  the odd starts visiting 1, including 1. Let rho be their
  relative natural density among odds, kappa=ln(4/3)/2.
  On V put Kh(y)=sum_(Ux=y,x>1)(y/x)h(x). For s>0, p>1
  set E(h)=sum_(x in V) abs(h(x))^p/x^(1+s). Let I be
  the infimum of E(h) over finite-valued h>=0 with h(1)=1
  and Kh>=h, allowing infinite sums. Requiring Kh=h
  gives the same infimum. Use the finite ternary densities
  R_j, their limit R and Haar probability m of L13779.
  Set A=lim_(t to infinity) t^2 m(R>t), N=1/s. As s decreases
  to zero, for fixed 1<p<2 one has
  I ~ N rho integral R^p dm / (2 (kappa rho)^p).
  When (p-2) ln N tends to any real a, put
  H(a)=integral_0^1 exp(a u) du. Then
  I ~ A N ln N H(a)/(kappa^2 rho).
  In either regime put l=floor(log_2 x),
  z(x)=min(R_floor(sqrt(l))(x),l ln^2 l)/(kappa rho)
  for l>=3 and zero otherwise. Every feasible family
  with E(h)/I tending to one satisfies E(h-z)=o(I).
  In the moving regime sample x with probabilities
  h(x)^p/(x^(1+s) E(h)) for such a family. Then
  (ln x/N, ln h(x)/ln N) converges in law to independent
  variables with densities exp(-v) on v>=0 and exp(a u)/H(a)
  on 0<u<1. [map: positive odd return U]
status: proved
tier: 0
depends_on: [L13779, L14500]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16157_discounted_energy_on_the_odd_inverse_tree

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16157_discounted_energy_on_the_odd_inverse_tree/_proof|_proof]]: The discount fixes the mass of a conserved flow. Average
a clipped power of a ternary density over many short paths
for a lower bound. A current on shortcut edges gives the
matching upper bound and strict convexity forces the profile.

[[theory/models_computation/tao_power_rate/L16157_discounted_energy_on_the_odd_inverse_tree/evidence/_index|evidence/]]: Count finite gap lists from all odd classes, then check
reversed offsets and the variance of overlapping tests.
Compare finite currents by exact quadratic energy and
verify the terminal correction to the discounted drift.

***

**At exponent two, every nearly minimizing flow spends
asymptotically equal energy on equal intervals of log
amplitude between scales one and $N$.**

## Statement

On positive odd integers let $Ux$ be the odd part of $3x+1$.
Let $V$ be the tree of first visits to one, including one
but deleting its loop. Let $\rho>0$ be its relative natural
density among positive odds. Set
$$
 Kh(y)=\sum_{Ux=y,\ x>1}\frac yx h(x),\qquad
 \kappa=\tfrac12\ln(4/3).
$$
For $s>0$, $p>1$ put $N=1/s$ and
$$
 E(h)=\sum_{x\in V}\frac{|h(x)|^p}{x^{1+s}},\qquad
 I=\inf\{E(h):h\ge0,\ h(1)=1,\ Kh\ge h\}.
$$
Use pointwise finite functions on $V$ and allow infinite sums.
The infimum is unchanged on requiring $Kh=h$.

For independent gaps $G_i$ of law $\Pr(G_i=g)=2^{-g}$
at integers $g\ge1$, put $H_i=\sum_{j=1}^i G_j$ and
$$
 R_k(y)=3^k\Pr\left(\sum_{i=1}^k 3^{i-1}2^{-H_i}
                               \equiv y\bmod 3^k\right).
$$
Use Haar probability $m$ on the ternary integers. Let
$R$ be the $L^1(m)$ limit of $R_k$ and
$A=\lim_{t\to\infty}t^2m(R>t)\in(0,\infty)$.

As $s\downarrow0$ the following asymptotics hold.
For fixed $1<p<2$,
$$
              I\sim\frac{N\rho}{2(\kappa\rho)^p}
                           \int R^p\,dm.                         \tag{1}
$$
If $(p-2)\ln N\to a\in\mathbb R$, write
$H(a)=\int_0^1 e^{au}\,du$. Then
$$
              I\sim\frac{A}{\kappa^2\rho}N\ln N\, H(a).           \tag{2}
$$
In either case, for $\ell=\lfloor\log_2 x\rfloor$ define
$$
 z(x)=\frac{\min(R_{\lfloor\sqrt\ell\rfloor}(x),
                           \ell\ln^2\ell)}{\kappa\rho}
       \quad(\ell\ge3),\qquad z(x)=0\quad(\ell<3).
$$
Every feasible family $h=h_s$ with $E(h)/I\to1$ satisfies
$$
                          E(h-z)=o(I).                           \tag{3}
$$
In (2) sample $x$ with probability $h(x)^p x^{-1-s}/E(h)$
for any such family. With $v,u$ denoting the two limit
coordinates,
$$
 \left(\frac{\ln x}{N},\frac{\ln h(x)}{\ln N}\right)
    \ \Longrightarrow\
 e^{-v}\mathbf1_{v\ge0}\,dv\ \otimes\
 \frac{e^{au}}{H(a)}\mathbf1_{0<u<1}\,du .                       \tag{4}
$$
Zero amplitudes carry no sampling probability.

## What it says

The exponent can approach two from either side. Changing
its first-order displacement $a$ changes the amplitude
distribution but leaves the height distribution unchanged.
The comparison in (3) holds for all near minimizers, even
when the flow inequality has slack.

## What it does not give

The result leaves $\rho$ undetermined. The comparison $z$
need not satisfy the constraints. No limit for a fixed
$p>2$ or pointwise approximation at a specified vertex is
asserted.

## What was on file and what is new

[[theory/g2_divergence/L14500_critical_current_nonattainment/_index|L14500]]
uses signed currents with a quadratic cost on shortcut edges,
a height cutoff, and prescribed imbalances.
[[theory/models_computation/tao_power_rate/L15491_resistance_to_a_high_boundary/_index|L15491]]
uses wired boundaries and conductance to ground.
Here the constraint is on the infinite odd tree and the
discount is $x^{-s}$. The moving exponent and joint law
specify how the energy is distributed among large values
of a nonnegative flow.

## Standing

Proved at tier 0 on the stated inputs. The GPT-6 card
author read the working argument on discounted energy
and derived the proof here, including the passage to
odd currents and the two-variable limit. The input
statements and Sections 1–2 of the proof of L14500
were read for the uses below. Their prior estimates
are taken at their recorded standing. No independent
verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|L13779(a)]]
supplies the ternary densities, their uniform tail bound,
and the positive limiting constant.
[[theory/g2_divergence/L14500_critical_current_nonattainment/_index|L14500]]
supplies the rate in first norm, averaging over a component,
and a clipped nonnegative current with a finite set of sinks
in Sections 1–2 of its proof. Both inputs are tier 0.

## How to verify

In the [proof](_proof.md) check the root term in the
discounted balance, the block average with a moving upper
bound, and both factors of two in the cost. Check the
clipping error before transferring the distribution from
$z$ to an arbitrary near minimizer.
The [[theory/models_computation/tao_power_rate/L16157_discounted_energy_on_the_odd_inverse_tree/evidence/_index|finite tests]]
compare gap laws, shifted sums, and quadratic energies.

## Roadmap

The two asymptotics and the profile are proved. To recover
density one from (2) at $p=2$ would require an upper bound
with the coefficient $A/\kappa^2$.
