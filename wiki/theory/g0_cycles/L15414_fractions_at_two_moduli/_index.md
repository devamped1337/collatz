---
name: theory/g0_cycles/L15414_fractions_at_two_moduli
desc: |
  Bound the number of reduced fractions in any real interval
  subject to two arbitrary residue tests, one binary and one
  ternary. A Fourier bound needs no input on exponential sums.
  Two other bounds use separate Kloosterman and Hecke hypotheses.
tags: []
sources: []
id: L15414
statement: |
  Let D>=1, U>0, P=2^t and Q=3^j for integers t,j>=0.
  Set V=D^2 U, K=V/P. For arbitrary sets A mod P and B mod Q
  put Z=|A||B|. Count reduced n/d in any interval of length U,
  D<=d<2D, gcd(d,6)=1, with residues in A and B respectively.
  Uniformly, with every epsilon>0, the count is
  (a) O_epsilon(Z K/Q+D(2+PQ/U)^epsilon
  sqrt(Z(1+U/P)(1+U/Q))).
  (b) For K>=1 and 100K<=Q, assume W, the bound
  |sum_(x mod d)^* e((ax+b inv_d(x))/d)|<=tau(d)sqrt(d gcd(a,b,d))
  for all integers a,b and d>=1 prime to six, summing over units,
  with e(u)=exp(2 pi i u) and tau the divisor count. The count is
  O_epsilon(Z K/Q + sqrt(Z(V/Q+1+(2DK)^epsilon K
  (D^(3/2)sqrt(1+U)+DU)))).
  (c) For U,K>=1 and Q>C K with C sufficiently large absolute,
  assume H. For every even character chi mod Q the operator
  P^(-1/2) sum_(ad=P, a,d>0) chi(a) sum_(r mod d) f((az+r)/d)
  has norm <=(t+1)P^(7/64) on weight-zero hyperbolic L^2
  at Gamma_0(Q^2) with f(gz)=chi(g_22)f(z), omitting constants
  for trivial chi. Then the count is
  O(|A|+Z K/Q+(1+ln(2V))^2 sqrt(Z V(1/Q+P^(-25/64)sqrt U))).
  [map: none, reduced fractions]
status: proved
tier: 0
depends_on: []
created: 2026-12-26T08:11:36Z
updated: 2026-12-26T08:11:36Z
---

# theory/g0_cycles/L15414_fractions_at_two_moduli

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15414_fractions_at_two_moduli/_proof|_proof]]: Summation over signed numerators produces a divisor sum for
each Fourier frequency. Parseval in the two residue systems
gives part (a). Two separate second moments give (b) and (c).

[[theory/g0_cycles/L15414_fractions_at_two_moduli/determinant|determinant]]: Center the ternary test at the scale of the determinant.
A Fourier line vanishes before completion, allowing a divisor
estimate even for frequencies sharing factors with the modulus.

[[theory/g0_cycles/L15414_fractions_at_two_moduli/evidence/_index|evidence/]]: Test Möbius inversion, the missing Fourier line, and the
finite projective average with exact integer sums.

[[theory/g0_cycles/L15414_fractions_at_two_moduli/projective|projective]]: Derive the vector operator bound from a scalar Hecke norm.
Average over exact ternary levels, then over reduced bases of
each binary lattice. The interval can have arbitrary location.

***

**The two tests can select arbitrary sets of residues even when the
product of the moduli exceeds the determinant bound for the interval.**

## Statement

Let $D\ge1$, $U>0$, $P=2^t$, $Q=3^j$ for integers $t,j\ge0$.
Take sets $A$ modulo $P$ and $B$ modulo $Q$. Write
$$
 V=D^2U,\qquad K=V/P,\qquad Z=|A||B|.
$$
In any real interval of length $U$ count the distinct reduced
fractions $n/d$ with $D\le d<2D$, $(d,6)=1$,
$n/d\bmod P\in A$, and $n/d\bmod Q\in B$. Residues use the
modular inverse of $d$. Either endpoint may be included.
The following upper bounds for this count $N$ are uniform
in the interval and both sets.

**(a) Fourier series.** For every $\varepsilon>0$,
$$
 N\ll_\varepsilon
 \frac{ZK}{Q}+D(2+PQ/U)^\varepsilon
            \sqrt{Z(1+U/P)(1+U/Q)}.
$$

**(b) Centered second moment.** Assume **W**. With
$e(y)=\exp(2\pi i y)$ and $\tau$ the divisor count, this is
$$
 |\mathcal K(a,b;d)|\le\tau(d)\sqrt{d\gcd(a,b,d)},\qquad
 \mathcal K(a,b;d)=\sum_{x\bmod d}^{*}e((ax+b\bar x)/d)
