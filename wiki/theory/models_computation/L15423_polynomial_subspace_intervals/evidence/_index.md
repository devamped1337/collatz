---
name: theory/models_computation/L15423_polynomial_subspace_intervals/evidence
desc: |
  Enumerate subspaces over four prime fields and test the
  Jacobian of four incidence determinants over the integers.
tags: []
sources: []
created: 2026-12-26T08:27:02Z
updated: 2026-12-26T08:27:02Z
---

# theory/models_computation/L15423_polynomial_subspace_intervals/evidence

[[theory/models_computation/L15423_polynomial_subspace_intervals/_index|..]]

[[theory/models_computation/L15423_polynomial_subspace_intervals/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/L15423_polynomial_subspace_intervals/evidence/main.py
```
or add `--quick`. Both modes took less than a second locally.
The full run uses $p=2,3,5,7$ and passes 13 checks. The quick
run uses $p=2,3$ and passes seven. Arithmetic is exact.

In four dimensions put $a=(1,0,2,3)$ and $b=(0,1,1,5)$.
Use the four planes spanned by $a,b+e_j$ or by $b,a+e_j$
for $j=3,4$, and the line spanned by $a+b$. Each space $F$
gives a flag with one jump, contributing
$$
 4\dim(V\cap F)-(\dim F)\dim V
$$
to the weight. This uses weights $-\dim F$ and $4-\dim F$
with the low rows cutting out $F$. A common division by
eleven normalizes the sum of maxima to one without changing
the maximizers.

For each $p$ the test enumerates every reduced row echelon
basis over $\mathbb F_p$ and checks the number in each
dimension. For the unscaled weights the maximum of
$w(V)+\dim V$ is four. The plane spanned by $a,b$ is the
smallest equality space. For each of the four plane flags
take the determinant of two variable chart vectors and
the two fixed vectors. Multilinearity gives the derivatives
at $a,b$ in their four free coordinates. The integer
Jacobian has determinant of absolute value one.

These checks illustrate the [[theory/models_computation/L15423_polynomial_subspace_intervals/height|rank argument]].
They do not establish a number-field height or interval bound.
