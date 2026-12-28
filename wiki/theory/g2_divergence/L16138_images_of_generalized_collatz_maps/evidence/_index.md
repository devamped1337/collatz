---
name: theory/g2_divergence/L16138_images_of_generalized_collatz_maps/evidence
desc: |
  Compare forward images with the digit and recurrence
  bounds on six tables, including signed corrections,
  a contracting table and composite moduli.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g2_divergence/L16138_images_of_generalized_collatz_maps/evidence

[[theory/g2_divergence/L16138_images_of_generalized_collatz_maps/_index|..]]

[[theory/g2_divergence/L16138_images_of_generalized_collatz_maps/evidence/main.py|main.py]]: ...

***

Run from the repository root using the repository environment.

```sh
uv run --no-sync python wiki/theory/g2_divergence/L16138_images_of_generalized_collatz_maps/evidence/main.py
uv run --no-sync python wiki/theory/g2_divergence/L16138_images_of_generalized_collatz_maps/evidence/main.py --quick
```

Both modes take a few seconds or less and use exact integers.
The only dependencies are the standard library and the
repository checker. The tables include the shortcut rules
for $3n+1$, $3n-1$ and $5n+1$, the ceiling of division by
three, and signed corrections at moduli four and six.

## Digit and occupation comparisons

For every $r=1,\ldots,8$ in the binary examples and through
four for the other tables, enumerate every positive start
below $m^{r+1}$. The quick run stops at two in all cases.
Compare direct iteration against the affine formula (5)
in the [proof](../_proof.md), the cap and the split estimate
for the absolute correction. Count the distinct digit words
and their largest multiplicity. On $m^r\le n<2m^r$ compare
the second moment sum with $(\sum_i a_i^2)^r$.

At $X=m^{r+1}-1$ form the actual exceptional set at threshold
$X/2$ and test the first inequality of (6) at $t=1$. For
each start take up to $3r$ iterations, cutting before the
first repeated value. Check that the number of visits in
$X/2<y\le X$ is at most the exceptional count plus $r$.
On the union of encountered cycles check the bound without
this remainder.

## Image comparisons

For powers of two $r$ in the same ranges, compute all
images at time $2r$ from $1\le n\le m^r$. Use $\delta=1/2$
and $t=2$. At the successive exponents $r,r/2,\ldots,1$,
test the actual exceptional counts at threshold $\sqrt X$
by squaring and comparing integers. Check their second
moment bounds. Compare the full image size with the
accumulated exceptional counts plus the actual image
size from the smaller interval at the remaining time.
At the end compare with the sum using the initial scale
for every power. The ceiling map at modulus three includes
the zero-power case $\Lambda(2)+1=0$.

These are finite checks of identities and bounds.
They do not prove the asymptotic claims or exhaust all
segments or positive multiplier tables.
