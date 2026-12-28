---
name: theory/g2_divergence/L16141_odd_count_moments_and_invariant_minima/evidence
desc: |
  Exact first repeats through start 171 and integer power
  comparisons give the finite proof at offset five. Check
  the product inequality on paths staying above each floor.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g2_divergence/L16141_odd_count_moments_and_invariant_minima/evidence

[[theory/g2_divergence/L16141_odd_count_moments_and_invariant_minima/_index|..]]

[[theory/g2_divergence/L16141_odd_count_moments_and_invariant_minima/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L16141_odd_count_moments_and_invariant_minima/evidence/main.py
~~~

Both modes take about a second or less and use Python
integers. For every start from $1$ through $171$ the program
locates the first repeated state within $71$ steps. It
checks the whole table in Section 3 of the [proof](../_proof.md)
and the maximum time to a repeat. Both modes check all four
integer comparisons from Sections 2 and 3.

For $8\le h\le12$, take $q=6h$. For each $b=123,171$ test
every positive $x<2^h$ that stays at or above $b$ through
time $q$. With $J$ counted directly on the path, check
$$
 2^q b^{J+1}\le 2^q T_5^q(x)b^J\le x(3b+5)^J .
$$
Add `--quick` for $h=8$ alone. These finite checks certify
the basin minima and the comparisons of powers. They give
no test of the density theorem or the asymptotic estimate.
