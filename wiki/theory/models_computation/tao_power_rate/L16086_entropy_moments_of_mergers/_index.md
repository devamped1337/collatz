---
name: theory/models_computation/tao_power_rate/L16086_entropy_moments_of_mergers
desc: |
  Recover the logarithmic moments of all meeting-component
  masses from the parent contributions below a cutoff.
  Keeping the later contributions from paths after a tilted
  minimum gives a quantitative estimate even at growing
  orders. Their tail has no estimated rate of decay.
tags: []
sources: []
id: L16086
statement: |
  Use positive T(2v)=v, T(2v+1)=3v+2. Write d(y) for
  the natural density of starts visiting y, including
  date zero. Let C range over all components under meeting
  at possibly different dates, of densities d_C. Let pi
  be the limiting law of the first site minimizing
  2^(t/128) T^t x on uniform starts through increasing
  cutoffs, m(y) the pi mass of visitors to y. For p=d,m
  and integers n>=1 put L_n(t)=ln^n(1/t) and
  E_n(p,y)=sum_(Tx=y) p(x)(L_n(p(x))-L_n(p(y))).
  Use zero for terms with zero multiplier. Put
  H_n=sum_C d_C L_n(d_C). Use W of L15317 and
  P_n(X)=(integral_1^2 - integral_(2/3)^1)
  E[(W/v) ln^n(Xv/W)] dv/2, zero at W=0.
  Set b=1/(4 ln(2/(2-log_2 3))). For fixed lambda>0,
  a>0 with a+lambda<b, as X tends to infinity, uniformly
  for 1<=n<=lambda ln ln X,
  P_n(X)-sum_(y<X) E_n(d,y)=H_n+sum_(y>=X) E_n(m,y)
  +O_(a,lambda)(exp(-a (ln ln X)^2)).
  The tail is nonnegative and for each fixed n the full
  sum of E_n(m,y) is sum_z pi(z)L_n(m(z))-H_n<infinity.
  For fixed n the deficit thus tends to H_n, which vanishes
  iff every positive start reaches one. Use the strict
  arrival estimates at tilt 1/16 for the boundary comparison.
  [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L13778, L14005, L14315, L15317, L16085]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16086_entropy_moments_of_mergers

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16086_entropy_moments_of_mergers/_proof|_proof]]: Compare the two boundary intervals using a strict row
on finitely many ternary digits. An exact cancellation
retains the whole contribution of late mergers, including
at entrances to cycles.

[[theory/models_computation/tao_power_rate/L16086_entropy_moments_of_mergers/evidence/_index|evidence/]]: Compare integer word multiplicities to the decomposition
into two drift tests. Check the cutoff identity for a
finite distribution using exact coefficients.

***

**After a cutoff, the missing entropy comes from all
components and from the mergers still to be counted on
paths starting at a tilted minimum.**

## Statement

Use the positive shortcut $T(2v)=v$, $T(2v+1)=3v+2$.
Visitors include starts at the target. Write $d(y)$ for
the natural density of visitors to $y$, and $d_C$ for
the natural density of a component $C$ under meeting at
possibly different dates. Include cyclic and escaping
components. Let $\pi$ be the limiting distribution of the
site at the earliest minimum of $2^{t/128}T^t x$ over
$t\ge0$, for uniform positive starts through an increasing
cutoff. Let $m(y)$ be the $\pi$ mass of visitors to $y$.

Use natural logs except where a base is shown. For integers
$n\ge1$ and $p=d,m$ set
$$
 \begin{aligned}
 L_n(u)&=\ln^n(1/u),\qquad H_n=\sum_C d_C L_n(d_C),\\
 E_n(p,y)&=\sum_{Tx=y}p(x)\big(L_n(p(x))-L_n(p(y))\big).
 \end{aligned}
$$
Each term with zero multiplier is zero, here and below.
Both $d$ and $m$ are nondecreasing along edges, so all
these terms are nonnegative.

