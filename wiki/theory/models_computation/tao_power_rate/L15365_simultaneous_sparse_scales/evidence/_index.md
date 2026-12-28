---
name: theory/models_computation/tao_power_rate/L15365_simultaneous_sparse_scales/evidence
desc: |
  Test elimination multiplicities, dependent cuts, quotient weights
  and matching derivatives with exact integer matrices.
created: 2026-12-26T09:34:15Z
updated: 2026-12-26T09:34:15Z
---

# theory/models_computation/tao_power_rate/L15365_simultaneous_sparse_scales/evidence

[[theory/models_computation/tao_power_rate/L15365_simultaneous_sparse_scales/_index|..]]

[[theory/models_computation/tao_power_rate/L15365_simultaneous_sparse_scales/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15365_simultaneous_sparse_scales/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15365_simultaneous_sparse_scales/evidence/main.py --quick
```

Both modes run all four checks. Allow a few seconds per run.
The program uses the shared tools package and python-flint for
integer polynomials, integer determinants and ranks over the
rationals. It needs no data files.

The examples test steps in the
[[theory/models_computation/tao_power_rate/L15365_simultaneous_sparse_scales/_proof|proof of the scale bounds]].
They do not reach the size conditions in (7) or (8), certify the
height estimates or test how many scales are admissible.

## Elimination

For each $1\le r,s\le3$ use the three polynomials
$$
 X^r Y^s,\qquad (X-1)^r(Y-1)^s,\qquad (X-U)^r.
$$
The first two meet at $(0,1)$ and $(1,0)$, each of local length
$rs$. Form all monomial multiples within the box of exponents
below $3r,3s$ respectively. At $U=2$ the checker finds a full
minor using $2rs$ columns from the last polynomial. Keep those
same column indices as $U$ varies. Its determinant has degree
at most $2r^2s$. At $2r^2s+1$ distinct integers the checker
compares it with
$$
 \det(2)\left(\frac{U(U-1)}2\right)^{r^2s},
$$
where $\det(2)$ denotes the minor at $U=2$. This verifies both
multiplicities by interpolation for these specializations.

## Dependent cuts

Take all 930 ordered pairs of distinct nonzero binary rows
$a,b$ of length five. Use the equations $(a x)^3=(b x)^2=0$
with individual degree bounds $(12,9,6,4,3)$ and $\theta=1/6$.
A coordinate basis on the component omits two positions where
the columns of the equation rows are independent. After fixing
the basis coordinates and translating the solution to zero,
the two remaining linear forms are given by those columns.
The checker counts dimensions modulo their powers through
degree four. Zero dimension at degree four excludes every
higher degree. Each such section has length six.

With $p$ the product of the omitted degree bounds, the checker
tests the length bounds $p/144\le6\le9p$. Independently it
computes the losses $\lambda_j$ by projecting the nullspace
onto each prefix and suffix. It tests the identity and bound
$$
 \prod_{j=1}^4 (r_j/r_{j+1})^{\lambda_j}
 =\frac{\max p}{\min p}\le36^2.
$$

## Quotient weights

Use the ordered bases $(X,Y),(Y,X),(X+Y,X)$, with weights
one and zero in each. A line has total weight at most one,
and the whole space has slope $3/2$. For degrees $2\le r\le5$
take the quotient of binary forms by the span of each pair of
distinct nonzero binary coefficient vectors in the monomial
basis. For each of the three bases, sum the ranks of the
projected spaces of weight at least $k$ for $1\le k\le r$.
The sum across the three bases must be at least
$3r(r-1)/2$ since the quotient has dimension $r-1$.

## Matching derivatives

Use the same three bases in two blocks of degrees 10 and 9.
For a product monomial with first-form exponents $i,j$, retain
it when $9i+10j$ reaches the respective threshold 91, 1 or 1.
These are fixed test thresholds. They do not test the
probabilistic selection of a cutoff.

Expand at $(1,0)$ in the first block and $(1,-1)$ in the
second by varying the second coordinate of each. The resulting
coefficients are the normalized derivatives transverse to the
two lines. Homogeneity determines the expansion along the lines.
There are 56 orders with $9i+10j\le90$, of which 54 have
$9i+10j<90$. On the 56 orders the three lists of retained
monomials have ranks 54, 55 and 55.

Write $A,B,C$ for the three images with separate coefficient
lists. The checker computes the rank of $(A-B,B-C)$ and the
rank after appending the first image on the 54 lower orders.
The increase is 52. This counts the independent lower images
available when all three lists match through the closed cutoff.
