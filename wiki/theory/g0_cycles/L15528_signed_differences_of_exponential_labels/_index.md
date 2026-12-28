---
name: theory/g0_cycles/L15528_signed_differences_of_exponential_labels
desc: |
  For exponential labels of scale K^(3+o(1)) with errors
  of order K, each nonzero difference has at most
  K^(1/2+o(1)) representations. The estimate extends
  to fixed exponents between two and three.
tags: []
sources: []
id: L15528
statement: |
  Fix a real delta with 0<=delta<1. Let the integer K tend to
  infinity, m=K^(3-delta+o(1)), Z>0 with Z/m bounded above
  and away from zero. For integer indices 0<=j<=K/10 take real
  Y_j=Z 2^(j/K)+O(K), uniformly in j. The maximum over real
  D!=0 of the number of ordered pairs (b,c) of these indices
  with Y_b-Y_c=D is at most K^(max(delta,1/2+delta/4)+o(1)).
  [map: real exponential labels]
status: proved
tier: 0
depends_on: []
created: 2026-12-26T11:34:20Z
updated: 2026-12-26T11:34:20Z
---

# theory/g0_cycles/L15528_signed_differences_of_exponential_labels

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15528_signed_differences_of_exponential_labels/_proof|_proof]]: A quadratic residual gives a bounded polynomial basis.
Interpolate on each irreducible factor and sum the cost
of short integer linear forms near the tangent slopes.

[[theory/g0_cycles/L15528_signed_differences_of_exponential_labels/evidence/_index|evidence/]]: Exact matrix tests of basis volumes and the ratio of
complementary minors for quadratic and cubic factors.

***

**A nonzero difference of two perturbed exponential labels
has at most $K^{1/2+o(1)}$ representations at cubic scale.**

## Statement

Fix $0\le\delta<1$ and take integers $K\to\infty$. Suppose
$m=K^{3-\delta+o(1)}$, $Z\asymp m$ positive, and
$$
 Y_j=Z2^{j/K}+O(K)\qquad (j\in\mathbb Z,\ 0\le j\le K/10).
$$
The labels are real and the error is uniform. Then
$$
 \max_{D\in\mathbb R\setminus\{0\}}
 \#\{(b,c):0\le b,c\le K/10,\ b,c\in\mathbb Z,\ Y_b-Y_c=D\}
 \le K^{\max(\delta,1/2+\delta/4)+o(1)} .
$$
The count is ordered. Constants may depend on $\delta$ and
the fixed comparison and error bounds.

## What it says

For $0\le\delta<2/3$ the exponent is strictly below $2/3$.
The proof bounds integer points near a curved graph, using
a quadratic polynomial as a third coordinate. A short
integer linear form near the tangent can weaken that bound
on one interval. Counting the intervals with such a form
controls the total.

A subset of the indices satisfies the same bound by filling
the other slots with the model values. In
[[theory/g0_cycles/L15529_minimum_growth_at_bounded_odd_spread/_index|L15529]]
the labels are multiples of odd cycle sites at one date.
Their errors can be correlated across the whole cycle.

## What it does not give

The diagonal gives at least $\lfloor K/10\rfloor+1$ pairs
at zero. The argument requires a fixed exponent strictly
above two for the label scale. It gives no optimality claim.

## What was on file and what is new

[[theory/g0_cycles/L13713_correlated_pair_all_alphabet_cycle_spread_and_denominator_moments/_index|L13713(c)]]
studies moments of an exponential sum on the unperturbed
grid $2^{j/u}$. The estimate here is uniform in a single
prescribed difference after perturbations.
[[theory/g0_cycles/L13774_mantissa_rank_structure_of_a_cycle/_index|L13774(A)]]
describes the permutation of ranks for a cycle. The present
estimate requires no cycle equations.

**The search behind "new".** On 2026-12-26 the ledger,
theory, research, library, and pending changes were searched
for signed differences, repeated differences, difference
multiplicity, exponential labels, perturbed exponentials,
$2^{j/K}$, $2^{j/u}$, and tangent lattices. I found no
matching estimate. No outside literature search was made.

## Standing

Author-recorded at tier 0. One Astra writer developed the
quadratic coordinate and interpolation argument. Another
Astra writer supplied the estimate in the statement using
the lattice of tangent slopes. A separate Astra reader,
independent of the writers and the card author, read both
source arguments in full and checked the determinant ratios,
the interpolation on arcs, and the sum over slopes. The
Astra card author derived the complete proof from these
arguments and wrote the rational matrix checks. No
independent verification record is filed.

**Dependency roles.** The [proof](_proof.md) derives the
estimates directly. The other claims are comparisons and
an application.

## How to verify

Check the determinant ratio in (7), including the direction
of the change of basis. In Section 4 use $Qh=S\sqrt e$.
In Section 5 separate the direction $A+B=0$ before counting
numerators. The [finite checks](evidence/_index.md)
test (4) and the complementary minor identity.

## Roadmap

The estimate covers one nonzero difference chosen separately
at each $K$. For a set of differences one could count how
often the same tangent slopes recur across their curves.
