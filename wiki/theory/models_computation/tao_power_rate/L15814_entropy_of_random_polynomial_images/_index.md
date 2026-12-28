---
name: theory/models_computation/tao_power_rate/L15814_entropy_of_random_polynomial_images
desc: |
  At gap entropy below one trit, a polynomial image with no
  linear entropy gain forces sublinear coefficient entropy
  under the conditional information bound and uniformly
  sublinear minimum valuation among nonconstant coefficients.
tags: []
sources: []
id: L15814
statement: |
  Use a reference law of independent positive integer
  gaps of common law pi, with finite
  exponential moment and entropy 0<s=H(pi)<log_2 3.
  For n gaps G let X=sum_(j=1)^n 3^(j-1) 2^(-H_j)
  modulo 3^n where H_j sums the first j gaps. Put
  R_n=Z/(3^n). All entropies and divergences are in bits.
  Fix D>=1. Consider any changing laws of G and a
  formal polynomial M over R_n of degree at most D. Suppose
  E D_KL(Law(G|M) || pi^n)=o(n), and the minimum
  valuation of its nonconstant coefficients is o(n)
  uniformly on the support. Then H(M(X))<=sn+o(n)
  implies H(M)=o(n) for the entire coefficient vector.
  The same implication holds for any R_n-valued M
  under the corresponding conditional divergence bound with
  M(X) replaced by F(X,M), where F:R_n^2 -> R_n
  is a fixed function at each depth, isometric in each
  variable separately for the ternary distance.
  Consequently for every epsilon>0 some c>0 works
  for all large n and every set A of <=2^((s+c)n)
  residues. At most 2^(epsilon n) polynomial vectors
  of degree <=D with a nonconstant coefficient of
  valuation <=cn put probability >=2^(-cn) in A
  under the original gap law. The same count applies
  to formal coefficient vectors with overlap >=2^(-cn)
  with the input law, with no coefficient restrictions.
  Overlap is the sum of pointwise minima of the two laws.
  Under the reference law, with M independent of X
  and of maximum atom <=2^(-epsilon n),
  the probability of F(X,M) in A is <=2^(-cn) uniformly
  in F as above.
  [map: independent inverse gaps modulo powers of three]
status: proved
tier: 0
depends_on: [L15023]
created: 2026-12-27T00:30:55Z
updated: 2026-12-27T05:42:50Z
---

# theory/models_computation/tao_power_rate/L15814_entropy_of_random_polynomial_images

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15814_entropy_of_random_polynomial_images/_proof|_proof]]: Compare digit entropies after linearization. Recover
coefficients by interpolation at separated prefixes
and bound exceptional changes of the original law.

[[theory/models_computation/tao_power_rate/L15814_entropy_of_random_polynomial_images/evidence/_index|evidence/]]: Check trit entropy increments, conditional permutations
and reconstruction from polynomial values.

***

**Under the conditional divergence bound (1), consider
bounded-degree polynomials with a nonconstant coefficient
of valuation $o(n)$ uniformly on the support. If output
entropy is at most $sn+o(n)$, the entire coefficient
vector has entropy $o(n)$.**

## Statement

Let $\pi$ be a distribution on the positive integers
with a finite exponential moment and entropy
$0<s=H(\pi)<\theta=\log_2 3$. Use bits for entropy
and divergence. For a word $G=(g_1,\ldots,g_n)$
define
$$
 X=\sum_{i=1}^n 3^{i-1}2^{-(g_1+\cdots+g_i)}
             \bmod 3^n,\qquad R_n=\mathbb Z/(3^n).
$$
The reference law is $\pi^n$. Denote by $\mu_n$ the
law of $X$ under it.

Fix $D\ge1$. Let $M$ be the coefficient vector of a
polynomial of degree at most $D$ over $R_n$. Allow a
different joint law of $G,M$ at each depth $n$, with
$$
     \mathbb E D_{\rm KL}(\mathcal L(G\mid M)\Vert\pi^n)=o(n).
                                                               \tag{1}
$$
Require that some coefficient of degree at least one
have valuation $o(n)$ uniformly on the support, allowing
the index to vary with the polynomial. Then
$$
             H(M(X))\le sn+o(n)
                     \quad\Longrightarrow\quad H(M)=o(n).      \tag{2}
$$
This counts formal coefficient vectors, including any
that induce the same function.

A second version takes $M\in R_n$ and a prescribed
function $F_n:R_n^2\to R_n$ preserving ternary distance
in either variable with the other fixed. Under (1),
$$
             H(F_n(X,M))\le sn+o(n)
                     \quad\Longrightarrow\quad H(M)=o(n).      \tag{3}
$$

Return to the reference gap law. For any $\epsilon>0$
there is $c>0$ such that for all sufficiently large $n$
and any fixed $A\subset R_n$ of size at most $2^{(s+c)n}$
the following hold.

* At most $2^{\epsilon n}$ coefficient vectors of degree
  at most $D$ with a nonconstant coefficient of valuation
  at most $cn$ have $\Pr(M(X)\in A)\ge2^{-cn}$.
* At most $2^{\epsilon n}$ coefficient vectors of this
  degree bound have overlap at least $2^{-cn}$ between
  the law of $M(X)$ and $\mu_n$. Here overlap is the
  sum of the pointwise minima. There is no restriction
  on the coefficient valuations in this assertion.
* For any $F_n$ as in (3) and a residue $M$ independent
  of $X$ with maximum atom at most $2^{-\epsilon n}$,
  one has $\Pr(F_n(X,M)\in A)\le 2^{-cn}$.

## What it says

The target in the first count can be chosen arbitrarily.
Among bounded-degree polynomials with a nonconstant
coefficient of valuation at most $cn$, few images have
substantial probability on a common list of roughly
the size of the original source.
Addition of independent noise with exponentially small
atoms has the same small-set obstruction by (3).

## What it does not give

This count can leave individual maps, including the
identity. The condition on a nonconstant coefficient
in the first count is essential. Constant polynomials
taking values in the target already give one vector
per target point. At full trit entropy the strict gain
in the proof disappears.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15023_information_in_the_ternary_record/_index|L15023]] gives the information rate of one source and
[[theory/models_computation/tao_power_rate/L14046_power_sums_of_ternary_offsets/_index|L14046]] also gives its Shannon rate. Here the extra
information comes from a random vector of coefficients,
possibly dependent on the input under (1). The proof
recovers those coefficients up to a small entropy cost
from polynomial values at several initial residues.
The count at growing precision differs from the sum
over exact affine changes in [[theory/models_computation/tao_power_rate/L15813_sums_of_affine_overlaps/_index|L15813]].

## Standing

Proved at tier 0. No independent verification is filed.

The authors used GPT-6.3 Astra in joint work on the statement
and proof. A separate reader using the same model examined the
trit comparison, polynomial interpolation, isometries and
exceptional sets independently of the writers and the card
author. The card author checked the derivation and is
responsible for the final text.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L15023_information_in_the_ternary_record/_index|L15023]] gives the limit of
the mean entropy of a trit. The proof derives the
stability, interpolation and digit comparisons from it.

## How to verify

Read the [proof](_proof.md). Check the conditioning
before the Latin square comparison and the precision
remaining after interpolation. From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15814_entropy_of_random_polynomial_images/evidence/main.py
```

The [evidence page](evidence/_index.md) describes the checks.

## Roadmap

No mathematical obligation remains for this statement.
