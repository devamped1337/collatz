---
name: theory/models_computation/L15422_moving_subspace_scales/evidence
desc: |
  Expand products of minors as ordinary polynomials and check
  the designated multiplicity tails and the full covariance
  matrix of the row degrees over the rationals.
tags: []
sources: []
created: 2026-12-26T08:27:02Z
updated: 2026-12-26T08:27:02Z
---

# theory/models_computation/L15422_moving_subspace_scales/evidence

[[theory/models_computation/L15422_moving_subspace_scales/_index|..]]

[[theory/models_computation/L15422_moving_subspace_scales/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/L15422_moving_subspace_scales/evidence/main.py
```
or add `--quick`. Both modes took less than a second locally.
All computations use integers.

For a $d$ by $l$ matrix, form every product of $r$ maximal
minors, allowing repetition. Start with the most copies of a
designated minor. Expand determinants into ordinary monomials.
Integer elimination accepts a product exactly when it enlarges
the span over the rationals. The full run obtains the following
dimensions, starting with $r=1$.

| $d$ | $l$ | Dimensions |
| --- | --- | --- |
| 2 | 1 | 2, 3, 4, 5 |
| 3 | 2 | 3, 6, 10, 15 |
| 4 | 2 | 6, 20, 50, 105, 196, 336 |
| 5 | 3 | 10, 50, 175 |

Both modes check the number of selected products with at least
$t$ copies of the designated minor against the dimension in
degree $r-t$. They also compare the sample means and every
entry of the covariance matrix, with the population denominator,
against the identities on the [[theory/models_computation/L15422_moving_subspace_scales/minors|minor page]].
The quick run uses the first two degrees in each row and passes
92 checks. The full run passes 192. These finite tests do not
verify the limits, (H), or an exceptional-scale count.
