---
name: theory/g2_divergence/L16097_irreducible_factor_at_the_dyadic_root
desc: |
  For a positive integer escape with sublinear log height, one
  irreducible factor of each truncation of the even-count series
  has asymptotically full degree. Its scaled conjugates become
  uniform on the circle. This is a necessary condition on escape.
tags: []
sources: []
id: L16097
statement: |
  Start the shortcut T at a positive odd integer x. Use natural
  logs. Put x_i=T^i x, X_i=4x_i+1, E_i the number of even
  departures before i, P_n(z)=X_0+sum_{i=0}^n 3^{E_i}z^i,
  H=max_{0<=i<=n+1} log X_i, L=1+max(0,log(n/H)).
  For n>=1 with x_0,...,x_n distinct, P_n has just one
  irreducible factor A in Z[z] up to sign with even constant
  term. It occurs once and contains the unique root a in
  2 Z_2, with v_2(2/3-a)=n+1. Put d=deg A, k=n-d.
  Then k=O(H L^(111/10)), improving to O(H L) for squarefree
  P_n, in particular for odd n. The average of any function
  f on C bounded by one with Lipschitz constant at most one
  over the d roots of A(2z/3) differs from its uniform circle
  mean by O(sqrt(H/d)). Constants are absolute. Along a fixed
  escape with log x_i=o(i), d/n tends to one and these roots
  equidistribute on the unit circle. If on that escape
  H=o(sqrt(n)/log n), P_n is irreducible for a relative
  density one set of prime n. [map: shortcut T]
status: proved
tier: 0
depends_on: [L15339]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g2_divergence/L16097_irreducible_factor_at_the_dyadic_root

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L16097_irreducible_factor_at_the_dyadic_root/_proof|_proof]]: A weighted coefficient minimum controls the discriminant.
Reflect roots into the disk and bound their logarithmic
potential at the evaluation point using positivity.

[[theory/g2_divergence/L16097_irreducible_factor_at_the_dyadic_root/evidence/_index|evidence/]]: Factor finite truncations, check the valuation of the even
factor, and test the weighted discriminant inequality.

***

**At every length on a subexponentially growing escape, the
factor carrying the even 2-adic root has degree $n-o(n)$.**

## Statement

Start at an odd integer $x>0$ and set $x_i=T^ix$, where
$T(2u)=u$ and $T(2u+1)=3u+2$. Write $X_i=4x_i+1$, let $E_i$
count the even $x_j$ for $0\le j<i$, and put $U_i=3^{E_i}$.
Use natural logs. For $n\ge1$ with $x_0,\ldots,x_n$ distinct put
$$
 P_n(z)=X_0+\sum_{i=0}^n U_i z^i,\qquad
 H=\max_{0\le i\le n+1}\log X_i,\qquad
 L=1+\max(0,\log(n/H)).
$$

There is a unique irreducible factor $A$ in $\mathbb Z[z]$ up
to sign with even constant coefficient. It has multiplicity one.
It contains the unique root $a$ of $P_n$ in $2\mathbb Z_2$,
and $v_2(2/3-a)=n+1$. Write $d=\deg A$ and $k=n-d$. Then
$$
 k\ll H L^{111/10},\qquad
 k\ll H L\quad\text{if }P_n\text{ is squarefree}.
$$
Odd $n$ always gives the second bound. For the roots $w_j$ of
$A(2z/3)$ and uniform probability $\sigma$ on the unit circle,
$$
 \left|\frac1d\sum_{j=1}^d f(w_j)-\int f\,d\sigma\right|
       \ll \sqrt{H/d}
$$
for every $f:\mathbb C\to\mathbb C$ bounded by one with
Lipschitz constant at most one. All constants are absolute.

On a fixed escape with $\log x_i=o(i)$ this gives $d/n\to1$
and weak convergence of the scaled root measures to $\sigma$.
If also $H=o(\sqrt n/\log n)$, the proportion of primes $n\le Y$
with $P_n$ irreducible tends to one as $Y\to\infty$.

## What it says

The orbit forces an especially close approximation to $2/3$
at the prime two. The same irreducible factor accounts for
almost all complex roots in the sublinear height regime.
An even initial value can first be divided down to an odd one.

## What it does not give

Neither the existence nor the exclusion of such an escape
follows. Even for distinct inputs the truncation can factor.
At $x=213$ and $n=3$ the factors are $3z+14$ and $3z^2-13z+61$.

## What was on file and what is new

L15339 controls ranks of matrices of cumulative powers in
prescribed blocks. Here the object is a single irreducible
factor of the even-count polynomial without a block hypothesis.
This comparison concerns these results only.

## Standing

The statement and argument come from working notes. The card
author (GPT-6) read the full argument and derived the estimates
below, including the discriminant and prime counts. The checks
are author checks.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.** [[theory/g1_tower/L15339_rank_in_arbitrary_plateau_windows/_index|L15339]]
supplies only the two-sided rotation estimate of Section 8 of
its proof, used for the exponent $111/10$ when factors can
repeat. Its block hypotheses are absent from that estimate.
The squarefree bound, the convergence conclusions, and the
prime assertion need no quantitative rotation bound.

## How to verify

Read the [proof](_proof.md), checking the scaling at three,
the conjugation in the reflection of roots, and where roots
are counted with multiplicity. Run the
[exact checks](evidence/_index.md) on finite truncations.

## Roadmap

The argument leaves open how often a small complementary
factor can occur without the stronger height condition.
