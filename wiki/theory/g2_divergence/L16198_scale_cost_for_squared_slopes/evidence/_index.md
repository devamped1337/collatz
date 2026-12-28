---
name: theory/g2_divergence/L16198_scale_cost_for_squared_slopes/evidence
desc: |
  Check separation, variance and discard bounds at eight scales.
  Compare prefix and suffix ranks on short lists of vectors.
tags: []
sources: []
created: 2026-12-27T11:49:53Z
updated: 2026-12-27T11:55:10Z
---

# theory/g2_divergence/L16198_scale_cost_for_squared_slopes/evidence

[[theory/g2_divergence/L16198_scale_cost_for_squared_slopes/_index|..]]

[[theory/g2_divergence/L16198_scale_cost_for_squared_slopes/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L16198_scale_cost_for_squared_slopes/evidence/main.py
~~~

Allow a few seconds. This uses the repository checker and standard Python
integer and fraction arithmetic.

For $h=2,3,4,16,63,128,1024,2^{32}$ put $b=(32h)^8$,
$r=\lceil\log_2 b\rceil$ and $d=\lfloor b/(4096h^4)\rfloor$.
Check the variance and separation margins
$$
4/b+6\cdot26^2 b/d^2<1/2,\qquad
2^{16r}>hb^5,\qquad
64br+b(16r+1)<128br.
$$
Compare $257^h$ with $2^{16h}$, using just the bases at $h=2^{32}$.

Take all 1024 ordered lists of length five on $(1,0),(0,1),(1,1),(1,2)$,
allowing repetitions. With `--quick` take all 256 lists of length four
instead. At each interior cut compute both ranks by determinants.
Sum the excess of their sum over the whole rank, and check that this
is at least the list length minus the whole rank.

These examples test the arithmetic at the stated scales and the rank
inequality in dimension two. The general estimate for squared slopes
requires the proof.
