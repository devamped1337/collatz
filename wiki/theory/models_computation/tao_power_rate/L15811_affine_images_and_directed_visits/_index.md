---
name: theory/models_computation/tao_power_rate/L15811_affine_images_and_directed_visits
desc: |
  Compute the exact common measure of affine images of
  the inverse bit laws at and above the entropy threshold.
  Bound its dependence on the matching lengths and detect
  a directed visit between signed odd integers.
tags: []
sources: []
id: L15811
statement: |
  For 0<p<1 let mu_p be the law on Q_3 of
  Z=sum_(j>=1) 3^(j-1) 2^(-H_j), H_j the position of the
  jth one in independent bits with probability p of one.
  Let p_* in (0,1) solve H_2(p_*)=p_* log_2 3 for
  binary entropy in bits. For a word u put g_u=g_(u_1) o ... o g_(u_m),
  g_e(z)=(3^e z+e)/2, and let P_p(u) be its probability.
  For p,q in [p_*,1) and f(x)=ax+b over Q_3, (f_*mu_p)
  and mu_q are mutually singular unless p=q, a,b are
  rational, a!=0 and f g_u=g_v for some finite words.
  In the latter case take t=max(0,-v_2(a),-v_2(b)),
  h=t+v_2(a), v_2(0)=infinity. The largest common
  submeasure is the sum, over these matches at |u|=h,
  |v|=t, of min(P_p(u),P_p(v)) times (g_v)_*mu_p.
  The Hellinger affinity is the sum of sqrt(P_p(u)P_p(v))
  over the same matches. It is O((1+max(h,t))^(-c))
  for some c>0 uniformly on each compact set of biases in
  [p_*,1). Equivalence holds only at p=q and f the identity.
  For equal biases the total variation distance has a
  positive lower bound off the identity on each such compact
  set. On one full set for mu_p two points are related by
  a rational affine map with nonzero slope exactly when
  their decoded bit strings agree after deleting finite
  prefixes, possibly of different lengths.
  For odd integers x,y of either sign put g(y)=v_2(3y+1),
  S(y)=(3y+1)/2^g(y) and A_k(y)=sum_(0<=i<k) g(S^i y).
  For 0<p<1, Z of law mu_p and integers k>=0,d put
  nu=law(Z-x),rho=law(3^k 2^d (Z-y)). For p>=p_*
  the part of nu absolutely continuous with respect to
  rho is their largest common measure. It equals
  p^k (1-p)^(A_k(y)-k)
  times rho when S^k y=x and d=-A_k(y), zero otherwise.
  For all p in (0,1) write M for common mass, gamma for
  M((g_0)_*mu_p,(g_1)_*mu_p). On actual visits with k>=1
  and d=-A_k(y), M(nu,rho) >= p^k (1-p)^(A_k(y)-k)
  times (1+(1-p)gamma/p), with equality at 3 to 5 in
  one step. Gamma is positive iff p<p_*.
  Writing U for the ternary units, every mu_p has support
  U. Below p_* it is equivalent to Haar on U, otherwise
  singular. For p,q below p_* and a!=0 the two affine
  laws overlap iff aU+b meets U, and are equivalent iff
  a is a ternary unit and b is in 3 Z_3. At each such
  pair of biases, the common mass has positive infimum for
  unit a and integral b at three. With exactly one bias
  below p_* the laws are mutually singular.
  [map: inverse shortcut digits on the 3-adic integers]
status: proved
tier: 0
depends_on: [L15023, L14135, L14389, L15033]
created: 2026-12-27T00:30:55Z
updated: 2026-12-27T01:08:12Z
---

# theory/models_computation/tao_power_rate/L15811_affine_images_and_directed_visits

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15811_affine_images_and_directed_visits/_proof|_proof]]: Cut at the two binary lengths, separate the remaining
rational maps and bound the affinity of long matches.
Recover the directed visit criterion by translation.

[[theory/models_computation/tao_power_rate/L15811_affine_images_and_directed_visits/evidence/_index|evidence/]]: Check the letter maps, prescribed cuts, weights and
duration formula for directed visits.

[[theory/models_computation/tao_power_rate/L15811_affine_images_and_directed_visits/power_slopes|power_slopes]]: Exclude nonrational coefficients using the binary
cost of a translation and the finite bounds on
rational maps with positive common mass.

