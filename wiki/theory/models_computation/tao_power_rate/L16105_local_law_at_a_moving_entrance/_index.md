---
name: theory/models_computation/tao_power_rate/L16105_local_law_at_a_moving_entrance
desc: |
  On each sufficiently long interval of landing sites a bounded
  test of the orbit after any growing delay has an explicit
  entrance law. Some individual sites receive at least a
  logarithmic excess. The shortest uniform scale is open.
tags: []
sources: []
id: L16105
statement: |
  Use positive T(2x)=x, T(2x+1)=3x+2, J_s odd departures
  before s, Z_s=(T^s,J_s), log binary, theta=log 3,
  gamma=1-theta/2. Draw a uniform integer through X>R
  with X,R integral. Write tau,Y for first date and site
  in [1,R], B=(R/2,R], v=log(X/R). Let G(u) on (1/2,1]
  be the probability that i-theta J_i > -log(2u) for
  every i>=1 on fair independent bits divided by
  2 gamma u ln 2. Use L13897 for fixed odd moduli.
  Fix H_2(1/theta)<b<1, g=1-b. For R,v growing, fixed
  epsilon>0, integral h>=(1/gamma+epsilon)v, intervals
  I of m consecutive sites in B with h=o(m^g), s growing
  and any |F|<=1, uniformly, the expectation of F(Z_s(Y))
  on 1<=tau<=h, Y in I (zero outside) is
  sum_(y in I) G(y/R) F(Z_s(y))/R + o(m/R).
  This includes m>=h^20. Without deadline, summed absolute
  errors over any partition into intervals of growing
  minimum size tend to zero, allowing F per part. With
  maximum size o(R) the joint law of part and Z_s changes
  by o(1) in total variation under uniform replacement
  of Y in its part. One may also test first entry from Y
  in [1,Q], Q=o(R), retaining date, site and absence.
  For large R and subsets A of B, d=|A|/R>0, the sum
  over y in A of sup_(X>R) Pr(1<=tau<=h,Y=y) is
  O_b(d(1+h)^(1+b)) for h>=1, and without deadline is
  O_b(d(1+log(2/d))^(1+b)+R^(-g)). With L15072 including
  its rational Subspace Theorem and vector inputs one
  may take b=0.906311 and m>=h^11. For X=R^2 and
  h=ceil(6 log R), at least c sqrt R sites each have
  probability >=c(log R)/R by h, for some c>0 and large
  R, using only L14134 at modulus one. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13897, L14134, L15072]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16105_local_law_at_a_moving_entrance

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16105_local_law_at_a_moving_entrance/_proof|_proof]]: Cut before the last halving at the first maximum of a penalized
inverse multiplier. Average the ternary factor of short suffixes
and count the long ones by parity or by images.

[[theory/models_computation/tao_power_rate/L16105_local_law_at_a_moving_entrance/evidence/_index|evidence/]]: Compare forward and reversed extremum dates, test the
inverse examples, and enclose the entropy by fractions.

***

**First entrance in a moving interval admits a local density
when the observed path starts after a growing delay.**

## Statement

Use the positive shortcut $T(2x)=x$, $T(2x+1)=3x+2$,
$J_i(x)$ counting odd departures before date $i$, and
$Z_i(x)=(T^i x,J_i(x))$. Write $\log=\log_2$,
$\theta=\log 3$, $\gamma=1-\theta/2$, $\kappa=\gamma\ln 2$.
For independent fair bits with partial sums $C_i$, put
$S_i=i-\theta C_i$ and
$$
 G(u)=\frac{\Pr(S_i>-\log(2u)\text{ for every }i\ge1)}
                {2\kappa u},\qquad 1/2<u\le1.
$$

Draw a uniform integer from 1 through $X$ for integers
$X>R\ge1$. Let $\tau$ be its first entry date into $[1,R]$
including date zero, infinite on absence. Write $Y$ for the
entry site, $B=(R/2,R]\cap\mathbb Z$, $v=\log(X/R)$.
All entrance tests below count only $1\le\tau<\infty$.
Take $H_2(1/\theta)<b<1$, $g=1-b$, with $H_2$ binary entropy.
Use the fixed-modulus estimate of L13897.

