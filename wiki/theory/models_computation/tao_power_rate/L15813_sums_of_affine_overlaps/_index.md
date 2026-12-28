---
name: theory/models_computation/tao_power_rate/L15813_sums_of_affine_overlaps
desc: |
  At and above the entropy threshold high powers of
  the common mass are summable over all affine maps.
  Lower powers can fail even on dyadic translations.
tags: []
sources: []
id: L15813
statement: |
  Let H_j be the position of the jth one in independent
  bits of bias p and mu_p the law on Q_3 of the sum
  sum_(j>=1) 3^(j-1) 2^(-H_j). Fix a compact subset I
  of [p_*,1), where p_* in (0,1) solves
  H_2(p_*)=p_* log_2 3 in bits.
  For positive dimensions m,l let nu and lambda be
  products of m and l laws mu_p respectively, with
  all biases in I, chosen separately. Let R(F) be
  the Hellinger affinity of F_*nu and lambda, M(F)
  the mass of their largest common submeasure.
  There is a positive integer r depending only on I
  such that sum_F R(F)^r=O_(I,m,l)(1) over all affine
  maps F:Q_3^m -> Q_3^l. In particular the number with
  M(F)>=eta>0 is O_(I,m,l)(eta^(-r)).
  Conversely, in the scalar case with equal biases p
  let alpha=max(1,x log_2 3) and
  B=2 H_2(x)+x log_2 p+(1-x) log_2(1-p) for 0<x<1.
  The sum over translations by dyadic rationals alone
  of M(F)^r diverges if r>=1 and r B>(r-1) alpha.
  In particular it diverges through r=57.19 for
  p_*<=p<=67/110 and through r=9.99 for p_*<=p<=3/4,
  including every smaller positive power.
  [map: affine images of inverse shortcut digit laws]
status: proved
tier: 0
depends_on: [L15811, L15812, L14389]
created: 2026-12-27T00:30:55Z
updated: 2026-12-27T01:08:12Z
---

# theory/models_computation/tao_power_rate/L15813_sums_of_affine_overlaps

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15813_sums_of_affine_overlaps/_proof|_proof]]: Group maps by binary lengths and slope. Count the
events of small binary cost for convergence and use
equal-count words for divergence.

[[theory/models_computation/tao_power_rate/L15813_sums_of_affine_overlaps/evidence/_index|evidence/]]: Check the finite grouping of prefix pairs and the
strict power inequalities by integer comparisons.

***

**One finite power makes the affinities summable over
all affine maps. At the entropy threshold even the
57th power of the common mass fails for translations.**

## Statement

Use the laws $\mu_p$ of [[theory/models_computation/tao_power_rate/L15811_affine_images_and_directed_visits/_index|L15811]]. Thus $\mu_p$ is the law
of the ternary sum $\sum_{j\ge1}3^{j-1}2^{-H_j}$, where
$H_j$ is the position of the $j$th one in independent
bits of bias $p$. Use binary entropy $H_2$ in bits,
$\theta=\log_2 3$ and the root $p_*\in(0,1)$ of
$H_2(p_*)=p_*\theta$.

Let $I$ be a compact subset of $[p_*,1)$. Let
$\nu,\lambda$ be products of $m,l$ such laws respectively,
$m,l\ge1$, with every bias chosen separately in $I$.
For an affine map $F:\mathbb Q_3^m\to\mathbb Q_3^l$,
write $R(F)$ for the Hellinger affinity of $F_*\nu$
and $\lambda$, and $M(F)$ for their common mass, one
minus total variation distance. There is a positive
integer $r$ depending only on $I$ such that
$$
            \sum_F R(F)^r\ll_{I,m,l}1,\qquad
       \#\{F:M(F)\ge\eta\}\ll_{I,m,l}\eta^{-r}
                                  \quad(\eta>0).                \tag{1}
$$
Only countably many terms are positive.

Conversely take $m=l=1$ and equal biases $p$. For
any $0<x<1$ put
$$
 \begin{aligned}
 \alpha&=\max(1,x\theta),\\
 B&=2H_2(x)+x\log_2 p+(1-x)\log_2(1-p).
 \end{aligned}
$$
For real $r\ge1$ with $rB>(r-1)\alpha$,
$$
           \sum_{b\in\mathbb Z[1/2]}M(z\mapsto z+b)^r
                            =\infty .                           \tag{2}
$$
In particular the sum diverges throughout both ranges
below, since $M$ takes values in $[0,1]$.

| Bias | Powers giving divergence |
| --- | --- |
| $p_*\le p\le 67/110$ | $0<r\le 57.19$ |
| $p_*\le p\le 3/4$ | $0<r\le 9.99$ |

## What it says

A fixed amount of shared mass limits the number of
possible maps by a polynomial in the reciprocal mass.
The power in the first estimate cannot be chosen
small, even with one input and one output. Formula
(2) holds on translations with rational displacements
of denominator a power of two. Every such map also
has $R(F)\ge M(F)$.

## What it does not give

The optimal summability exponent remains open here.
This concerns the full ternary measures. At any finite
depth infinitely many translations preserve every
observed class.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15539_finite_families_of_ternary_overlaps/_index|L15539]] gives finiteness at fixed positive mass for
one law of bias $3/4$. [[theory/models_computation/tao_power_rate/L14389_biased_affine_overlaps/_index|L14389]] controls a moment
over binary permutations at a single length. Here the
sum ranges over ternary affine maps at all lengths
together, and (2) gives an obstruction to replacing
that power by a small one.

## Standing

Proved at tier 0. No independent verification is filed.

The authors used GPT-6.3 Astra in joint work on the statement
and proof. A separate reader using the same model examined the
summation argument and both divergence ranges independently of
the writers and the card author. The card author checked the
derivation and is responsible for the final text.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L15811_affine_images_and_directed_visits/_index|L15811]] gives the scalar formula
and the bound in the longer length. [[theory/models_computation/tao_power_rate/L15812_affine_images_of_independent_inverse_codes/_index|L15812]] reduces the
product to distinct columns. [[theory/models_computation/tao_power_rate/L14389_biased_affine_overlaps/_index|L14389]](a) bounds the
sum over translations at the shorter length.

## How to verify

Read the [proof](_proof.md). Check the two extension
counts and the last-letter condition in the lower bound.
From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15813_sums_of_affine_overlaps/evidence/main.py
```

The [evidence page](evidence/_index.md) describes the checks.

## Roadmap

No mathematical obligation remains for this statement.