***

**At and above the entropy threshold, two affine copies
share mass only through finite prefixes. Their matches
determine the entire common measure.**

## Statement

Use independent bits $B_i$ with $\Pr(B_i=1)=p$. Let $H_j$
be the position of the $j$th one, starting at position one.
Write $\mu_p$ for the law on $\mathbb Q_3$ of
$$
 Z=\sum_{j\ge1}3^{j-1}2^{-H_j}.
$$
For a finite word $u$ write $P_p(u)$ for its probability
and $g_u$ for the composition of $g_e(x)=(3^e x+e)/2$
in word order, first letter outermost. Allow the empty
word, with map the identity. Use the root $p_*\in(0,1)$ of
$H_2(p_*)=p_*\log_2 3$, with binary entropy in bits.

Take $p,q\in[p_*,1)$ and an affine map $f(x)=ax+b$
over $\mathbb Q_3$. The laws $f_*\mu_p,\mu_q$ have
a nonzero common part exactly when
$$
            p=q,\qquad f g_u=g_v
             \quad\text{for some finite words }u,v.              \tag{1}
$$
Here and below juxtaposition of maps means composition.
Thus $a,b$ must be rational and $a\ne0$. For rational
coefficients with $a\ne0$ take
$$
 t=\max(0,-v_2(a),-v_2(b)),\qquad h=t+v_2(a),
 \qquad v_2(0)=+\infty.
$$
For $q=p$ the largest common submeasure is
$$
    \sum_{u,v}\min(P_p(u),P_p(v))\,(g_v)_*\mu_p,                  \tag{2}
$$
where the sum is over the matches in (1) of lengths
$|u|=h,|v|=t$. For the Hellinger affinity the formula is
$$
         R_p(f)=\sum_{u,v}\sqrt{P_p(u)P_p(v)}
                 \ll (1+\max(h,t))^{-c}.                        \tag{3}
$$
The affinity is the integral of the geometric mean of the
densities against any measure dominating the two laws.
The exponent $c>0$ and the constant are uniform on each
compact subset of $[p_*,1)$.

Equivalence requires $p=q$ and the identity map.
For equal biases on each such compact set the total
variation distance has a positive lower bound off the
identity. Total variation here is the supremum over sets.

For every fixed $p$ in the range there is a Borel set
of full measure with a measurable choice of the inverse
bits. Two points in this set are related by a rational
affine map with nonzero slope exactly when their bit
strings agree after removing finite prefixes, possibly
of unequal lengths.

## A directed visit

For signed odd integers set $g(y)=v_2(3y+1)$,
$S(y)=(3y+1)/2^{g(y)}$ and
$A_k(y)=\sum_{i<k}g(S^i y)$, starting at $i=0$.
For $0<p<1$, $Z$ of law $\mu_p$ and signed odd $x,y$ put
$$
     \nu=\mathcal L(Z-x),\qquad
     \rho=\mathcal L(3^k 2^d(Z-y))
              \quad(k\ge0,\ d\in\mathbb Z,\ k\in\mathbb Z).
$$
For $p_*\le p<1$, the part of $\nu$ absolutely
continuous with respect to $\rho$ is also their
largest common measure. It is
$$
 \begin{cases}
 p^k(1-p)^{A_k(y)-k}\rho,&S^k y=x,\quad d=-A_k(y),\\
 0,&\text{otherwise}.
 \end{cases}
$$
In particular at fixed dates the test applies equally
to a visit to one and to any other prescribed odd site.

## What changes below the threshold

Take $0<p<1$ and put
$\gamma_p=M((g_0)_*\mu_p,(g_1)_*\mu_p)$, with $M$
denoting common mass. On every actual visit $S^k y=x$
with $k\ge1$ and $d=-A_k(y)$ put $w=p^k(1-p)^{A_k(y)-k}$.
Then
$$
             M(\nu,\rho)\ge
                w\left(1+\frac{1-p}{p}\gamma_p\right).
$$
The factor multiplying $w$ is sharp, attained on
the visit from $3$ to $5$. It is strictly greater
than one exactly when $p<p_*$. Thus **any one such
visit** detects the threshold by testing whether
the common mass equals $w$.