**Local law.** Let $R,v,s\to\infty$ and fix $\epsilon>0$.
Take integer $h\ge(1/\gamma+\epsilon)v$ and an interval
$I\subset B$ of $m$ integers with $h=o(m^g)$. Uniformly in
these data and $f(y)=F(Z_s(y))$, $|F|\le1$,
$$
 \mathbb E\!\left[f(Y)\mathbf1_{\{1\le\tau\le h,\ Y\in I\}}\right]
   =\frac1R\sum_{y\in I}G(y/R)f(y)+o(m/R).                    \tag{1}
$$
In particular $m\ge h^{20}$ suffices, choosing $b=0.94999$.

With no deadline the sum of absolute errors in (1) tends
to zero over any partition of $B$ into intervals of growing
minimum size. Allow a separate $F$ on each part and a common
$s$. If the maximum size is $o(R)$, replacing $Y$ by a uniform
site of its part changes the joint law of part and $Z_s$ by
$o(1)$ in total variation. Keep a separate symbol for starts
excluded from the tests. Both versions also allow tests of
first entry from $Y$ into $[1,Q]$, for $1\le Q=o(R)$, keeping
date, site, and absence.

**Concentration.** For nonempty $A\subset B$, $d=|A|/R$,
large $R$, and $h\ge1$,
$$
 \begin{aligned}
 \sum_{y\in A}\sup_{X>R}\Pr_X(1\le\tau\le h,Y=y)
     &\ll_b d(1+h)^{1+b},\\
 \sum_{y\in A}\sup_{X>R}\Pr_X(1\le\tau<\infty,Y=y)
     &\ll_b d(1+\log(2/d))^{1+b}+R^{-g}.
 \end{aligned}                                                \tag{2}
$$
Assuming also L15072 with its finite-place rational Subspace
Theorem and vector inputs, one may take $b=0.906311$ above.
Then $m\ge h^{11}$ suffices.

**Obstruction.** For $X=R^2$, $h=\lceil6\log R\rceil$, and
large $R$, at least $c\sqrt R$ sites each receive mass at
least $c(\log R)/R$ by $h$, for some absolute $c>0$. This
part needs only L14134 at modulus one.

## What it says

Even an arbitrarily slowly growing delay allows the exact
future state and odd count. The weight $G$ retains the jumps
from short inverse paths. The suprema in (2) allow a different
sample size for each site.

## What it does not give

The obstruction rules out (1) on arbitrary intervals of size
$o(\log R)$ in its example, even with $f=1$. The scale between
that length and the sufficient powers is unresolved. Agreement
of laws does not assert a meeting of the two paths.

## What was on file and what is new

L15067 keeps the actual site masses in a two-clock estimate.
L15800 approximates these masses in aggregate using ternary
digits. Here the delayed test removes the ternary dependence
on each qualifying interval, with an error relative to its
length divided by $R$. L13822 bounds concentrations before a
tilted minimum for a different sample. The comparison covers
the ledger and related entrance, parity, and maximal visit
claims including L15073. No outside priority claim is made.

## Standing

The statement and method come from working notes on local
entrance. The card author (GPT-6) derived the argument below,
including the two separate long-suffix bounds, and read the
listed results as inputs. No independent review is relied on.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897]]
removes a fixed odd modulus from a delayed state test in
the strict count and in the short suffixes.
[[theory/g2_divergence/L15072_translated_images_with_two_orders/_index|L15072]]
supplies the optional bound on images of a translated interval,
including the vector inequalities of L14098 and the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
through that claim. The library checks the theorem statement
and imports its proof.
[[theory/models_computation/tao_power_rate/L14134_first_visits_in_growing_residue_classes/_index|L14134]]
at modulus one supplies the disjoint arriving paths for the
obstruction without a Subspace Theorem hypothesis.

## How to verify

In the [proof](_proof.md) check the date of the maximum,
the normalization after a backward odd step, and the order
of the two limits in truncating the suffix. The
[finite checks](evidence/_index.md) compare actual entries
with the cut and verify the inverse construction.

## Roadmap

The minimum length for uniform local accuracy remains open.