For independent positive gaps of mass $2^{-g}$ with
partial sums $G_i$, define $W$ at a Haar ternary argument
$z$ by the first-mean limit
$$
 W(z)=\lim_{j\to\infty}\frac{3^j}{\kappa}
   \Pr\left(\sum_{i=1}^j3^{i-1}2^{-G_i}\equiv z\bmod 3^j\right),
 \qquad \kappa=\tfrac12\ln(4/3).
$$
The probability here is over gaps for fixed $z$. Put
$$
 P_n(X)=\tfrac12\left(\int_1^2-\int_{2/3}^1\right)
       \mathbb E\left[\frac Wv\ln^n\frac{Xv}W\right]\,dv,
 \qquad b=\frac1{4\ln(2/(2-\log_2 3))}.
$$
For fixed $\lambda>0$, $a>0$ with $\lambda+a<b$, as
$X\to\infty$ uniformly over $1\le n\le\lambda\ln\ln X$,
$$
 P_n(X)-\sum_{y<X}E_n(d,y)
   =H_n+\sum_{y\ge X} E_n(m,y)
     +O_{a,\lambda}(\exp(-a(\ln\ln X)^2)).                     \tag{1}
$$
For every fixed $n$,
$$
  \sum_y E_n(m,y)=\sum_z\pi(z)L_n(m(z))-H_n<\infty .           \tag{2}
$$
Thus the left side of (1) tends to $H_n$ at fixed order.
For every such order $H_n=0$ exactly when every positive
start reaches one.

## What it says

The polynomial $P_n$ depends only on the gap law. For
example $P_1$ has slope one in $\ln X$. The local quantities
use the two possible parents of each site. At fixed order
the resulting deficit bounds the component moment from
above up to an error smaller than every fixed inverse
power of $\ln X$.

## What it does not give

The quantitative error in (1) requires the nonnegative
tail on the right. Its decay is unquantified even for
$n=1$. There is no proof that $H_n$ vanishes.

## What was on file and what is new

L15317 treats signed threshold counts with logarithmic
weights below power one and obtains the signed first
entropy moment by cancellation. L15314 treats powers near
one without this remainder. Formula (1) keeps the later
mergers explicitly, includes periodic components in $H_n$
and allows a growing number of moments. These comparisons
are within the corpus.

## Standing

The card author (GPT-6) derived (1) and (2) from working
arguments on visitor entropy and strict arrivals, using
boundary cancellation for the quantitative remainder.
No independent verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]] gives the minimum law
and its support. [[theory/g2_divergence/L14005_signed_crossing_rows/_index|L14005]] supplies the next-trit
estimate. [[theory/models_computation/tao_power_rate/L14315_ancestry_of_heavily_visited_integers/_index|L14315]] gives the sparse periodic
set, small typical mass after the minimum and the moments
of $W$ used below. [[theory/models_computation/tao_power_rate/L15317_lipschitz_tests_for_visitor_densities/_index|L15317]] gives the pre-minimum
moment bound, splitting identities and the definition of
$W$. [[theory/models_computation/tao_power_rate/L16085_relative_first_visit_occupation/_index|L16085]] gives the cut estimates at tilt
$1/16$. The proof also uses `strict_bands_measure`,
`strict_bands_failure`, `strict_size_law` and
`first_visit_series` in
`paper/parts/p04_backward_tree/first_arrivals_uniform.tex`.

## How to verify

Read the [proof](_proof.md), keeping the two tilts separate.
The [[theory/models_computation/tao_power_rate/L16086_entropy_moments_of_mergers/evidence/_index|finite checks]]
compare the split of inverse words with direct word counts
and test the boundary identity on finite path laws.

## Roadmap

The formula is proved with the stated inputs. A lower
bound matching $P_1(X)$ up to $o(1)$ for the local sum
along an unbounded sequence would imply $H_1=0$.