Every $\mu_p$ has support $U=\mathbb Z_3^\times$.
It is equivalent to Haar measure on $U$ for $p<p_*$
and singular for $p\ge p_*$. In particular for any
$0<p,q<1$ and $a\ne0$ the remaining affine cases are
as follows.

* With one bias below $p_*$ and the other at or above
  it, the two laws are singular to one another.
* With both biases below $p_*$ the laws overlap
  exactly when $(aU+b)\cap U\ne\varnothing$. They are
  equivalent exactly when $a\in U$, $b\in3\mathbb Z_3$.
  For fixed such biases the common mass has a positive
  lower bound over $a\in U$, $b\in\mathbb Z_3$.

In the visit problem for $p<p_*$, the common mass
is positive for every $d$ when $k=0$. At $k\ge1$
it is positive exactly when $3\nmid x$, regardless
of $y,d$. This is why the bias restriction matters.

## What it says

For $p=q\ge p_*$, overlap for a rational map is a
finite word comparison. For example the words $10,01$
give the maps $(3x+2)/4,(3x+1)/4$. Translation by $1/4$
matches the second to the first. The only match at length
two is this pair, so its common mass is $p(1-p)$.
A nonzero integer translation has no match at the
prescribed lengths, both zero.

## What it does not give

The full set concerns typical codes. It supplies no
conclusion about eventual visits for a specified start.
The power in (3) concerns the lengths of exact matches. It gives
no uniform rate in a finite number of observed trits.
For instance, translation by $3^k$ leaves the first $k$
trits fixed.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15539_finite_families_of_ternary_overlaps/_index|L15539]] and [[theory/models_computation/tao_power_rate/L15540_affine_images_of_a_ternary_gap_law/_index|L15540]] give finiteness at fixed mass
and the affine criterion for gaps of mass $3/4^r$,
the case $p=3/4$. A gap of length $r$ consists of $r-1$
zeroes and a one. Appending a common one to a matched
pair, if necessary, gives words ending at complete gaps.
[[theory/models_computation/tao_power_rate/L15495_directed_visits_as_ternary_overlap/_index|L15495]] gives the directed visit formula for this same
bias. [[theory/models_computation/tao_power_rate/L14506_entropy_at_fixed_duration_and_tilted_syracuse_laws/_index|L14506]](3) already gives the distinction between
singularity and equivalence to Haar measure on the units.
Here (2) and (3) include the threshold. The sharp visit
bound also describes the failure below it. The bounded
conditional entropy assertion
in [[theory/models_computation/tao_power_rate/L15539_finite_families_of_ternary_overlaps/_index|L15539]] and the first-arrival test in [[theory/models_computation/tao_power_rate/L15541_first_arrivals_in_one_ternary_measure/_index|L15541]] are
separate questions.

## Standing

Proved at tier 0. No independent verification is filed.

The authors used GPT-6.3 Astra in joint work on the statement
and proof. A separate reader using the same model examined the
two cuts, the power bound, the coefficient exclusion and the
directed visit test independently of the writers and the card
author. The card author checked the derivation and is
responsible for the final text.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L15023_information_in_the_ternary_record/_index|L15023]] gives the conditional
information rate. [[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]] supplies coalescing lifts
at a fixed count offset. [[theory/models_computation/tao_power_rate/L14389_biased_affine_overlaps/_index|L14389]] supplies the two
finite binary estimates, for the affinity and for runs.
[[theory/models_computation/tao_power_rate/L15033_integrable_powers_of_geometric_offsets/_index|L15033]] gives a density below the threshold. Its
argument through [[theory/models_computation/tao_power_rate/L15032_conditional_offset_given_block_counts/_index|L15032]] uses the rational Subspace
Theorem at infinity, two and three. The sharp factor
itself needs only the bit entropy calculation.
For the Hellinger affinity on matched letters see
also [[theory/models_computation/tao_power_rate/L14027_overlap_of_shortcut_parity_words/_index|L14027]].

## How to verify

Read the [proof](_proof.md) and its
[argument for ternary coefficients](power_slopes.md).
Check the binary residue orientation and the order of
the two cuts in (2). From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15811_affine_images_and_directed_visits/evidence/main.py
```

The [evidence page](evidence/_index.md) describes the checks.

## Roadmap

No mathematical obligation remains for this statement.