$$
for every $d\ge1$ prime to six and all integers $a,b$. The star
restricts to units and $\bar x$ is the inverse. If $K\ge1$
and $100K\le Q$, then for every $\varepsilon>0$,
$$
 N\ll_\varepsilon \frac{ZK}{Q}+
 \sqrt{Z\left(\frac VQ+1+(2DK)^\varepsilon K
              (D^{3/2}\sqrt{1+U}+DU)\right)}.
$$

**(c) Projective second moment.** Assume **H**, the following
scalar bound. Let $\Gamma_0(Q^2)$ be the integral determinant-one
matrices with lower left entry divisible by $Q^2$. For every even
character $\chi$ modulo $Q$ use the space of functions on the upper
half-plane satisfying $f(\gamma z)=\chi(\gamma_{22})f(z)$ for
$\gamma\in\Gamma_0(Q^2)$, with the $L^2$ norm for hyperbolic
measure on a fundamental domain. Omit the constants for trivial
$\chi$. Require on this space
$$
 \|T_P\|\le(t+1)P^{7/64},\qquad
 T_Pf(z)=\frac1{\sqrt P}\sum_{\substack{ad=P\\a,d>0}}
           \chi(a)\sum_{r\bmod d} f((az+r)/d).
$$
If $U,K\ge1$ and $Q>C K$ for a sufficiently large absolute $C$,
then
$$
 N\ll |A|+\frac{ZK}{Q}+
       (1+\ln(2V))^2\sqrt{ZV(Q^{-1}+P^{-25/64}\sqrt U)}.
$$

## What it says

The common term $ZK/Q$ is what proportion $Z/(PQ)$ would
give among $V$ points. In (b) removing a ternary average makes
a whole line of Fourier coefficients vanish. In (c) the same
choice of scale allows us to distinguish the short vectors
in each binary lattice. Averaging over the exact ternary levels
then gives $1/Q$ inside the square root.

## What it does not give

These are upper bounds. When the two residue conditions are
sparse the error can exceed the common term. Parts (b) and (c)
are separate implications.

## What was on file and what is new

The [[../library/heathbrown_2000_arithmetic_applications_kloosterman_sums/equation_3|prime modulus estimates in Heath-Brown's survey]]
concern complete sums. The
[[../library/shparlinski_2012_modular_hyperbolas/theorem_13|fixed box estimate (10) for a modular hyperbola]]
concerns one modulus and a unit right side. Here the real
interval and both sets test the same fraction as the denominator
varies. In (b) the hyperbola can have a nonunit right side.

**The search behind "new".** The search on 2026-12-26 covered
`wiki/lemmas.md`, theory, research, and the library for
Kloosterman sums, Hecke operators and eigenvalues, projective
lines, two moduli, rational points, $D^2X$, and $P^{-25/64}$.
It found the source comparisons above. No outside priority
search was made.

## Standing

Author-recorded, tier 0. An Astra writer gave the three
estimates in a working text. Separate Astra readers challenged
the Fourier and determinant arguments, the operator reduction,
and the projective and lattice steps independently of the writer
and this card's Astra author. The author read the complete text and
derived all three bounds from the stated inputs. No independent
verification record is filed.

**Dependency roles.** Part (a) uses Fourier series and elementary
arithmetic. Part (b) assumes W, the composite Weil bound in
[Ganguly and Guria, (2.4)](https://arxiv.org/abs/2410.04637v3).
The prime case cited in the library does not by itself give the
form used in the completion. Part (c) assumes H alone. The
[operator calculation](projective.md) explains the normalization
and the connection with the weight-zero spectrum in
[Knightly and Li, Sections 4–6](https://arxiv.org/abs/1202.0189v1)
and the exponent in
[Blomer and Brumley, Theorem 1](https://arxiv.org/abs/1003.0559v4).
The author read the cited formula for W, the relevant operator
and spectrum formulas, and the exponent statement in text form.
The external proofs were not reconstructed. Neither W nor H is
claimed here.

## How to verify

Check the frequency indexing in the [proof](_proof.md),
the zero line in the [completion](determinant.md), and
the norms before and after passing to a cover in the
[projective argument](projective.md). The
[finite checks](evidence/_index.md) test cancellation and the
finite group estimate separately.

## Roadmap

[[theory/g0_cycles/L15415_multipliers_in_rational_intervals/_index|L15415 uses these estimates at an intermediate date]]
to count rational starts with a lower bound on the multipliers.
The spectral and Kloosterman inputs remain explicit hypotheses.
