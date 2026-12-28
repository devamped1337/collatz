---
name: theory/g2_divergence/L14620_rational_slope_floor_from_few_even_steps/evidence
desc: |
  Exact checks of the size margin, the corollary constant, the
  Dirichlet grid on small cases and the entrance identity for
  odd denominators.
tags: []
sources: []
created: 2026-12-24T10:54:30Z
updated: 2026-12-24T11:14:56Z
---

# theory/g2_divergence/L14620_rational_slope_floor_from_few_even_steps/evidence

[[theory/g2_divergence/L14620_rational_slope_floor_from_few_even_steps/_index|..]]

[[theory/g2_divergence/L14620_rational_slope_floor_from_few_even_steps/evidence/main.py|main.py]]: ...

***

Run from the repository root.

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L14620_rational_slope_floor_from_few_even_steps/evidence/main.py
~~~

Both modes take a few seconds; `--quick` uses fewer random cases. All
comparisons use Python integers and fractions, with a fixed seed.

The program checks $f(1000)>0$ from step 3 of the proof by raising both
sides to the 17th power, and $0.21921\cdot4.562>1$. It replays the
Dirichlet step with boxes of side $1/4$ and $1/16$ and up to three
positions, and checks $1\le k\le Q^e$, $0\le l_j\le m$ and
$|s_j-hl_j|<h/Q$. It checks that $a+q+q\sum_i3^i(2/3)^{p_i}$ is divisible
by $2^N$ in the ring of odd-denominator rationals, the entrance identity
that L13718 cites, on random reduced $a/q$ with odd $q$, including
$3\mid q$. The claim starts at $2^{1000}$ steps and is not tested; the
monotonicity in step 3 is proved on paper.
