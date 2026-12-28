---
name: theory/g2_divergence/L16062_cubic_exclusion_for_tschakaloff_values/evidence
desc: |
  Test exact polynomial divisibility before specialization of
  the base, signed tail expansions, the rational degree bounds,
  and the parity example with offsets of either sign.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g2_divergence/L16062_cubic_exclusion_for_tschakaloff_values/evidence

[[theory/g2_divergence/L16062_cubic_exclusion_for_tschakaloff_values/_index|..]]

[[theory/g2_divergence/L16062_cubic_exclusion_for_tschakaloff_values/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/g2_divergence/L16062_cubic_exclusion_for_tschakaloff_values/evidence/main.py
```

[The program](main.py) uses exact integers, rational numbers,
python-flint polynomials and matrices, and repository tools.
Both modes take a few seconds or less. Use `--quick` for
$n=3,6$ and the default for $n=3,6,9$.

For $z=-3,2$ the program constructs the determinant by signed
minor expansion, multiplying each entry by $z^{n/3}$ to clear
denominators. It tests the degree bound and divisibility by
$U^{b_n}G_n(U)$ for $X=0,\ldots,n$. Since the remainder has
$X$-degree at most $n$, these points suffice at the tested
$n,z$. It also minimizes the sum of both minor costs at all
splits and compares with the formula for $a_m$ at each
$m=1,\ldots,n$.

For $(q,z)=(-2,3/2),(-3/2,-2)$ the test truncates each tail
to levels $1,\ldots,n+2$ and checks the finite expansion of
[Section 2](../_proof.md) directly against a rational matrix
determinant. Both modes check the rational numerical comparisons
for the degree range and the binary logarithm. For $a=2,k=3$
and offsets $1,-5$ the test inverts four parity blocks of the
example from the fixed point of $U$ and compares with four
terms of the series.

These checks do not establish nonvanishing at large orders,
the limiting degree of the divisor, or the algebraic degree
conclusion.
