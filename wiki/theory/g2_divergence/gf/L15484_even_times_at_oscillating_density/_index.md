---
name: theory/g2_divergence/gf/L15484_even_times_at_oscillating_density
desc: |
  The generating series of the even times on a nonrepeating
  positive shortcut orbit has a complex natural boundary and
  satisfies no implicit first-order algebraic differential
  equation, whether or not the even density exists.
tags: []
sources: []
id: L15484
statement: |
  Let x_n be a nonrepeating positive orbit under T(2v)=v,
  T(2v+1)=3v+2. Write t_0<t_1<... for even departure dates,
  E_n=#{j:t_j<n}, l=liminf E_n/n, u=limsup E_n/n. Put
  G=sum 3^(E_n) z^n, D=sum 3^(j+1) z^(t_j), F=x_0+1+D/3,
  W=sum 3^(E_n)(x_n+1) z^n, all indices starting at zero.
  For all four series the supremal centered meromorphic radii
  are R=3^(-u)>=2/3 over C, 3^l at 3 and 1 at every other
  prime p, with |p|_p=1/p and extensions at p taken as quotients
  of power series on the centered disc over C_p. The same holds
  for convergence radii except that W has complex convergence
  radius 2/3. Its pole there is simple when R>2/3.
  The circle |z|=R is a natural boundary of G,D,F. The
  meromorphic extension of W to |z|<R has no meromorphic
  continuation through any arc of this circle. For each
  H in {G,D,F,W} no nonzero P in C[z,v,w] satisfies
  P(z,H,H')=0 as germs. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13563, L15478]
created: 2026-12-26T08:27:50Z
updated: 2026-12-26T08:27:50Z
---

# theory/g2_divergence/gf/L15484_even_times_at_oscillating_density

[[theory/g2_divergence/gf/_index|..]]

[[theory/g2_divergence/gf/L15484_even_times_at_oscillating_density/_proof|_proof]]: Apply the prefix argument to the even counts and transfer
the resulting boundary by rational identities. A solution
of a first-order algebraic differential equation must continue
across some arc of its circle.

[[theory/g2_divergence/gf/L15484_even_times_at_oscillating_density/evidence/_index|evidence/]]: Exact coefficient and cancellation identities for the even-time
series on all ten-step shortcut parity words.

***

**Even when the even-step density oscillates, the series of
even times has a natural boundary and cannot satisfy an implicit
first-order algebraic differential equation.**

## Statement

Let $x_n$ follow $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers
with no repeated state. Write the even departure dates as
$t_0<t_1<\cdots$, let $E_n=\#\{j:t_j<n\}$, and put
$l=\liminf E_n/n$ and $u=\limsup E_n/n$. Form
$$
 G=\sum_{n\ge0}3^{E_n}z^n,\qquad D=\sum_{j\ge0}3^{j+1}z^{t_j},
 \qquad F=x_0+1+D/3,\qquad W=\sum_{n\ge0}3^{E_n}(x_n+1)z^n.
$$

All four have the same supremal centered meromorphic radii,
$R=3^{-u}\ge2/3$ over $\mathbb C$, $3^l$ at 3, and 1 at every
other prime. Here $|p|_p=1/p$ and at $p$ an extension means a
quotient of convergent power series on the centered disc over
$\mathbb C_p$. These are also the convergence radii with one
exception. The complex convergence radius of $W$ is $2/3$.
If $R>2/3$, then $W$ has a simple pole at $2/3$.

The circle $|z|=R$ is a natural boundary of $G,D,F$. The meromorphic
extension of $W$ to $|z|<R$ admits no meromorphic continuation
through any arc of that circle. For each $H$ among these four series
there is no nonzero polynomial $P\in\mathbb C[z,v,w]$ satisfying
$$
 P(z,H,H')=0
$$
as an identity of germs.

## What it says

For the
[[research/g2_divergence/growth_ceiling_l984/equivalent_forms|scaled series in the report on a rationality criterion]],
the product $3^{l-u}\le1$ remains unchanged even allowing poles.
At the complex place the ratios of successive coefficients of $G$
belong to $\{1,3\}$. This suffices for a natural boundary because
the jumps occur in a nonperiodic pattern and every rescaled block
with ratio one has equal endpoint coefficients.

## What it does not give

There is no conclusion here about implicit equations of order
two or higher. The argument gives neither a density for the even
times nor a reason the orbit cannot escape.

## What was on file and what is new

[[theory/g1_tower/L13726_all_orbit_differential_transcendence_dilate_independence_and_ode_exclusion/_index|L13726(b)]]
gives the natural boundary and implicit first-order exclusion for
$F$ when $l=u$. It excludes autonomous first-order equations and
explicit rational first-order equations also for oscillating
density. The statements above include implicit nonautonomous
equations without a limiting density. The scaled-series report
computes the convergence radii of $D$ and leaves possible extensions
beyond them untreated.

**The search behind “new”.** On 2026-12-26 the ledger, theory,
research, and library pages were searched for natural boundary,
implicit first-order equations, first-order ADE and ODE, oscillating
density, the powers of three at even times, and Borel–Dwork.
The comparisons above are the closest matches found. No external
literature search or priority claim is made.

## Standing

Proved, tier 0. The Astra author derived the application to the
even-time series and the first-order argument here. A separate
Astra reader checked both arguments and the input conventions.
No independence or verification tier is claimed.

**Dependency roles.**
[[theory/g2_divergence/gf/L15478_centered_meromorphic_radii/_index|L15478(b)]]
gives the prefix result at every place with base 3 and exponents
$E_n$. Its proof in §2 of the main proof page also gives the
obstruction to periodic branch choices. This uses the complex
transfer lemma of the paper through L15478(b).
[[theory/g2_divergence/L13563_power_of_three_correction_walks/_index|L13563(a)]]
supplies the corrections $3^{j+1}$ at $t_j$, with $j$ starting
at zero, for the identity relating $W$ to $D$. Both inputs are
used at tier 0.

## How to verify

Check [the proof](_proof.md), especially the indexing of jumps of
$G$, the different radii for $W$ over $\mathbb C$, and the
uniform existence radius at each regular branch of the differential
equation. Run the [finite checks](evidence/_index.md) from the
repository root.

```sh
uv run --no-sync python wiki/theory/g2_divergence/gf/L15484_even_times_at_oscillating_density/evidence/main.py
```

## Roadmap

The implicit first-order assertion is proved for every nonrepeating
positive shortcut orbit. This settles the first-order item for
oscillating positive density in
[[theory/g1_tower/L13726_all_orbit_differential_transcendence_dilate_independence_and_ode_exclusion/_index|L13726's roadmap]].
