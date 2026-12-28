---
name: theory/models_computation/tao_power_rate/L16122_digit_ranks_of_rounded_powers
desc: |
  A contiguous digit block of a rounded algebraic multiple
  of a rational with fixed prime support has nearly full
  rational Hankel rank up to a denominator cap. The cap can
  be sharp. The error is relative to the whole digit length.
tags: []
sources:
  - "J.-H. Evertse and R. G. Ferretti, A further improvement of the Quantitative Subspace Theorem, Annals of Mathematics 177 (2013), 513–590, (1.1)"
id: L16122
statement: |
  Assume the number-field Subspace Theorem of Evertse and
  Ferretti (1.1) in dimension two. Fix an integer b>=2,
  a finite set S of rational primes including those of b,
  C>=1 and a positive real algebraic xi. Let W be positive
  rational supported on S in numerator and denominator,
  w a positive integer with |w-xi W|<=C and base-b digits
  d_0,...,d_(M-1) from low to high, d_(M-1) nonzero.
  Require the reduced numerator and denominator of W each
  <=b^(CM). For integers s>=0, L>=1, s+L<=M, r,t>=1,
  r+t=L+1 put T=log_b den(xi W/b^(s+L)) if xi is rational,
  using the reduced positive denominator, and T=infinity
  otherwise. Uniformly as M tends to infinity the matrix
  (d_(s+i+j)) for 0<=i<r, 0<=j<t has rational rank at least
  min(r,t,T)-o(M). When L>>M and T>=L/2-o(M), the least
  orders of both homogeneous and affine rational recurrences
  on this block, in either direction, are L/2+o(M). An order
  h uses fixed coefficients to predict every digit after
  the first h from its h predecessors. For xi=1, w=W=b^u a^n
  with fixed a>=2 coprime to b, n>=1, k the length of a^n,
  u>=k integral, the full block has T=k and rank exactly k
  for r,t>=k. [map: base-b digits]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16122_digit_ranks_of_rounded_powers

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16122_digit_ranks_of_rounded_powers/_proof|_proof]]: A rank deficit supplies a small integer relation. Removing
factors that vanish at the digit base gives two separated
ends. The Subspace Theorem forces the slope joining them
to be exact.

[[theory/models_computation/tao_power_rate/L16122_digit_ranks_of_rounded_powers/evidence/_index|evidence/]]: Exhaust short digit strings over two alphabets. Check the
rank profile, both recurrence orders, and the sharp rank
examples by integer elimination.

***

**A large deficit in the rank of digit translates forces an
exact rational relation with the power being rounded.**

## Statement

Assume the finite-place Subspace Theorem over number fields
in dimension two. Fix a base $b\ge2$, a finite set of primes
$S$ containing those of $b$, a constant $C\ge1$, and a
positive real algebraic number $\xi$. Let $W$ be positive
rational with reduced numerator and denominator supported on
$S$. Take an integer
$$
 w=\sum_{i=0}^{M-1}d_i b^i,\qquad 0\le d_i<b,\quad d_{M-1}>0,
 \qquad |w-\xi W|\le C,
$$
and require the numerator and denominator each to be at most
$b^{CM}$. For any contiguous block of length $L\ge1$ at
positions $s,\ldots,s+L-1$ put
$$
 T=\begin{cases}
 \log_b\operatorname{den}(\xi W/b^{s+L})&\xi\in\mathbb Q,\\
 +\infty&\xi\notin\mathbb Q.
 \end{cases}
$$
Here $\operatorname{den}$ means the reduced positive
denominator. Uniformly in the data for fixed $b,S,C,\xi$,
as $M\to\infty$, every positive shape $r+t=L+1$ satisfies
$$
 \operatorname{rank}_{\mathbb Q}(d_{s+i+j})_{0\le i<r,\ 0\le j<t}
 \ge\min(r,t,T)-o(M).
$$
If $L\gg M$ and $T\ge L/2-o(M)$, each of the least homogeneous
and affine rational recurrence orders is $L/2+o(M)$, in either
direction. An order $h$ predicts every digit after the first
$h$ by a fixed rational linear combination of its $h$
predecessors, plus a fixed rational constant in the affine case.

The denominator cap is attained. Take fixed $a\ge2$ coprime
to $b$, let $k$ be the base-$b$ length of $a^n$ for $n\ge1$,
and put $w=W=b^u a^n$ for any integer $u\ge k$, $\xi=1$.
For the full block $T=k$ and the rank is $k$ whenever $r,t\ge k$.

## What it says

Every block of length at least a fixed positive fraction of
the digit length has nearly full rank in powers of three
written in base two and powers of two in base three. The
same holds for rounded powers of $3/2$ and $9/8$ in any
base. More generally this applies to $(p/q)^n$ times a
fixed positive rational, with coprime integers $2\le q<p\le q^3$,
rounded with bounded error.

## What it does not give

This is a qualitative bound over the rationals. The error
may exceed the length of a short block. Rounding a power
once differs from iterating a rounded map. No conclusion
about an actual orbit under the latter follows here.

## What was on file and what is new

[[theory/models_computation/L15425_digit_packing/_index|L15425]]
controls support in families of rational digit rows.
[[theory/models_computation/tao_power_rate/L15426_clusters_of_algebraic_powers/_index|L15426]]
controls the clustering of large rounding errors. The
matrix here tests linear dependence of translates within
one integer. The finite prime support cancels the moving
multiplier in the product of local absolute values.

**The search behind "new".** The internal comparison covered
the ledger, theory, research pages, and library cards for
Hankel ranks, digit changes, and rounded powers. No outside
priority is claimed.

## Standing

Proved at tier 0. A GPT-6 research writer supplied the
rank and recurrence argument. A separate GPT-6 reader
examined the working proof, including the shape argument
and recurrence examples. The GPT-6 card author rederived
the proof, including the small relation and the exceptional
lines, and supplied the exact rank example. No independent
verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
This focused reading confers no tier.

**Dependency roles.** The
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|Subspace Theorem in (1.1) of Evertse and Ferretti]]
places points in finitely many lines for a fixed normal
field containing $\xi$, using the infinite places and
those over $S$. The library records claims checked at
statement level. The theorem is assumed. The rank example
is elementary.

## How to verify

Check the rank reflection and removal of each factor
$X-b$ in the [proof](_proof.md). Verify the local degree
weights at the infinite places and the denominator of
the resulting exact slope. The [finite checks](evidence/_index.md)
exercise every shape on short words and examples attaining
the cap.

## Roadmap

The estimate gives no effective scale for a specified
fractional deficit.
