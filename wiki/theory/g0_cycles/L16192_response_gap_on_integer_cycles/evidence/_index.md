---
name: theory/g0_cycles/L16192_response_gap_on_integer_cycles/evidence
desc: |
  Check the delay recurrence, Green row and column estimates,
  and the constants in the overlap bound.
tags: []
sources: []
created: 2026-12-27T11:49:38Z
updated: 2026-12-27T11:55:10Z
---

# theory/g0_cycles/L16192_response_gap_on_integer_cycles/evidence

[[theory/g0_cycles/L16192_response_gap_on_integer_cycles/_index|..]]

[[theory/g0_cycles/L16192_response_gap_on_integer_cycles/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L16192_response_gap_on_integer_cycles/evidence/main.py
~~~

Allow a few seconds. Use integers, exact fractions and the shared
word routines in
[[theory/g0_cycles/L16191_spread_from_eight_sums/evidence/_index|the spread checks]].

**Response.** Take the least rotation of each binary word with
$p$ ones and length equal to the bit length of $3^p$. Include
powers. The default range $1\le p\le8$ gives 204 necklaces.
With `--quick` the range ends at five and gives 17 necklaces.

Solve the affine return and check $\mathcal D_i=4x_i+2$ by
the one-step recurrence. For every starting site $j$ multiply
the successive factors $3^{w_i}/2$ on every forward arc of
length below $S$, including the empty arc. Check that the full
product is $R=3^p/2^S$ and that each arc product to $i$ lies
between $R\mathcal D_i/\mathcal D_j$ and
$\mathcal D_i/\mathcal D_j$. Check the row sum
$(1-R)\mathcal D_i$. Compare each normalized column sum with
the normalized reciprocal delay using factors $R$ and $1/R$.

**Constants.** Check the two reflection coefficients
$-1/3,1/5$ with the restriction $r\ne1$. Bound $\ln2$ and
$\ln3$ below using ten positive odd series terms at $1/3$
and $1/2$ respectively. Check the nearest translates with
the nine-term alternating bound and the remaining translates
with the geometric tail. The rational lower estimate for the
increment inside the reciprocal is
$23438654411/7646895900000>0.003$. Check the conversion to
a gap greater than $0.0026$.

The examples include rational returns. The program does not
prove the limiting estimates on nontrivial integer cycles
or the limiting value for the mechanical comparison.
